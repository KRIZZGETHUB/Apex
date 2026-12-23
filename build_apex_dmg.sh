#!/bin/zsh
# ============================================
#  Apex Auto Clicker — one-command Mac builder
#  Builds Apex.app AND Apex.dmg on macOS
# ============================================
set -e
cd "$(dirname "$0")/Apex"

echo "==> 1/4 Installing dependencies..."
python3 -m pip install --quiet PyQt6 pynput pyinstaller

echo "==> 2/4 Building Apex.app with the Apex icon..."
python3 -m PyInstaller --windowed --noconfirm --clean \
    --name "Apex" \
    --icon "icon.icns" \
    main.py

echo "==> 3/4 Creating the DMG installer..."
rm -f ../Apex.dmg
hdiutil create -volname "Apex Auto Clicker" \
    -srcfolder "dist/Apex.app" \
    -ov -format UDZO \
    "../Apex.dmg"

echo ""
echo "============================================"
echo " ✅ DONE!"
echo "    App : dist/Apex.app"
echo "    DMG : ../Apex.dmg"
echo "============================================"
echo ""
echo "Optional: open the DMG to check it:"
echo "    open ../Apex.dmg"
echo ""
echo "To publish on GitHub, upload Apex.dmg as a Release:"
echo "  1. Go to your repo on github.com"
echo "  2. Releases -> Draft a new release"
echo "  3. Drag Apex.dmg into the attachment box"
echo "  4. Publish release"
