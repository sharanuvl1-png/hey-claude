#!/usr/bin/env bash
# Reel launcher for macOS / Linux. Pass --lan to use it from your phone on the same Wi-Fi.
set -e
cd "$(dirname "$0")"
PY=$(command -v python3 || command -v python) || { echo "Python 3.10+ is needed"; exit 1; }
if [ ! -d .venv ]; then echo "Setting up Reel for the first time..."; "$PY" -m venv .venv; fi
. .venv/bin/activate
python -m pip install -q --disable-pip-version-check -r requirements.txt
command -v ffmpeg >/dev/null || echo "[!] ffmpeg not found. macOS: brew install ffmpeg · Ubuntu: sudo apt install ffmpeg"
command -v deno >/dev/null || command -v node >/dev/null || echo "[!] No JavaScript runtime. Install Deno: https://deno.com (brew install deno)"
exec python app.py "$@"
