# 🏔️ Apex — Auto Clicker for macOS

Dark dashboard-style auto clicker with a custom Apex icon, packaged as a real Mac app and DMG installer.

> ⚠️ **Warning:** Many Roblox games ban auto-clickers. Only use it in games that allow it, at your own risk.

## ✨ Features
- Left / Right / Middle mouse button
- 0.1 – 20.0 clicks per second (slider)
- Optional click limit (auto-stop)
- **F6 hotkey** — works even while the game is focused
- Live click counter
- Dark dashboard interface, custom "Apex" icon

## 🚀 Quick start (2 options)

### Option A — Just run it
```bash
cd Apex
python3 -m pip install -r requirements.txt
python3 main.py
```

### Option B — Build the .app and .dmg (one command)
```bash
zsh build_apex_dmg.sh
```
This creates:
- `dist/Apex.app` — double-clickable Mac app with the Apex icon
- `Apex.dmg` — installer you can share/upload to GitHub Releases

## 🔐 macOS permission (first run only)
System Settings → Privacy & Security → **Accessibility** → enable **Terminal** (or Apex.app). Then restart the app.

## 🎮 Usage
Set speed → press **F6** to start, **F6** to stop.

## 📤 Publish the DMG on GitHub
1. Push this repo to GitHub (`git init && git add . && git commit -m "Apex" && git push`)
2. On your repo page: **Releases → Draft a new release**
3. Drag `Apex.dmg` into the attachments
4. Click **Publish release** ✅

## ⚖️ Disclaimer
For educational purposes. Auto-clicking may violate game Terms of Service. You are responsible for how you use Apex.
