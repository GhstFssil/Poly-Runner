#!/usr/bin/env bash
# Poly Runner: builds the AppImage from this folder and puts launchers on your Desktop.
# Run it from a terminal:   bash build-and-install.sh      (or right-click > Run as a Program)
set -e
cd "$(dirname "$(readlink -f "$0")")"

# The window stays open when the script ends, done or stopped, until Enter is pressed.
trap 'st=$?; if [ -t 0 ]; then echo; if [ $st -ne 0 ]; then echo "Stopped (error $st). Press Enter to close."; else echo "Finished. Press Enter to close."; fi; read -r _; fi' EXIT

# A double-click or "Run as a Program" shell skips ~/.bashrc, so nvm's Node isn't on PATH: load nvm here.
export NVM_DIR="${NVM_DIR:-$HOME/.nvm}"
if [ -s "$NVM_DIR/nvm.sh" ]; then
  set +e   # nvm's own script isn't written for set -e
  . "$NVM_DIR/nvm.sh"
  nvm use --silent default >/dev/null 2>&1 || nvm use --silent 22 >/dev/null 2>&1
  set -e
fi

# Without the game beside it the app builds with no game inside and would replace a working one with a blank window.
[ -f game/index.html ] || { echo "There is no game/index.html in this folder. Run this from the unzipped desktop app download, which has the game inside."; exit 1; }

say() { printf '\n== %s\n' "$1"; }
need() { command -v "$1" >/dev/null 2>&1 || { echo "Missing '$1'. $2"; exit 1; }; }
need node "Install Node.js 22 first with nvm (see desktop/README.md)"
need npm  "Install npm first:      sudo apt install npm"
NODE_MAJOR="$(node -p 'process.versions.node.split(".").map(Number).slice(0,2).join(" ")' 2>/dev/null || echo "0 0")"
set -- $NODE_MAJOR
if [ "$1" -lt 22 ] || { [ "$1" -eq 22 ] && [ "$2" -lt 12 ]; }; then
  echo "Node $(node -v) is too old: the app's build tools need Node 22.12 or newer."
  echo "Install it with nvm (see desktop/README.md), open a new terminal, then run this again."
  exit 1
fi

say "Installing build tools (first time takes a few minutes)"
npm install

say "Building the AppImage"
npm run dist

APPIMG="$(ls -t dist/*.AppImage 2>/dev/null | head -n1)"
[ -n "$APPIMG" ] || { echo "The build finished but no AppImage turned up in dist/."; exit 1; }

say "Installing to ~/PolyRunner"
mkdir -p "$HOME/PolyRunner"
cp -f "$APPIMG" "$HOME/PolyRunner/PolyRunner.AppImage"
cp -f icon.png "$HOME/PolyRunner/icon.png"
chmod +x "$HOME/PolyRunner/PolyRunner.AppImage"

# AppImages need FUSE 2; without it they have to unpack themselves each time.
FLAGS="--no-sandbox"
if ! ldconfig -p 2>/dev/null | grep -q 'libfuse\.so\.2'; then FLAGS="--appimage-extract-and-run --no-sandbox"; echo "(FUSE 2 not found, so the launcher will use --appimage-extract-and-run)"; fi

# the run command, as a script you can double-click or run from a terminal
cat > "$HOME/PolyRunner/run-polyrunner.sh" <<RUN
#!/usr/bin/env bash
exec "\$HOME/PolyRunner/PolyRunner.AppImage" $FLAGS "\$@"
RUN
chmod +x "$HOME/PolyRunner/run-polyrunner.sh"

DESK="$(xdg-user-dir DESKTOP 2>/dev/null || true)"; [ -d "$DESK" ] || DESK="$HOME/Desktop"; mkdir -p "$DESK"

say "Putting launchers on $DESK"
cat > "$DESK/PolyRunner.desktop" <<DT
[Desktop Entry]
Type=Application
Name=Poly Runner
Comment=A 3D platformer starring Molly
Exec=$HOME/PolyRunner/PolyRunner.AppImage $FLAGS
Icon=$HOME/PolyRunner/icon.png
Terminal=false
Categories=Game;
DT
chmod +x "$DESK/PolyRunner.desktop"
gio set "$DESK/PolyRunner.desktop" metadata::trusted true 2>/dev/null || true   # lets GNOME run it without "Allow Launching"
cp -f "$HOME/PolyRunner/run-polyrunner.sh" "$DESK/Run Poly Runner.sh"
chmod +x "$DESK/Run Poly Runner.sh"

say "Done"
echo "Double-click 'Poly Runner' on your Desktop. If it only opens as text, right-click it and choose 'Allow Launching'."
echo "Or run it from a terminal:  $HOME/PolyRunner/run-polyrunner.sh"
