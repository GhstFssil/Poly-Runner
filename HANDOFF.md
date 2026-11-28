# Handoff (2026-11-28, evening)

## Goal
Clear the npm warnings from the desktop app install: Node 18 too old, 18 vulnerabilities, Electron 33 out of support. Shipped as v202 (desktop app 1.3.3).

## Done
- `desktop/package.json`: Electron ^45.5.0, electron-builder ^26.18.1, app 1.3.1; `package-lock.json` committed. Audit: 18 (1 critical, 13 high) down to 6 moderate, all in build tools.
- `build-and-install.sh` stops with a message on Node older than 22.12; `desktop/README.md` has the nvm steps.
- Tested here: release zips built with `tools/build_release.py`, `build-and-install.sh` run from the desktop zip, AppImage launched headless: game loads, `window.polyrunner` intact, Update says Up to date, real install of the live zip worked (16 files). `fu/upd1.py` passes.
- CHANGELOG v202, label v202, ARCHITECTURE desktop line.
- 1.3.2: `build-and-install.sh` loads nvm itself (double-click shells skip ~/.bashrc and saw apt's Node 18) and waits for Enter on errors. Game label kept at v202 (Ricky).
- 1.3.3: install window always waits for Enter (Ricky prefers terminals that stay open). `pages.yml` offers the highest desktop zip, since releases keep old zips; this session cannot delete release files.

## In progress
- Nothing.

## Decisions
- Ricky: app version 1.3.1, push to main.
- Mine: game label bumped to v202 per the shipping rule (desktop change triggers the release).

## Next steps
1. Ricky: install Node 22 with nvm, then run `build-and-install.sh` from `polyrunner-desktop-1.3.3.zip` on the v202 release. He can delete the old 1.3.1 and 1.3.2 zips on v202 by hand (optional now).

## Gotchas
- Headless tests need `--use-angle=swiftshader --enable-unsafe-swiftshader`, or WebGL fails and the menu never wires up.
- electron-builder warns desktopName is unset (window grouping on Linux); harmless.
- Shallow clone: `git -c push.negotiate=true push`. Tests leave `shots/` behind; don't commit it.
