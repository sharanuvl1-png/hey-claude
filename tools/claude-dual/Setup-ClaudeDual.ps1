<#
  Setup-ClaudeDual.ps1  -  one-time setup.

  Copies the launcher to %LOCALAPPDATA%\ClaudeDual and creates two shortcuts
  on your Desktop and in the Start menu:
     "Claude Personal"  - your normal Claude
     "Claude Office"    - a second Claude with its own separate sign-in

  Run again any time; it is safe. Use -Uninstall to remove the shortcuts
  (add -RemoveData to also delete the Office profile data).
#>
param(
  [string[]]$Profiles = @('Personal','Office'),
  [switch]$Uninstall,
  [switch]$RemoveData
)
$ErrorActionPreference = 'Stop'
$Root      = Join-Path $env:LOCALAPPDATA 'ClaudeDual'
$Launcher  = Join-Path $Root 'Launch-Claude.ps1'
$Desktop   = [Environment]::GetFolderPath('Desktop')
$StartMenu = Join-Path ([Environment]::GetFolderPath('Programs')) 'Claude Dual'

if ($Uninstall) {
  foreach ($p in $Profiles) {
    Remove-Item -Force -ErrorAction SilentlyContinue (Join-Path $Desktop "Claude $p.lnk"), (Join-Path $Desktop "Claude $p sign-in.lnk")
  }
  Remove-Item -Recurse -Force -ErrorAction SilentlyContinue $StartMenu
  if ($RemoveData) { Remove-Item -Recurse -Force -ErrorAction SilentlyContinue $Root }
  else { Remove-Item -Force -ErrorAction SilentlyContinue $Launcher }
  Write-Host 'Claude Dual removed.' -ForegroundColor Green
  return
}

New-Item -ItemType Directory -Force -Path $Root, $StartMenu | Out-Null
Copy-Item -Force (Join-Path $PSScriptRoot 'Launch-Claude.ps1') $Launcher

# Use the Claude icon for the shortcuts if we can find it.
. {
  $icon = "$env:SystemRoot\System32\shell32.dll,13"
  $pkg = Get-AppxPackage -ErrorAction SilentlyContinue |
         Where-Object { $_.Name -match 'Claude' -and $_.Publisher -match 'Anthropic' } | Select-Object -First 1
  $exe = $null
  if ($pkg) { $exe = Get-ChildItem $pkg.InstallLocation -Filter 'claude.exe' -Recurse -ErrorAction SilentlyContinue | Select-Object -First 1 }
  if (-not $exe -and (Test-Path "$env:LOCALAPPDATA\AnthropicClaude\claude.exe")) { $exe = Get-Item "$env:LOCALAPPDATA\AnthropicClaude\claude.exe" }
  if ($exe) {
    # Store-app files can't be used as icons directly, so copy the exe icon out.
    try {
      Add-Type -AssemblyName System.Drawing
      $ico = Join-Path $Root 'claude.ico'
      $i = [System.Drawing.Icon]::ExtractAssociatedIcon($exe.FullName)
      $fs = [IO.File]::Create($ico); $i.Save($fs); $fs.Close()
      $icon = "$ico,0"
    } catch {}
  }
  $script:IconLocation = $icon
}

$shell = New-Object -ComObject WScript.Shell
$ps = Join-Path $env:SystemRoot 'System32\WindowsPowerShell\v1.0\powershell.exe'
foreach ($p in $Profiles) {
  foreach ($dir in @($Desktop, $StartMenu)) {
    $lnk = $shell.CreateShortcut((Join-Path $dir "Claude $p.lnk"))
    $lnk.TargetPath       = $ps
    $lnk.Arguments        = "-NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File `"$Launcher`" -Name $p"
    $lnk.WorkingDirectory = $Root
    $lnk.IconLocation     = $script:IconLocation
    $lnk.Description      = "Claude ($p)"
    $lnk.WindowStyle      = 7   # start minimized so no console flashes
    $lnk.Save()
    if ($p -ne 'Personal') {
      $lnk = $shell.CreateShortcut((Join-Path $dir "Claude $p sign-in.lnk"))
      $lnk.TargetPath       = $ps
      $lnk.Arguments        = "-NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -STA -File `"$Launcher`" -Name $p -FinishSignIn"
      $lnk.WorkingDirectory = $Root
      $lnk.IconLocation     = $script:IconLocation
      $lnk.Description      = "Finish Claude ($p) sign-in from a copied link"
      $lnk.WindowStyle      = 7
      $lnk.Save()
    }
  }
}

Write-Host ''
Write-Host 'Done! You now have these shortcuts on your Desktop and in Start:' -ForegroundColor Green
$Profiles | ForEach-Object { Write-Host "   Claude $_" }
Write-Host ''
Write-Host 'Open "Claude Personal" first, then "Claude Office" and sign in with your office account.'
Write-Host 'If the browser says "Finish sign-in in the Claude app": right-click "Open Claude",'
Write-Host 'choose "Copy link", then open the "Claude Office sign-in" shortcut.'
