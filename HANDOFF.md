# Handoff

## Goal
Rig Editor backlog plus three animation items (Ricky, 2026-11-29), v208 shipped 2026-11-29 (steps 1, 2 and the Sunset Hill fix). Plan: 1 fold part controls, 2 drift arm swing + Comet Hover speeds + star turn speeds, 3 face controls, 4 hair volume (weld the hair's edges to the head), 5 corner stretch points.

## Done (v208)
- Step 1: part controls fold (`details.fold`, Collapse All / Open All, localStorage `rigFold`). Test `fu/fold1.py`.
- Step 2: Drift Arm Swing `dA.swingL` / `dA.swingR` (editor only, baked into the drift clips: Save to game). Test `fu/driftarm1.py`; `mk_test.py` now exposes `poseFor` in `__rigdbg`.
- Step 2: Comet Hover speeds (`comet.ho` / `h2` / `h3` at `comet.hov.zip0/1/2`, `hovTier`, `hovVals`) and star turn speeds (`comet.hov.spinA0-2` / `spinB0-2`, `comet.fly.spinA/B`); `cometUpgrade` fills them from older settings; `hov.lean`, `hov.spinS` retired (kept for the upgrade). Shipped `comet-settings.json` carries the new stats. Test `fu/hovtier1.py`.
- Sunset Hill: Player start removed from `sunset-hill.json`, so she spawns at the origin. `fu/lv3.py` checks it.

## Done (v209)
- Step 3: face controls `face.irisX/irisY/pupilW/pupilH/noseW/noseL/noseD/noseY/cornerUpL/R/cornerOutL/R` (defaults = old look; canvas +x = her left). Test `fu/face2.py`; `__rigdbg` exposes `faceSheet`.
- Step 4: hair cap welded (`headFeatures`): patches picked at volume 1, edge points stay at volume 1, full Hair Volume `HAIR_RAMP` (2) grid steps in; locks no longer move with Hair Volume (Ricky OK'd; lock positions to get freer controls later). Test `fu/hairvol1.py`.

- Shipped settings: Ricky's Rig Editor export (2026-11-29) is now `molly-settings.json` (with `mn.*`) and `comet-settings.json`; models re-baked. Ricky chose: Drift Arm Swing 0 for both, Comet shares Molly's Faceplant. Tests that pinned old shipped values now read the shipped files (driftgrip, driftarm1, hovtier1, ringlet1; mirror1 sets Comet's Part Position 0).
- v209 published.

## Next steps
- Step 5: corner stretch points.
- Later (Ricky): hair locks' positions more freely adjustable.

## Gotchas
- A `//` comment added mid-line in an object literal swallowed the keys after it; the build's swallowed-code check did NOT catch it (Fly's stats went undefined, flyBlend NaN). Put new keys on their own line.
- `fu/comet3.py` is flaky on main too (different checks fail run to run).
- `__comet()` now also returns `tier` and `fx` (ankle / back star angles).
- Game internals aren't globals in tests: use `__dbg()`.
