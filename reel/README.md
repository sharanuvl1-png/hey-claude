# Reel: video downloader

Reel downloads YouTube videos, **Shorts**, playlists, whole channels and audio. It runs on your own computer or Android phone and opens in your browser. Under the hood it uses [yt-dlp](https://github.com/yt-dlp/yt-dlp) and ffmpeg.

> Save only what you own or have permission to keep. YouTube's terms limit downloading outside its own app, and YouTube Premium's offline downloads are meant for the YouTube app only.

## What it does

- **Single, batch or file input:** paste one link, a whole messy block of text (Reel picks out the links, drops duplicates and accepts bare video IDs), or drop in a `.txt`, `.csv` or `.html` file. You can also paste or drag links anywhere on the page.
- **Preview before you download:** you see the thumbnail, channel, views, date, chapters, subtitle languages and the file size for every quality.
- **Shorts:** paste a `/shorts/` link, or a channel's Shorts tab (`youtube.com/@name/shorts`) to grab them all. Shorts get a vertical preview, and their quality is measured on the short side, so a vertical 1080×1920 Short counts as 1080p.
- **Playlists and channels:** you pick episodes with checkboxes (All, None, Invert) or type ranges like `1-5,8,12-`. Each playlist goes into its own numbered folder.
- **Video:** Best, 4K, 1440, 1080, 720, 480 or 360, in MP4, MKV or WEBM. The "Max compatibility" option prefers H.264 and AAC.
- **Audio only:** MP3, M4A, Opus, FLAC or WAV, at Best VBR, 320, 256, 192 or 128 kbps.
- **Extras:** embedded cover art, tags and chapters, subtitles (any languages, optionally auto-generated, embedded or saved as .srt), SponsorBlock to cut sponsor segments, one file per chapter, and trimming by start and end time.
- **Presets:** Best video, Phone 720p, 1080p + subs, Podcast MP3, Music Opus and Lossless FLAC are built in, and you can save your own.
- **Live queue:** a filmstrip progress bar shows speed, ETA, size and the current stage (downloading, merging, embedding). You can run 1 to 6 downloads in parallel, and cancel, retry, show the file in its folder or save it to the device. A chime and a notification sound when a download finishes.
- **History:** search past downloads and load any of them again.
- **YouTube Premium and private videos:** Settings → *Sign in with browser cookies* (Chrome, Edge, Firefox, Brave, Safari…) or a `cookies.txt`. This gives you Premium streams, members-only and age-restricted videos.
- **Keyboard shortcuts:** `/` focuses the link box, `Ctrl+Enter` downloads and `Ctrl+V` pastes anywhere.

## Run it on a computer (Windows, Mac, Linux)

1. Install **Python 3.10+** (on Windows, tick *Add python.exe to PATH*).
2. Install **ffmpeg** (it merges HD video with its audio and converts audio):
   Windows `winget install Gyan.FFmpeg` · Mac `brew install ffmpeg` · Ubuntu `sudo apt install ffmpeg`
3. Install **Deno** (YouTube now needs a JavaScript runtime for many formats):
   Windows `winget install DenoLand.Deno` · Mac `brew install deno` · others: https://deno.com
4. Double-click **`start.bat`** (Windows), or run `./start.sh` (Mac and Linux). The first start sets everything up, then Reel opens at `http://127.0.0.1:8765`.

Files are saved to `Downloads/Reel` (you can change this in Settings).

## Install it on your phone as an app

### Android: runs on the phone itself

1. Install **Termux** from F-Droid: https://f-droid.org/packages/com.termux/ (the Play Store version is outdated).
2. Open Termux and paste:
   ```
   curl -fsSL https://raw.githubusercontent.com/sharanuvl1-png/hey-claude/main/reel/setup-android.sh | bash
   ```
   Allow storage access when asked, so files land in your phone's **Downloads/Reel**.
3. Type `reel`. Chrome opens Reel; tap **⋮ → Install app**.
4. Now in the **YouTube app**, tap **Share → Reel** on any video or Short, and it opens in Reel ready to download.

Reel needs to be running in Termux while you use it (type `reel`). A Termux:Widget home-screen shortcut can start it with one tap.

### iPhone (or any phone): uses Reel on your computer over Wi-Fi

1. On the computer, start Reel with `start.bat --lan` or `./start.sh --lan`. The window shows a phone address and a 6-digit PIN.
2. Open that address in Safari or Chrome on the phone and enter the PIN.
3. Safari: **Share → Add to Home Screen**. Chrome: **⋮ → Add to Home screen**.
4. Downloads are saved on the computer; tap a finished file (↓) to save a copy to the phone.

Why no Play Store or App Store app: both stores ban YouTube downloaders, so Reel installs as a web app instead.

## When something breaks

- **"Sign in to confirm you're not a bot"** or **private/members-only videos:** turn on browser cookies in Settings.
- **Downloads suddenly fail:** YouTube changes often. Click **Settings → Update yt-dlp**, then restart Reel.
- **Chrome or Edge cookies fail on Windows:** close the browser first, or use Firefox, or export a `cookies.txt`.
- **Only low quality, or no MP3:** ffmpeg isn't installed (the header chip turns red).

## Files

`app.py` (server, queue and yt-dlp options) · `static/index.html` (the whole UI) · `static/sw.js` and `static/manifest.webmanifest` (phone install and the Share target) · `start.bat`, `start.sh` and `setup-android.sh` (launchers). Settings and history are kept in `~/.reel/`.
