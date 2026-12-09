@echo off
rem Double-click me to set up "Claude Personal" and "Claude Office" shortcuts.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0Setup-ClaudeDual.ps1" %*
echo.
pause
