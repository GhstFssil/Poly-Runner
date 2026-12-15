# Nightly 2026-12-14 05:00, path-editor-edges: Editor edge cases & etc., slice 6 of 8

## Share
`desktop/` (not `package-lock.json`) and `site/index.html`: the desktop app's window, menu, backups, Update button and installer script, and the downloads page. First pass over this slice.

## Looked at and run
- `node --check` on all four desktop scripts and `bash -n` on the installer: clean.
- Release zips built into /tmp with `tools/build_release.py` (fonts read from `/srv/releases/.deps`), then `update.js` run on the real game zip: installs 16 files, a second run over it gives the same, your own extra files are kept, no temporary folder is left (path with a space). Empty, junk and truncated downloads are refused.
- `backup.js` driven directly: blank and invalid layouts never replace a backup, unchanged text is skipped, an unknown kind is refused, 40 snapshots are kept, no .tmp files left.
- The names in `latest.json` match the builder, the release hook, `update.js` and the page. The page at 320 px: no sideways overflow; a missing or broken `latest.json` shows the Releases link; no errors.
- Not run: the Electron window itself (none can open headless), and `npm install` / the AppImage build.

## Fixed
1. `build-and-install.sh` run from a folder with no `game/` (such as the repository's own `desktop/`) went on to build and copy an app with no game inside over the installed one. It now stops first with a message. Test: `tests/ui/installer_no_game.py` (failed 3 of 3 before, passes after). The installer from the built desktop zip still gets past the new check.
2. A comment in `site/index.html` said `pages.yml` puts the downloads beside the page; it is the home server's release hook. Comment only.

## Left for Ricky (BACKLOG.md)
- [ ] (C261214) path-editor-edges: The desktop app always plays the update folder over its built-in game, so installing a newer app still shows the older game until she is updated by the button or Game > Use built-in version; should the newer of the two win?; Rec: yes, compare the version labels (55%); desktop/main.js gameDir
- [ ] (C261214) path-editor-edges: The downloads page says to "paste its contents over ~/.config/PolyRunner/game", which with the unzipped download can give game/game and change nothing; reword to "paste what is inside the game folder over ..."?; Rec: yes (80%); site/index.html (and the release notes written by the server hook)
- [ ] (C261214) path-editor-edges: Efficiency: tests/setup.sh installs no fonts, so the release build cannot run in a sweep clone without hunting for them (tools/mk_electron.py expects /tmp/fx); have setup.sh put them there?; Q: make it?; Rec: yes (70%); tests/setup.sh

## Noted, nothing asked
- A layout with a drawn path but no stamps is counted as blank, so it gets no file backup.
- The hour the clocks go back gets no new dated snapshot (`layout-latest.json` still updates).
- The page's "All versions" and fallback links point at GitHub releases, which stop growing when B5 retires the workflows.
- `tools/mk_electron.py` reads fonts from `/tmp/fx`, which `tests/setup.sh` does not make: for slice 7 next.
- No shared branch conflicted. The next three slices are fixed folders (7, 8) and path editor row 1: none flagged as oversized.

## Time and efficiency
2 min, efficiency 85. Biggest waste: the first release build and probe failed because the fonts were not where `tools/mk_electron.py` expects them.

Counts: built 0, added 0, asked 3, resolved 0, own 2
