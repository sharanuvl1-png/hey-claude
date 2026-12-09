; Claude Dual - Windows installer (built in GitHub Actions with NSIS)
Unicode true
!define APPNAME "Claude Dual"
!ifndef VERSION
  !define VERSION "1.0.0"
!endif
Name "${APPNAME}"
OutFile "ClaudeDual-Setup.exe"
RequestExecutionLevel user
InstallDir "$LOCALAPPDATA\ClaudeDual"
SetCompressor /SOLID lzma
!include "MUI2.nsh"
!define MUI_ICON "${NSISDIR}\Contrib\Graphics\Icons\modern-install.ico"
!define MUI_WELCOMEPAGE_TITLE "Claude Office + Claude Personal"
!define MUI_WELCOMEPAGE_TEXT "This adds two icons to your Desktop and Start menu:$\r$\n$\r$\n  - Claude Personal: your normal Claude$\r$\n  - Claude Office: a second Claude with its own sign-in$\r$\n$\r$\nThe Claude desktop app must already be installed."
!define MUI_FINISHPAGE_TITLE "All set!"
!define MUI_FINISHPAGE_TEXT "To sign in to your office account the first time:$\r$\n$\r$\n1. Open the 'Claude Office sign-in' icon.$\r$\n2. Sign in with your office account in the Claude Office window.$\r$\n3. When the browser says 'Finish sign-in', click Open Claude.$\r$\n$\r$\nAfter that, just use the 'Claude Office' icon."
!insertmacro MUI_PAGE_WELCOME
!insertmacro MUI_PAGE_INSTFILES
!insertmacro MUI_PAGE_FINISH
!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES
!insertmacro MUI_LANGUAGE "English"

!define UNINSTKEY "Software\Microsoft\Windows\CurrentVersion\Uninstall\ClaudeDual"

Section "Install"
  SetOutPath "$INSTDIR\setup"
  File "Launch-Claude.ps1"
  File "Setup-ClaudeDual.ps1"
  nsExec::ExecToLog '"$SYSDIR\WindowsPowerShell\v1.0\powershell.exe" -NoProfile -ExecutionPolicy Bypass -File "$INSTDIR\setup\Setup-ClaudeDual.ps1"'
  Pop $0
  WriteUninstaller "$INSTDIR\Uninstall.exe"
  WriteRegStr HKCU "${UNINSTKEY}" "DisplayName" "${APPNAME}"
  WriteRegStr HKCU "${UNINSTKEY}" "DisplayVersion" "${VERSION}"
  WriteRegStr HKCU "${UNINSTKEY}" "Publisher" "sharanuvl1-png"
  WriteRegStr HKCU "${UNINSTKEY}" "UninstallString" '"$INSTDIR\Uninstall.exe"'
  WriteRegStr HKCU "${UNINSTKEY}" "QuietUninstallString" '"$INSTDIR\Uninstall.exe" /S'
  WriteRegDWORD HKCU "${UNINSTKEY}" "NoModify" 1
  WriteRegDWORD HKCU "${UNINSTKEY}" "NoRepair" 1
SectionEnd

Section "Uninstall"
  nsExec::ExecToLog '"$SYSDIR\WindowsPowerShell\v1.0\powershell.exe" -NoProfile -ExecutionPolicy Bypass -File "$INSTDIR\setup\Setup-ClaudeDual.ps1" -Uninstall'
  Pop $0
  Delete "$INSTDIR\setup\Launch-Claude.ps1"
  Delete "$INSTDIR\setup\Setup-ClaudeDual.ps1"
  RMDir "$INSTDIR\setup"
  Delete "$INSTDIR\Uninstall.exe"
  DeleteRegKey HKCU "${UNINSTKEY}"
  ; Office sign-in data in $INSTDIR\Office is kept so reinstalling keeps you signed in.
SectionEnd
