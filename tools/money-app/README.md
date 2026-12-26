# My Money (Android)

A small Android app that shows the private "Where my money is" page like a real app.

- Ships with **no money details**. The page is imported on the phone from its `.html` file
  (picker, or Share / Open with from Dropbox or Files).
- Stored encrypted (AES-256, key in the Android Keystore) in app-private storage; excluded from backups.
- Opens only after fingerprint, face or the phone PIN; locks again after 1 minute in the background.
- **No INTERNET permission** and all web requests are blocked, so nothing can leave the phone.
- Screenshots and the recent-apps preview are blocked.

Built by `.github/workflows/money-app.yml`, published as release `money-app` (`MyMoney.apk`).
Never commit the page itself or any personal data to this repo.
