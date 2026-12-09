# Claude Dual: two Claude desktop apps side by side (Windows)

Gives you two Start menu and Desktop shortcuts:

| Shortcut | What it opens |
|---|---|
| **Claude Personal** | Your normal Claude app, with your current sign-in |
| **Claude Office** | A second Claude window with its own separate sign-in, settings and data |

Both can be open at the same time.

## Install (one time)

1. In your browser, download **Install-Claude-Dual.cmd** (one file, nothing to unzip).
2. Double-click it. If Windows says "Windows protected your PC", click **More info → Run anyway**.
3. Open **Claude Personal**, then **Claude Office**, and sign in to Office with your work account.

**Sign-in tip:** in the Office window, choose **Continue with email** and type the code from the email.
Buttons like "Continue with Google" open your browser and send you back through a `claude://` link,
which Windows hands to the normal (Personal) app, not the Office one.

## How it works

Claude desktop is an Electron app. Starting `claude.exe` with
`--user-data-dir=<folder>` gives that window its own profile and its own
"only one copy" lock, so it runs next to the normal app.
Office data lives in `%LOCALAPPDATA%\ClaudeDual\Office`.
The launcher finds `claude.exe` fresh each time (Store/MSIX or older installer),
so Claude updates don't break the shortcuts.

Want a third one? Run `Setup-ClaudeDual.ps1 -Profiles Personal,Office,Test`.

## Remove

Double-click **Uninstall.cmd** (shortcuts only), or run `Uninstall.cmd /data` to also delete the Office profile data.

## Limits

- Not an official Anthropic feature; a Claude update could change this behaviour.
- Claude Code / MCP settings (`claude_desktop_config.json`) for Office live in the Office data folder, separate from Personal.

## For developers

`Install-Claude-Dual.cmd` is a single-file build of `Setup-ClaudeDual.ps1` + `Launch-Claude.ps1`
(the batch header runs the PowerShell below `#PSSTART`). Rebuild it after editing either script.
