@echo off
rem Removes the Claude Dual shortcuts. Add /data to also delete the Office profile data.
if /I "%1"=="/data" (
  powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0Setup-ClaudeDual.ps1" -Uninstall -RemoveData
) else (
  powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0Setup-ClaudeDual.ps1" -Uninstall
)
echo.
pause
