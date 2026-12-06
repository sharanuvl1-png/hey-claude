#!/usr/bin/env python3
"""
Reel: a good-looking local YouTube downloader.

Runs on your own computer and opens in your browser. Powered by yt-dlp + ffmpeg.
    python app.py                 # local only, opens your browser
    python app.py --lan           # also reachable from your phone on the same Wi-Fi (PIN protected)
    python app.py --port 9000 --no-browser
"""
from __future__ import annotations

import argparse
import json
import logging
import os
import re
import secrets
import shutil
import socket
import subprocess
import sys
import threading
import time
import uuid
import webbrowser
from pathlib import Path

try:
    from flask import Flask, abort, jsonify, request, send_file, send_from_directory
    import yt_dlp
    from yt_dlp.utils import DownloadCancelled, download_range_func, parse_bytes
except ImportError:  # pragma: no cover
    print("Missing packages. Run:  pip install -r requirements.txt")
    sys.exit(1)

APP_VERSION = "1.0.0"
APP_DIR = Path(__file__).resolve().parent
STATIC_DIR = APP_DIR / "static"
DATA_DIR = Path(os.environ.get("REEL_HOME", Path.home() / ".reel"))
DATA_DIR.mkdir(parents=True, exist_ok=True)
SETTINGS_FILE = DATA_DIR / "settings.json"
HISTORY_FILE = DATA_DIR / "history.json"

IS_TERMUX = "com.termux" in os.environ.get("PREFIX", "")
_phone_dl = Path.home() / "storage" / "downloads"
DEFAULT_SETTINGS = {
    "output_dir": str((_phone_dl if IS_TERMUX and _phone_dl.exists() else Path.home() / "Downloads") / "Reel"),
    "concurrency": 2,
    "cookies_browser": "",  # chrome | firefox | edge | brave | safari | opera | vivaldi | chromium
    "cookies_file": "",
    "filename_template": "%(title)s [%(id)s].%(ext)s",
    "playlist_folders": True,
    "rate_limit": "",
}

ANSI = re.compile(r"\x1b\[[0-9;]*m")
_io_lock = threading.Lock()
PIN: str | None = None
LAN = False


def _read_json(path: Path, default):
    try:
        return json.loads(path.read_text("utf-8"))
    except Exception:
        return default


def _write_json(path: Path, data) -> None:
    with _io_lock:
        tmp = path.with_suffix(".tmp")
        tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False), "utf-8")
        tmp.replace(path)


SETTINGS = {**DEFAULT_SETTINGS, **_read_json(SETTINGS_FILE, {})}


def tools_status() -> dict:
    js = {name: shutil.which(name) for name in ("deno", "node", "bun")}
    return {
        "ffmpeg": bool(shutil.which("ffmpeg")),
        "js_runtime": next((n for n, p in js.items() if p), None),
    }


def clean_error(msg: str) -> str:
    msg = ANSI.sub("", str(msg)).strip()
    msg = re.sub(r"^(ERROR:\s*)+", "", msg)
    msg = re.sub(r"^\[[^\]]+\]\s*[\w-]+:\s*", "", msg)  # "[youtube] abc123: ..."
    return msg[:400]


def parse_time(v) -> float | None:
    if v in (None, ""):
        return None
    if isinstance(v, (int, float)):
        return float(v)
    secs = 0.0
    for part in str(v).strip().split(":"):
        secs = secs * 60 + float(part)
    return secs


class JobLogger:
    """Collects yt-dlp warnings/errors so the UI can show something useful."""

    def __init__(self, job: dict | None = None):
        self.job = job
        self.errors: list[str] = []

    def debug(self, msg):
        pass

    def info(self, msg):
        pass

    def warning(self, msg):
        if self.job is not None:
            self.job["warnings"] = (self.job.get("warnings", []) + [clean_error(msg)])[-4:]

    def error(self, msg):
        self.errors.append(clean_error(msg))
        if self.job is not None:
            self.job["last_error"] = clean_error(msg)


def base_opts(logger: JobLogger | None = None) -> dict:
    opts = {
        "quiet": True,
        "no_warnings": False,
        "noprogress": True,
        "logger": logger or JobLogger(),
        "retries": 10,
        "fragment_retries": 10,
        "socket_timeout": 30,
    }
    runtimes = {n: {} for n in ("deno", "node", "bun") if shutil.which(n)}
    if runtimes:
        opts["js_runtimes"] = runtimes
    if SETTINGS.get("cookies_browser"):
        opts["cookiesfrombrowser"] = (SETTINGS["cookies_browser"],)
    elif SETTINGS.get("cookies_file") and Path(SETTINGS["cookies_file"]).expanduser().is_file():
        opts["cookiefile"] = str(Path(SETTINGS["cookies_file"]).expanduser())
    return opts


THUMB_EMBEDDABLE = {"mp4", "mkv", "m4a", "mp3", "flac", "opus"}
SPONSOR_CATS = ["sponsor", "selfpromo", "interaction"]
PP_LABELS = {
    "Merger": "Merging video + audio",
    "FFmpegMerger": "Merging video + audio",
    "FFmpegExtractAudio": "Converting audio",
    "FFmpegVideoRemuxer": "Remuxing",
    "FFmpegEmbedSubtitle": "Embedding subtitles",
    "FFmpegSubtitlesConvertor": "Converting subtitles",
    "FFmpegThumbnailsConvertor": "Preparing cover art",
    "EmbedThumbnail": "Embedding cover art",
    "FFmpegMetadata": "Writing metadata & chapters",
    "SponsorBlock": "Fetching SponsorBlock segments",
    "ModifyChapters": "Cutting sponsor segments",
    "FFmpegSplitChapters": "Splitting chapters",
    "MoveFiles": "Finishing up",
    "FFmpegFixupM3u8": "Fixing container",
    "FFmpegFixupM4a": "Fixing container",
}


def build_job_opts(job: dict) -> dict:
    o = job["options"]
    has_ffmpeg = bool(shutil.which("ffmpeg"))
    out_dir = Path(o.get("output_dir") or SETTINGS["output_dir"]).expanduser()
    out_dir.mkdir(parents=True, exist_ok=True)

    name = SETTINGS.get("filename_template") or DEFAULT_SETTINGS["filename_template"]
    prefix = "%(playlist_title&{}/|)s%(playlist_index&{} - |)s" if SETTINGS.get("playlist_folders", True) else ""

    opts = base_opts(job["_logger"])
    opts.update({
        "paths": {"home": str(out_dir)},
        "outtmpl": {
            "default": prefix + name,
            "chapter": "%(title)s/%(section_number)02d - %(section_title)s.%(ext)s",
        },
        "noplaylist": not o.get("whole_playlist", False),
        "ignoreerrors": "only_download",
        "concurrent_fragment_downloads": 4,
        "windowsfilenames": True,
        "continuedl": True,
        "progress_hooks": [lambda d: _progress_hook(job, d)],
        "postprocessor_hooks": [lambda d: _pp_hook(job, d)],
        "post_hooks": [lambda fn: _post_hook(job, fn)],
    })
    if o.get("items"):
        opts["playlist_items"] = str(o["items"])
    rate = o.get("rate_limit") or SETTINGS.get("rate_limit")
    if rate:
        opts["ratelimit"] = parse_bytes(str(rate))

    mode = o.get("mode", "video")
    pps: list[dict] = []

    if o.get("sponsorblock") and has_ffmpeg:
        pps.append({"key": "SponsorBlock", "categories": SPONSOR_CATS, "when": "after_filter"})

    if mode == "audio":
        afmt = o.get("audio_format", "mp3")
        if has_ffmpeg:
            opts["format"] = "ba/b"
            pps.append({"key": "FFmpegExtractAudio", "preferredcodec": afmt,
                        "preferredquality": str(o.get("audio_quality", "0"))})
        else:
            opts["format"] = "ba[ext=m4a]/ba/b"
            afmt = "m4a"
        target = afmt
    else:
        q = str(o.get("quality", "best"))
        sort = []
        if q != "best":
            sort.append(f"res:{q}")
        if o.get("compat"):
            sort += ["vcodec:h264", "acodec:m4a"]
        if sort:
            opts["format_sort"] = sort
        container = o.get("container", "mp4")
        if has_ffmpeg:
            opts["format"] = "bv*+ba/b"
            opts["merge_output_format"] = container
            pps.append({"key": "FFmpegVideoRemuxer", "preferedformat": container})
        else:
            opts["format"] = "b"  # single pre-merged file, no ffmpeg needed
        target = container

    if o.get("sponsorblock") and has_ffmpeg:
        pps.append({"key": "ModifyChapters", "remove_sponsor_segments": SPONSOR_CATS})

    start, end = parse_time(o.get("trim_start")), parse_time(o.get("trim_end"))
    if (start is not None or end is not None) and has_ffmpeg:
        opts["download_ranges"] = download_range_func(None, [(start or 0, end if end is not None else float("inf"))])
        opts["force_keyframes_at_cuts"] = True

    if o.get("subtitles"):
        langs = [l.strip() for l in str(o.get("sub_langs") or "en").split(",") if l.strip()]
        opts.update({"writesubtitles": True, "writeautomaticsub": bool(o.get("auto_subs")),
                     "subtitleslangs": langs})
        if has_ffmpeg:
            if mode == "video" and o.get("embed_subs", True) and target != "webm":
                pps.append({"key": "FFmpegEmbedSubtitle", "already_have_subtitle": False})
            else:
                pps.append({"key": "FFmpegSubtitlesConvertor", "format": "srt", "when": "before_dl"})

    if o.get("thumbnail", True) and has_ffmpeg and target in THUMB_EMBEDDABLE:
        opts["writethumbnail"] = True
        pps.append({"key": "FFmpegThumbnailsConvertor", "format": "jpg", "when": "before_dl"})

    if o.get("metadata", True) and has_ffmpeg:
        pps.append({"key": "FFmpegMetadata", "add_chapters": True, "add_metadata": True})

    if opts.get("writethumbnail"):
        pps.append({"key": "EmbedThumbnail", "already_have_thumbnail": False})

    if o.get("split_chapters") and has_ffmpeg:
        pps.append({"key": "FFmpegSplitChapters", "force_keyframes": False})

    opts["postprocessors"] = pps
    return opts


# ----------------------------------------------------------------------------- hooks

def _absorb_meta(job: dict, info: dict) -> None:
    if not info:
        return
    if info.get("playlist_index") or job.get("kind") == "playlist":
        job["kind"] = "playlist"
        job["title"] = info.get("playlist_title") or info.get("playlist") or job.get("title")
        job["current"] = info.get("title") or job.get("current")
        job["item"] = info.get("playlist_index") or job.get("item")
        job["items"] = info.get("n_entries") or info.get("playlist_count") or job.get("items")
    elif info.get("title"):
        job["title"] = info["title"]
    if info.get("thumbnail") and not job.get("thumbnail"):
        job["thumbnail"] = info["thumbnail"]
    for k in ("uploader", "duration"):
        if info.get(k) and not job.get(k):
            job[k] = info[k]


def _progress_hook(job: dict, d: dict) -> None:
    if job["_cancel"].is_set():
        raise DownloadCancelled("Cancelled")
    info = d.get("info_dict") or {}
    _absorb_meta(job, info)
    if d["status"] == "downloading":
        total = d.get("total_bytes") or d.get("total_bytes_estimate") or 0
        done = d.get("downloaded_bytes") or 0
        if total:
            frac = done / total
        elif d.get("fragment_count"):
            frac = (d.get("fragment_index") or 0) / d["fragment_count"]
        else:
            frac = None
        vcodec, acodec = info.get("vcodec"), info.get("acodec")
        stream = "audio" if vcodec == "none" else "video" if acodec == "none" else "file"
        job.update(status="downloading", stage=f"Downloading {stream}",
                   progress=round(min(frac, 1) * 100, 1) if frac is not None else job.get("progress", 0),
                   speed=d.get("speed"), eta=d.get("eta"), downloaded=done, total=total)
    elif d["status"] == "finished":
        job.update(progress=100, speed=None, eta=None, stage="Processing")


def _pp_hook(job: dict, d: dict) -> None:
    if job["_cancel"].is_set():
        raise DownloadCancelled("Cancelled")
    if d["status"] == "started":
        job.update(status="processing", stage=PP_LABELS.get(d.get("postprocessor"), d.get("postprocessor")))


def _post_hook(job: dict, filename: str) -> None:
    if filename and filename not in job["files"]:
        job["files"].append(filename)


# ----------------------------------------------------------------------------- job manager

PUBLIC_FIELDS = ("id", "url", "status", "stage", "progress", "speed", "eta", "downloaded", "total", "title",
                 "current", "thumbnail", "uploader", "duration", "kind", "item", "items", "error",
                 "warnings", "created", "started", "finished", "options")


class Manager:
    def __init__(self):
        self.jobs: dict[str, dict] = {}
        self.order: list[str] = []
        self.cv = threading.Condition(threading.RLock())
        self.running = 0
        threading.Thread(target=self._dispatch, daemon=True).start()

    def add(self, url: str, options: dict, meta: dict | None = None) -> dict:
        meta = meta or {}
        job = {
            "id": uuid.uuid4().hex[:10], "url": url, "options": options, "status": "queued",
            "stage": "Waiting in line", "progress": 0, "speed": None, "eta": None, "downloaded": 0,
            "total": 0, "title": meta.get("title") or url, "current": None,
            "thumbnail": meta.get("thumbnail"), "uploader": meta.get("uploader"),
            "duration": meta.get("duration"), "kind": meta.get("kind") or "video",
            "item": None, "items": meta.get("count"), "error": None, "warnings": [], "files": [],
            "created": time.time(), "started": None, "finished": None,
            "_cancel": threading.Event(), "_logger": None,
        }
        with self.cv:
            self.jobs[job["id"]] = job
            self.order.append(job["id"])
            self.cv.notify_all()
        return job

    def _dispatch(self):
        while True:
            with self.cv:
                while True:
                    nxt = next((self.jobs[i] for i in self.order
                                if i in self.jobs and self.jobs[i]["status"] == "queued"), None)
                    if nxt and self.running < max(1, int(SETTINGS.get("concurrency", 2))):
                        break
                    self.cv.wait(timeout=1.0)
                nxt.update(status="starting", stage="Connecting", started=time.time())
                self.running += 1
            threading.Thread(target=self._run, args=(nxt,), daemon=True).start()

    def _run(self, job: dict):
        job["_logger"] = JobLogger(job)
        try:
            opts = build_job_opts(job)
            with yt_dlp.YoutubeDL(opts) as ydl:
                info = ydl.extract_info(job["url"], download=True)
            if job["_cancel"].is_set():
                raise DownloadCancelled()
            _absorb_meta(job, info or {})
            if info and not job["files"]:
                for entry in [info, *(e for e in (info.get("entries") or []) if e)]:
                    for rd in entry.get("requested_downloads") or []:
                        if rd.get("filepath") and os.path.exists(rd["filepath"]):
                            job["files"].append(rd["filepath"])
            if not job["files"]:
                errs = job["_logger"].errors
                raise RuntimeError(errs[-1] if errs else "Nothing was downloaded.")
            failed = len(job["_logger"].errors)
            job.update(status="done", progress=100, stage=f"Done, {failed} item(s) skipped" if failed else "Done",
                       speed=None, eta=None)
            add_history(job)
        except DownloadCancelled:
            job.update(status="cancelled", stage="Cancelled", speed=None, eta=None)
        except Exception as e:  # noqa: BLE001
            if job["_cancel"].is_set():
                job.update(status="cancelled", stage="Cancelled")
            else:
                job.update(status="error", stage="Failed", error=clean_error(e), speed=None, eta=None)
        finally:
            job["finished"] = time.time()
            with self.cv:
                self.running -= 1
                self.cv.notify_all()

    def get(self, jid: str) -> dict:
        job = self.jobs.get(jid)
        if not job:
            abort(404)
        return job

    def cancel(self, jid: str):
        job = self.get(jid)
        job["_cancel"].set()
        if job["status"] == "queued":
            job.update(status="cancelled", stage="Cancelled", finished=time.time())

    def retry(self, jid: str):
        job = self.get(jid)
        if job["status"] in ("error", "cancelled", "done"):
            with self.cv:
                job.update(status="queued", stage="Waiting in line", progress=0, error=None, files=[],
                           warnings=[], _cancel=threading.Event(), finished=None)
                self.order.remove(jid)
                self.order.append(jid)
                self.cv.notify_all()

    def remove(self, jid: str):
        job = self.get(jid)
        job["_cancel"].set()
        with self.cv:
            self.jobs.pop(jid, None)
            if jid in self.order:
                self.order.remove(jid)

    def clear_finished(self):
        for jid in list(self.order):
            if self.jobs[jid]["status"] in ("done", "error", "cancelled"):
                self.remove(jid)

    def public(self, job: dict) -> dict:
        out = {k: job.get(k) for k in PUBLIC_FIELDS}
        out["files"] = [{"name": os.path.basename(f), "exists": os.path.exists(f)} for f in job["files"]]
        return out


MANAGER = Manager()


def add_history(job: dict):
    hist = _read_json(HISTORY_FILE, [])
    hist.insert(0, {
        "id": job["id"], "url": job["url"], "title": job.get("title"), "thumbnail": job.get("thumbnail"),
        "uploader": job.get("uploader"), "mode": job["options"].get("mode", "video"),
        "files": job["files"], "finished": time.time(),
    })
    _write_json(HISTORY_FILE, hist[:500])


# ----------------------------------------------------------------------------- web app

app = Flask(__name__, static_folder=None)
logging.getLogger("werkzeug").setLevel(logging.WARNING)


def is_local() -> bool:
    return request.remote_addr in ("127.0.0.1", "::1", "localhost")


@app.before_request
def guard():
    if request.path.startswith("/api/") and PIN and not is_local():
        if (request.headers.get("X-Reel-Pin") or request.args.get("pin")) != PIN:
            return jsonify(error="PIN required"), 401


@app.get("/")
def index():
    return send_from_directory(STATIC_DIR, "index.html")


@app.get("/sw.js")
def service_worker():
    resp = send_from_directory(STATIC_DIR, "sw.js")
    resp.headers["Service-Worker-Allowed"] = "/"
    resp.headers["Cache-Control"] = "no-cache"
    return resp


@app.get("/manifest.webmanifest")
def manifest():
    return send_from_directory(STATIC_DIR, "manifest.webmanifest", mimetype="application/manifest+json")


@app.get("/static/<path:p>")
def static_files(p):
    return send_from_directory(STATIC_DIR, p)


@app.get("/api/status")
def status():
    return jsonify(version=APP_VERSION, ytdlp=yt_dlp.version.__version__, **tools_status(),
                   settings=SETTINGS, local=is_local(), lan=LAN, platform=sys.platform)


@app.post("/api/settings")
def update_settings():
    data = request.get_json(force=True) or {}
    for k in DEFAULT_SETTINGS:
        if k in data:
            SETTINGS[k] = data[k]
    SETTINGS["concurrency"] = max(1, min(8, int(SETTINGS.get("concurrency") or 2)))
    if SETTINGS.get("rate_limit"):
        if parse_bytes(str(SETTINGS["rate_limit"])) is None:
            return jsonify(error="Speed limit should look like 5M or 800K"), 400
    _write_json(SETTINGS_FILE, SETTINGS)
    with MANAGER.cv:
        MANAGER.cv.notify_all()
    return jsonify(settings=SETTINGS)


def _thumb(info: dict) -> str | None:
    if info.get("thumbnail"):
        return info["thumbnail"]
    thumbs = info.get("thumbnails") or []
    if thumbs:
        return thumbs[-1].get("url")
    if info.get("ie_key", "").startswith("Youtube") or "youtube" in (info.get("url") or ""):
        if info.get("id"):
            return f"https://i.ytimg.com/vi/{info['id']}/mqdefault.jpg"
    return None


@app.post("/api/probe")
def probe():
    data = request.get_json(force=True) or {}
    url = (data.get("url") or "").strip()
    if not url:
        return jsonify(error="No link given"), 400
    logger = JobLogger()
    opts = base_opts(logger)
    opts.update({"skip_download": True, "extract_flat": "in_playlist",
                 "noplaylist": not data.get("whole_playlist", False)})
    try:
        with yt_dlp.YoutubeDL(opts) as ydl:
            info = ydl.extract_info(url, download=False)
    except Exception as e:  # noqa: BLE001
        return jsonify(error=clean_error(e)), 422
    if not info:
        return jsonify(error=logger.errors[-1] if logger.errors else "Could not read this link"), 422

    if info.get("_type") == "playlist" or info.get("entries") is not None:
        entries = [e for e in (info.get("entries") or []) if e]
        return jsonify(
            kind="playlist", url=url, id=info.get("id"), title=info.get("title"),
            uploader=info.get("uploader") or info.get("channel"),
            count=len(entries) or info.get("playlist_count"),
            thumbnail=_thumb(info) or (entries and _thumb(entries[0])),
            entries=[{"index": i + 1, "id": e.get("id"), "title": e.get("title"), "duration": e.get("duration"),
                      "thumbnail": _thumb(e)} for i, e in enumerate(entries[:500])],
        )

    formats = info.get("formats") or []
    audio = [f for f in formats if f.get("vcodec") == "none" and f.get("acodec") not in (None, "none")]
    audio_size = max((f.get("filesize") or f.get("filesize_approx") or 0 for f in audio), default=0)
    sizes: dict[int, int] = {}
    for f in formats:
        # yt-dlp's "res" means the shorter side, so a vertical 1080x1920 Short counts as 1080p
        h = min(f["width"], f["height"]) if f.get("width") and f.get("height") else f.get("height")
        if h and f.get("vcodec") not in (None, "none"):
            size = f.get("filesize") or f.get("filesize_approx") or 0
            if f.get("acodec") in (None, "none"):
                size += audio_size if size else 0
            sizes[h] = max(sizes.get(h, 0), size)
    return jsonify(
        kind="video", url=info.get("webpage_url") or url, id=info.get("id"), title=info.get("title"),
        uploader=info.get("uploader") or info.get("channel"), duration=info.get("duration"),
        view_count=info.get("view_count"), upload_date=info.get("upload_date"), thumbnail=_thumb(info),
        is_live=bool(info.get("is_live")), heights=sorted(sizes, reverse=True),
        sizes={str(k): v for k, v in sizes.items()}, audio_size=audio_size,
        chapters=len(info.get("chapters") or []), subtitles=sorted((info.get("subtitles") or {}).keys())[:40],
        in_playlist="list=" in url,
        is_short="/shorts/" in url or bool(info.get("width") and info.get("height") and info["height"] > info["width"]),
    )


@app.get("/api/jobs")
def list_jobs():
    return jsonify(jobs=[MANAGER.public(MANAGER.jobs[i]) for i in reversed(MANAGER.order) if i in MANAGER.jobs],
                   running=MANAGER.running)


@app.post("/api/jobs")
def add_jobs():
    data = request.get_json(force=True) or {}
    options = data.get("options") or {}
    try:
        parse_time(options.get("trim_start"))
        parse_time(options.get("trim_end"))
    except ValueError:
        return jsonify(error="Trim times should look like 1:30 or 90"), 400
    created = []
    for item in data.get("items") or []:
        if isinstance(item, str):
            item = {"url": item}
        url = (item.get("url") or "").strip()
        if not url:
            continue
        opts = {**options, **(item.get("options") or {})}
        created.append(MANAGER.public(MANAGER.add(url, opts, item.get("meta"))))
    if not created:
        return jsonify(error="No links to download"), 400
    return jsonify(jobs=created)


@app.post("/api/jobs/<jid>/<action>")
def job_action(jid, action):
    if action == "cancel":
        MANAGER.cancel(jid)
    elif action == "retry":
        MANAGER.retry(jid)
    elif action == "reveal":
        if not is_local():
            return jsonify(error="Only available on the computer running Reel"), 403
        job = MANAGER.get(jid)
        existing = [f for f in job["files"] if os.path.exists(f)]
        reveal(existing[0] if existing else Path(SETTINGS["output_dir"]).expanduser())
    else:
        abort(404)
    return jsonify(ok=True)


@app.delete("/api/jobs/<jid>")
def job_delete(jid):
    MANAGER.remove(jid)
    return jsonify(ok=True)


@app.post("/api/jobs/clear")
def jobs_clear():
    MANAGER.clear_finished()
    return jsonify(ok=True)


@app.post("/api/jobs/cancel_all")
def jobs_cancel_all():
    for jid in list(MANAGER.order):
        if MANAGER.jobs[jid]["status"] in ("queued", "starting", "downloading", "processing"):
            MANAGER.cancel(jid)
    return jsonify(ok=True)


@app.get("/api/jobs/<jid>/file/<int:n>")
def job_file(jid, n):
    job = MANAGER.get(jid)
    if n >= len(job["files"]) or not os.path.exists(job["files"][n]):
        abort(404)
    return send_file(job["files"][n], as_attachment=True)


@app.post("/api/open_folder")
def open_folder():
    if not is_local():
        return jsonify(error="Only available on the computer running Reel"), 403
    p = Path(SETTINGS["output_dir"]).expanduser()
    p.mkdir(parents=True, exist_ok=True)
    reveal(p)
    return jsonify(ok=True)


@app.get("/api/history")
def history():
    hist = _read_json(HISTORY_FILE, [])
    for h in hist:
        h["exists"] = any(os.path.exists(f) for f in h.get("files", []))
        h["files"] = [os.path.basename(f) for f in h.get("files", [])]
    return jsonify(history=hist)


@app.delete("/api/history")
def history_clear():
    _write_json(HISTORY_FILE, [])
    return jsonify(ok=True)


@app.post("/api/update")
def update_ytdlp():
    if not is_local():
        return jsonify(error="Only available on the computer running Reel"), 403
    r = subprocess.run([sys.executable, "-m", "pip", "install", "-U", "yt-dlp[default]"],
                       capture_output=True, text=True, timeout=300)
    ok = r.returncode == 0
    return jsonify(ok=ok, output=(r.stdout + r.stderr)[-1500:],
                   message="Updated. Restart Reel to use the new version." if ok else "Update failed.")


def reveal(path) -> None:
    path = str(path)
    try:
        if sys.platform.startswith("win"):
            if os.path.isfile(path):
                subprocess.Popen(["explorer", "/select,", path])
            else:
                os.startfile(path)  # type: ignore[attr-defined]
        elif sys.platform == "darwin":
            subprocess.Popen(["open", "-R", path] if os.path.isfile(path) else ["open", path])
        else:
            subprocess.Popen(["xdg-open", os.path.dirname(path) if os.path.isfile(path) else path])
    except Exception:  # noqa: BLE001
        pass


def lan_ip() -> str:
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("10.255.255.255", 1))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:  # noqa: BLE001
        return "127.0.0.1"


def main():
    global PIN, LAN
    ap = argparse.ArgumentParser(description="Reel: local YouTube downloader")
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--lan", action="store_true", help="allow phones/tablets on your Wi-Fi to use Reel (PIN protected)")
    ap.add_argument("--no-browser", action="store_true")
    args = ap.parse_args()

    LAN = args.lan
    host = "0.0.0.0" if LAN else "127.0.0.1"
    url = f"http://127.0.0.1:{args.port}"
    t = tools_status()
    print(f"\n  ● Reel {APP_VERSION}  ·  yt-dlp {yt_dlp.version.__version__}")
    print(f"    ffmpeg: {'found' if t['ffmpeg'] else 'MISSING (merging, MP3 and extras disabled)'}")
    print(f"    JS runtime: {t['js_runtime'] or 'MISSING (install Deno; YouTube needs it)'}")
    print(f"    Saving to: {Path(SETTINGS['output_dir']).expanduser()}")
    print(f"\n    Open {url}")
    if LAN:
        PIN = f"{secrets.randbelow(10**6):06d}"
        print(f"    On your phone: http://{lan_ip()}:{args.port}   PIN: {PIN}")
    print("    Press Ctrl+C to quit.\n")
    if not args.no_browser:
        def _open():
            if IS_TERMUX and shutil.which("termux-open-url"):
                subprocess.Popen(["termux-open-url", url])
            else:
                webbrowser.open(url)
        threading.Timer(1.2, _open).start()
    app.run(host=host, port=args.port, threaded=True, debug=False, use_reloader=False)


if __name__ == "__main__":
    main()
