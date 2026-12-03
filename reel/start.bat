@echo off
title Reel
cd /d "%~dp0"
where python >nul 2>nul || (echo Python 3.10+ is needed: https://www.python.org/downloads/  ^(tick "Add python.exe to PATH"^) & pause & exit /b 1)
if not exist .venv (
  echo Setting up Reel for the first time...
  python -m venv .venv || (pause & exit /b 1)
)
call .venv\Scripts\activate.bat
python -m pip install -q --disable-pip-version-check -r requirements.txt
where ffmpeg >nul 2>nul || echo [!] ffmpeg not found. Install it with:  winget install Gyan.FFmpeg
where deno >nul 2>nul || where node >nul 2>nul || echo [!] No JavaScript runtime. Install Deno with:  winget install DenoLand.Deno
python app.py %*
pause
