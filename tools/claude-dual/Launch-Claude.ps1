<#
  Launch-Claude.ps1  -  opens one Claude desktop window for a named profile.

  -Name Personal  : the normal Claude app (your existing sign-in, nothing changes)
  -Name Office    : a second, fully separate Claude with its own data folder
  Any other name     : another separate Claude (e.g. -Name Test)
  -FinishSignIn      : after signing in through the browser, right-click
                       "Open Claude" > Copy link, then run this. It sends the
                       sign-in to this profile instead of the normal app.

  The Claude program is found fresh on every launch, so app updates do not
  break the shortcuts.
#>
param(
  [string]$Name = 'Office',
  [switch]$FinishSignIn,  # get ready to catch the browser's claude:// sign-in link for this profile
  [string]$Url,           # a claude:// link to hand to this profile (used by the sign-in catcher)
  [switch]$Cleanup        # put the claude:// link handler back the way it was
)
$ErrorActionPreference = 'Stop'
$Root = Join-Path $env:LOCALAPPDATA 'ClaudeDual'

function Show-Error($msg) {
  if ($env:CLAUDEDUAL_NOUI) { Write-Output "ERROR: $msg"; return }
  Add-Type -AssemblyName PresentationFramework | Out-Null
  [System.Windows.MessageBox]::Show($msg, 'Claude Dual') | Out-Null
}

# ---- Sign-in catcher -------------------------------------------------------
# Browser sign-in ends with a claude:// link that Windows sends to the normal
# (Personal) app. For a few minutes we point claude:// links at this profile
# instead, then put everything back exactly as it was.
$ClassKey = 'HKCU:\Software\Classes\claude'
$StateKey = 'HKCU:\Software\ClaudeDual'

function Enable-Catcher {
  New-Item -Path $StateKey -Force | Out-Null
  $existed = Test-Path "$ClassKey\shell\open\command"
  $prev = ''
  if ($existed) { $prev = (Get-Item "$ClassKey\shell\open\command").GetValue('') }
  if (-not (Get-ItemProperty $StateKey -Name CatcherOn -ErrorAction SilentlyContinue)) {
    Set-ItemProperty $StateKey -Name PrevExisted -Value ([int]$existed)
    Set-ItemProperty $StateKey -Name PrevCommand -Value ([string]$prev)
  }
  Set-ItemProperty $StateKey -Name CatcherOn -Value 1
  New-Item -Path "$ClassKey\shell\open\command" -Force | Out-Null
  Set-ItemProperty $ClassKey -Name '(default)' -Value 'URL:Claude'
  Set-ItemProperty $ClassKey -Name 'URL Protocol' -Value ''
  $ps = Join-Path $env:SystemRoot 'System32\WindowsPowerShell\v1.0\powershell.exe'
  $cmd = "`"$ps`" -NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File `"$PSCommandPath`" -Name $Name -Url `"%1`""
  Set-ItemProperty "$ClassKey\shell\open\command" -Name '(default)' -Value $cmd
}

function Disable-Catcher {
  $st = Get-ItemProperty $StateKey -ErrorAction SilentlyContinue
  if (-not $st -or -not $st.CatcherOn) { return }
  if ($st.PrevExisted -eq 1) {
    Set-ItemProperty "$ClassKey\shell\open\command" -Name '(default)' -Value $st.PrevCommand
  } else {
    Remove-Item -Path $ClassKey -Recurse -Force -ErrorAction SilentlyContinue
  }
  Remove-ItemProperty $StateKey -Name CatcherOn, PrevExisted, PrevCommand -ErrorAction SilentlyContinue
}

if ($Cleanup) { Disable-Catcher; exit 0 }

function Get-ClaudeStore {
  # Microsoft Store / MSIX install (the default from claude.ai/download today)
  $pkg = Get-AppxPackage -ErrorAction SilentlyContinue |
         Where-Object { $_.Name -match 'Claude' -and $_.Publisher -match 'Anthropic' } |
         Sort-Object Version -Descending | Select-Object -First 1
  if (-not $pkg) { return $null }
  $exe = Get-ChildItem -Path $pkg.InstallLocation -Filter 'claude.exe' -Recurse -ErrorAction SilentlyContinue |
         Sort-Object { $_.FullName.Length } | Select-Object -First 1
  $appId = 'Claude'
  try {
    $m = Get-AppxPackageManifest -Package $pkg.PackageFullName
    $appId = @($m.Package.Applications.Application)[0].Id
  } catch {}
  [pscustomobject]@{ Kind='Store'; Exe=$exe.FullName; Aumid="$($pkg.PackageFamilyName)!$appId" }
}

function Get-ClaudeClassic {
  # Older installer (Squirrel) or per-user Programs install
  $squirrel = Join-Path $env:LOCALAPPDATA 'AnthropicClaude'
  if (Test-Path $squirrel) {
    $latest = Get-ChildItem $squirrel -Directory -Filter 'app-*' -ErrorAction SilentlyContinue |
              Sort-Object { [version]($_.Name -replace '^app-','' -replace '[^0-9.].*$','') } -Descending |
              Select-Object -First 1
    if ($latest -and (Test-Path (Join-Path $latest.FullName 'claude.exe'))) {
      return [pscustomobject]@{ Kind='Classic'; Exe=(Join-Path $latest.FullName 'claude.exe'); Aumid=$null }
    }
    if (Test-Path (Join-Path $squirrel 'claude.exe')) {
      return [pscustomobject]@{ Kind='Classic'; Exe=(Join-Path $squirrel 'claude.exe'); Aumid=$null }
    }
  }
  foreach ($p in @("$env:LOCALAPPDATA\Programs\Claude\Claude.exe", "$env:ProgramFiles\Claude\Claude.exe")) {
    if (Test-Path $p) { return [pscustomobject]@{ Kind='Classic'; Exe=$p; Aumid=$null } }
  }
  $null
}

$claude = Get-ClaudeStore
if (-not $claude -or -not $claude.Exe) { $c2 = Get-ClaudeClassic; if ($c2) { $claude = $c2 } }
if (-not $claude) {
  Show-Error "Claude desktop app not found. Install it from claude.ai/download, then try again."
  exit 1
}

if ($Name -eq 'Personal') {
  # Open the normal app exactly as the Start menu would, so your current sign-in is kept.
  if ($claude.Kind -eq 'Store' -and $claude.Aumid) {
    Start-Process "shell:AppsFolder\$($claude.Aumid)"
  } else {
    Start-Process -FilePath $claude.Exe
  }
  exit 0
}

if (-not $claude.Exe -or -not (Test-Path $claude.Exe)) {
  Show-Error "Found Claude, but could not locate claude.exe to start a second copy."
  exit 1
}

$dataDir = Join-Path $Root $Name
New-Item -ItemType Directory -Force -Path $dataDir | Out-Null

$argsList = @("--user-data-dir=`"$dataDir`"")


function Show-Info($msg) {
  if ($env:CLAUDEDUAL_NOUI) { Write-Output $msg; return }
  Add-Type -AssemblyName PresentationFramework | Out-Null
  [System.Windows.MessageBox]::Show($msg, "Claude $Name sign-in") | Out-Null
}

if ($Url) {
  Disable-Catcher
  $argsList += "`"$Url`""
}
elseif ($FinishSignIn) {
  Add-Type -AssemblyName System.Windows.Forms | Out-Null
  $clip = ''
  try { $clip = ([System.Windows.Forms.Clipboard]::GetText()).Trim() } catch {}
  if ($clip -match '^claude://') {
    # Backup path: the user copied the "Open Claude" link.
    [System.Windows.Forms.Clipboard]::Clear()
    $argsList += "`"$clip`""
  } else {
    Enable-Catcher
    # Undo automatically after 5 minutes even if no link arrives.
    $ps = Join-Path $env:SystemRoot 'System32\WindowsPowerShell\v1.0\powershell.exe'
    Start-Process $ps -WindowStyle Hidden -ArgumentList @('-NoProfile','-ExecutionPolicy','Bypass','-Command',
      "Start-Sleep 300; & '$PSCommandPath' -Name $Name -Cleanup ; exit") | Out-Null
    if (-not (Get-Process claude -ErrorAction SilentlyContinue | Where-Object { $_.Path -eq $claude.Exe })) {
      Start-Process -FilePath $claude.Exe -ArgumentList $argsList -WorkingDirectory (Split-Path $claude.Exe)
    }
    Show-Info ("Ready to sign in to Claude $Name.`n`n" +
      "1. In the Claude $Name window, sign in with your $Name account.`n" +
      "2. When the browser says 'Finish sign-in in the Claude app', click 'Open Claude' (choose Allow/Open if asked).`n`n" +
      "It will now finish in Claude $Name.")
    exit 0
  }
}

# A separate --user-data-dir gives this window its own sign-in, chats cache,
# settings and single-instance lock, so it runs next to the normal app.
Start-Process -FilePath $claude.Exe -ArgumentList $argsList -WorkingDirectory (Split-Path $claude.Exe)
