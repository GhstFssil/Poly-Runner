#!/bin/sh
# One-time setup for the test harness in a fresh session: three.js r128 for the offline test page, then the hooked test copy of the game.
T="$(cd "$(dirname "$0")" && pwd)"   # this folder, wherever the repo is cloned
mkdir -p /tmp/polyrun-work/t /tmp/polyrun-work/shots && cd /tmp/polyrun-work/t && { [ -d node_modules/three ] || npm install three@0.128.0 --no-audit --no-fund; }
# the desktop build's fonts, where tools/mk_electron.py looks for them
mkdir -p /tmp/fx && cd /tmp/fx && { [ -d node_modules/@fontsource/ibm-plex-mono ] || npm install @fontsource/rubik@5.3.0 @fontsource/dm-mono@5.3.0 @fontsource/press-start-2p@5.3.0 @fontsource/ibm-plex-sans@5.3.0 @fontsource/ibm-plex-mono@5.3.0 --no-audit --no-fund; }
cd "$T" && python3 mk_test.py
