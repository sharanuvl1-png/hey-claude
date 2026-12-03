# Mehitha

A small personal Android AI assistant. Open the app and chat with Mehitha: type, or tap the mic and speak.

- Answers come from Claude (with your Claude API key) plus your phone's own data: spending from SMS, bills, the daily stock scan, WhatsApp and app messages, documents and reminders.
- Suggestion chips for the common asks: brief me, any alerts, spending report, odd charges, check a stock, what did I miss, weekly review, remind me, find a document.
- Questions you speak are read back aloud; typed answers have a **Read aloud** button. Each chat keeps its context for follow-ups; **+** starts a new chat.
- Without an API key, Mehitha hands the question to the Claude app instead (the voice/full builds type it in for you).
- Nothing listens in the background: the microphone is only on after you tap it.

## Install

1. Every push to `main` builds the app. Open the repository's **Releases** page on your phone and download the APK from the latest build (e.g. `hey-claude-full-build32.apk`).
2. Open the file and allow "Install unknown apps" for your browser or Files app when asked.
3. Open **Mehitha**, tap ⚙ **Settings** and add your Claude API key. Microphone, Dropbox and phone-data access are optional and live there too.

## Technical charts (swing trading)

`tools/techchart/techchart.py` builds a daily + 4H swing-trade analysis for any NSE stock from real prices (Yahoo Finance): EMA20/50/200, MACD, RSI with divergences, swing structure, chart patterns, candlestick signals, key levels, entry/targets/stop-loss and a final verdict, plus an annotated chart image.

Run it from the **Actions → Technical chart → Run workflow** button with a company name (for example `PC Jeweller`). The chart and report are saved to the `charts` branch under `<SYMBOL>/<date>.png` and `.md`. Everything is rules-based and educational, not investment advice.

## Nifty 100 swing board (website)

A phone-friendly website with two tabs: every Nifty 100 stock, and the top 20 Nifty Midcap 150 stocks picked by the daily scan's own ranking (technical score + fundamentals + 6-month performance). Each stock gets your Technical chart analysis: price and day change, final recommendation (Buy now / Buy on dip / Wait / Avoid) with confidence and grade, entry zone, stop-loss, targets, key levels, patterns, the breakout-rule status from `breakout_rules.json`, the annotated chart and the full written report. Filter by recommendation, search, and sort by best setup, gainers, losers or RSI.

Also on the board: a Smallcap top 20 tab (Nifty Smallcap 250, same ranking), a ★ watchlist (saved on your phone) with alerts when a starred stock's call changes, **What changed** since the last scan, a **Track record** of past calls (5, 10 and 20 trading days later vs the Nifty 50, saved on the `swing-history` branch), a results-date warning, a sector heatmap, a position-size helper and a built-in helper that explains every field. It installs on a phone as an app.

The **Support & Resistance** tab puts the Nifty 100 and the Nifty Midcap 150's top 30 (the Midcap tab's 20 plus ranks 21 to 30) in one table judged only by the support & resistance rule: Breakout (close above the 20-day high close on 1.5× volume, or the breakout rules passed), Buy at support (within 2% of support, trend not down, reward-to-risk 1.5× or better), At support · careful, Near resistance (within 2%) and Mid-range. Stop is the bottom of the support zone and the target the bottom of the resistance zone, both from the scan's own levels. The tab has its own **track record**: every scan saves each stock's S/R signal (in `sr_calls` on the `swing-history` branch, separate from the verdict calls), and each new signal is scored 5, 10 and 20 trading days later against the Nifty 50, plus whether the target or the stop came first.

The **My portfolio** tab shows your own holdings without putting them on this public site. You load a holdings file (JSON made from your CDSL statement) on your phone; it is kept only in that browser's storage (`sb.pf`) and never uploaded or committed. Stocks the board scans get the latest close and the board's call; funds, bonds and the gold bond keep the statement's values. The tab groups everything into stocks, mutual funds, bonds and gold, and flags bond issuers over 5% of the total, bonds maturing within a year and very small stock holdings. You can load a newer statement or remove the holdings from the phone at any time.

Optional phone notifications for your watchlist: add a `WATCHLIST` secret (comma-separated symbols, e.g. `TCS,RELIANCE`) next to the `NTFY_TOPIC` secret used by the breakout alerts. The board then pushes through ntfy when one of them turns Buy now or breaks out.

- Address: `https://sharanuvl1-png.github.io/hey-claude/`
- One-time setup: **Settings → Pages → Build and deployment → Source: GitHub Actions**.
- The **Nifty 100 swing board** action rebuilds it at 11:15 AM, 1:45 PM and 4:20 PM IST on weekdays, or any time from **Actions → Nifty 100 swing board → Run workflow**. Each scan takes about 10 minutes.
- Code: `tools/techchart/dashboard.py` (analysis) and `tools/techchart/site/index.html` (page). Prices come from Yahoo Finance and can be about 15 minutes behind NSE. Analysis only: nothing here places an order.

## Speak Up (speaking practice app)

A phone app for getting confident faster when you're put on the spot: `https://sharanuvl1-png.github.io/hey-claude/speak/` (Chrome ⋮ → Install app).

- **Hot seat drills:** a random question (business-leader, exec hot seat, leadership, speaking up in meetings, everyday), optional thinking time, then a 30 s to 5 min timer. The chosen framework's steps light up as the time runs, so you always know what to say next.
- **Frameworks and openers:** PREP, What · So what · Now what, Business lens (customer, cost, revenue, next), Situation · Complication · Resolution, Past · Present · Future and Headline first, plus first-10-seconds lines and ways to buy a few seconds.
- **Business lens:** what leadership hears behind each support metric, and a translator that turns a people or ops win into a revenue, cost, customer or risk statement using your own numbers (it never invents any).
- **Warm up for a meeting:** build your first 30 seconds and say it out loud three times, recorded.
- **Calm in 90 s:** physiological sigh, box breathing, grounding, posture, your first line and a reframe.
- **Recording and self-review:** listen back, rate five things, note nerves before and after; optional live transcript counts filler words and words per minute.
- **Progress:** streak, weekly speak-up challenges for real meetings, nerves and self-rating trends.

Everything (ratings, notes, recordings) stays in the phone's browser storage; nothing is uploaded. Code: `speak/`. It's published with the site by the **Nifty 100 swing board** action (any run, or **Run workflow**).

## Tiki's Learning Island (kids app)

A learning app for a 4-year-old, built from the Turtles Play Home Nursery Syllabus 2026-27, with a harder "Big Explorer" level for age 5. Tiki the turtle speaks every question aloud (the phone's own text-to-speech), so no reading is needed. Stars and stickers reward progress; nothing leaves the phone.

- **Little Learner (nursery):** pre-writing lines, A–Z, sentences, family words, numbers 1–20, pre-math (big/small, tall/short, more/less, heavy/light, full/empty, same/different), shapes, colours, myself, home and school, seasons, transport, fruits, vegetables, animals, healthy food, hygiene, road safety, planting trees, dustbins, manners, living and non-living. Letters, strokes and numbers can be traced with a finger.
- **Big Explorer (age 5):** small letters, first sounds, 3-letter words, missing letters, numbers to 50, adding and taking away, patterns, odd one out, opposites, community helpers, more shapes and colours.
- **Learns on her own:** Today's Adventure (a new 5-step path each day), "watch me" tracing demos, glowing hints after two wrong tries, drag-and-drop sorting, tap-to-explore letter and number boards, and a colour-mixing lab.
- **Rhymes & Prayers:** 10 rhymes, 5 of them sung to their real tunes (ABC song, Twinkle, Baa Baa, Row Row, Rain Rain) with word-by-word karaoke and a learn-line-by-line mode; 27 slokas and mantras (morning, study, meals, evening, bedtime, Ganesha, Shiva, Krishna, Rama, Hanuman, Durga, peace mantras, short chants) chanted over a tanpura drone with Devanagari, transliteration and meaning. A parent can record their own singing for any song; it stays on the phone.
- Address: `https://sharanuvl1-png.github.io/hey-claude/kids/`. In Chrome on Android tap **⋮ → Add to Home screen → Install** to get it as an app that also works offline.
- Code: `kids/index.html` (the whole app), `kids/sw.js` (offline), `kids/manifest.webmanifest` and icons. The **Nifty 100 swing board** action publishes it with the site, so a change goes live on that action's next run.

## Reel (YouTube video downloader)

Download videos, **Shorts**, playlists, channels and audio from one link or fifty, with previews, quality and size per format, MP3/M4A/Opus/FLAC, subtitles, cover art, SponsorBlock, trimming, presets, a live queue and history. It runs on your own computer, or on the Android phone itself through Termux, where it installs as an app and shows up in the YouTube app's **Share** menu.

- Computer: install Python, ffmpeg and Deno, then double-click `reel/start.bat` (Windows) or run `reel/start.sh` (Mac and Linux).
- Android phone: in Termux run `curl -fsSL https://raw.githubusercontent.com/sharanuvl1-png/hey-claude/main/reel/setup-android.sh | bash`, then `reel`, then Chrome **⋮ → Install app**.
- iPhone: start it on the computer with `--lan` and add the shown address to the Home Screen.
- Full guide: `reel/README.md`. It isn't published to the website because it needs its own server (yt-dlp) to run. Download only what you own or have permission to keep.

## Ghumakkad travel site

Moved to its own repository, [ghumakkad](https://github.com/sharanuvl1-png/ghumakkad), at `https://sharanuvl1-png.github.io/ghumakkad/`, so it installs as its own phone app. `travel/index.html` here only redirects the old address.

## Nifty 100 breakout alerts

`tools/techchart/breakouts.py` watches all Nifty 100 stocks and alerts when one breaks out by the rules in `tools/techchart/breakout_rules.json`. Default: price crosses above its nearest resistance (the "Breakout level" on the charts) on volume at least 1.5x the 50-day average, above the 50 and 200-day EMAs with the 200-day EMA rising, RSI 50–80, within 25% of the 52-week high, closing in the top half of the day's range and beating the Nifty 50 over 3 months. Edit that file to change or switch off any rule.

Each alert carries the full Technical chart analysis (verdict, grade, confidence, trend, entry, stop-loss, targets, key levels, patterns, candles) and the chart image itself, which shows in the phone notification. Tapping opens the full analysis.

- The **Nifty 100 breakouts** action runs every 30 minutes from 9:45 AM to 3:15 PM IST on weekdays, and at 3:45 PM to say whether each breakout held at the close. Prices come from Yahoo Finance and can be up to 15 minutes behind NSE; GitHub can also start scheduled runs a few minutes late.
- Results go to `BREAKOUTS.json` on the `breakouts` branch. The Mehitha app checks it every 15 minutes on market days and shows each alert once; "any alerts?" reads them back.
- Optional instant push: install the ntfy app, subscribe to a long random topic name, and save that name as the repository secret `NTFY_TOPIC`.
- Analysis only. Nothing here places, changes or cancels an order.

## Phone data for Mehitha

The app can copy phone data into a private Dropbox **App folder** (`/Apps/<your app name>/`) so Claude's Dropbox connector can search it:

| Folder | What | How often |
|---|---|---|
| `sms/YYYY-MM.md` | Text messages (OTPs skipped), with contact names | every 30 min |
| `notifications/DATE.txt` | WhatsApp and other app messages, captured from notifications from the day you enable it | every 30 min |
| `files/index.tsv` | Path, size and date of every file in Download, Documents, DCIM, Pictures, WhatsApp media… | every 30 min |
| `files/docs/…` | Documents (PDF, Word, Excel, …, up to 25 MB) from Download, Documents and WhatsApp Documents | every 30 min |
| `requests/NAME.txt` → `requested/` | Put a phone path or part of a file name in a request file; the phone uploads that file (up to 140 MB) within a few minutes (longer while the phone is asleep) | every ~3 min |

Setup: create a Dropbox app (Scoped access → App folder) with `files.content.write`, `files.content.read` and `files.metadata.read`, paste its App key in Mehitha Settings, approve, paste the code back, then grant SMS, all-files and notification access. WhatsApp has no API for chat history, so older chats need **Export chat** into Dropbox.

## Leader Lab (business leader coach)

A phone app to grow from people leader to business leader in support operations: about three minutes a day.

- **Learn:** 28 short lessons in nine modules: the shift to business leader, support economics (cost per contact, contact rate, capacity, automation value), CSAT to revenue, P&L basics, business cases and ROI, strategic thinking, executive communication, stakeholders and influence, and voice in the room. Each has a support-ops example (illustrative numbers), a quick check and a "use it this week" action. Lessons can be read aloud.
- **Practice:** On the spot (an executive question, 10 seconds to think, 60 to answer, then a self-score), So what? (turn an ops metric into business impact), Number sense (support-economics sums) and a bank of business questions.
- **Tools:** one-pager builder (SCQA), meeting prep (one number, one question, speak early), and calculators for cost per contact, capacity, ROI and payback, and retention value.
- **Me:** streak, module progress, monthly self-assessment on eight business-leader skills, weekly reflection, a business-wins log for appraisals, journal, and backup or restore.
- Address: `https://sharanuvl1-png.github.io/hey-claude/lead/`. In Chrome on Android tap **⋮ → Add to Home screen → Install**. Everything stays on the phone.
- Code: `lead/index.html` (app), `lead/content.js` (lessons, drills and prompts), `lead/sw.js` (offline), manifest and icons. The **Nifty 100 swing board** action publishes it with the site.
