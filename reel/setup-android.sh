#!/data/data/com.termux/files/usr/bin/bash
# Reel on Android, running on the phone itself (inside Termux).
# 1) Install Termux from F-Droid (https://f-droid.org/packages/com.termux/). The Play Store version is outdated.
# 2) In Termux run:
#      curl -fsSL https://raw.githubusercontent.com/sharanuvl1-png/hey-claude/main/reel/setup-android.sh | bash
# 3) After that, just type:  reel
set -e
echo "● Installing Reel on this phone…"
termux-setup-storage || true          # lets Reel save into your phone's Downloads folder
pkg update -y
pkg install -y python ffmpeg nodejs-lts git
REEL_DIR="$HOME/reel-app"
if [ -d "$REEL_DIR/.git" ]; then
  git -C "$REEL_DIR" pull --ff-only
else
  git clone --depth 1 https://github.com/sharanuvl1-png/hey-claude "$REEL_DIR"
fi
pip install --upgrade flask "yt-dlp[default]" || pip install --upgrade flask yt-dlp yt-dlp-ejs mutagen
cat > "$PREFIX/bin/reel" <<'RUN'
#!/data/data/com.termux/files/usr/bin/bash
cd "$HOME/reel-app/reel" && git -C "$HOME/reel-app" pull -q --ff-only 2>/dev/null; python app.py "$@"
RUN
chmod +x "$PREFIX/bin/reel"
echo
echo "✓ Done. Type  reel  to start it. Chrome opens Reel; tap ⋮ → Install app."
echo "  Then share any YouTube video or Short to Reel from the YouTube app."
