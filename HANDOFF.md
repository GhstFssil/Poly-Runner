# Handoff (2026-11-28, evening)

## Goal
Ricky's picks after v200: backlog cleanup, Supersede for Ledges, Mirror Bulge 1 for Comet's torso, Update button (Tavern step 2), then Wind. All on `next`, not published.

## Done
- BACKLOG: face assets, Comet Lock Heading, Tavern step 1 removed (docs-only on `main`); Ledge Supersede and Update button removed on `next`.
- Ledge Supersede: `sandbox.js` keeps a superseding ledge (not one on an Oceana deck) in `B.sups` as discs along it (`k: 'ledge'`, `sbSupD` measures the footprint); its bottom is `level3H` at its start without sups. `sbLedge` doesn't cut a superseding ledge by itself. A true Y is still its top at the start. Path Editor offers Supersede on ledges. `fu/sup1.py` covers it.
- Comet: Mirror Bulge 1 on both torso parts in `comet-settings.json` (bulge 2 written mirrored); comet.glb re-baked, molly.glb unchanged.
- Update button `#bUpd` (`page-body.html`, `.updBtn`, `menu-wiring.js`): desktop app checks `latest.json`, a second click installs, then the app reloads; browser or apps before 1.3 open the Downloads page. `desktop/update.js` (own zip reader, merges `game/` into `~/.config/PolyRunner/game`, path checks), IPC in `main.js`/`preload.js`. Desktop app 1.3.0. `fu/upd1.py`; also tried by hand against the live v200 zip (16 files).
- Wind (`wind` strip): Path Editor object (`windDraw`, fields `wdir dh dv acc top wcyc on off phase`); sandbox zones in `B.windH` (squared 1-unit boxes, ground cached per box via `sbFoot`), `sbWindAt`/`sbWindDv` on `B.T`; runner push in `loop.js` after the slope pull (vector sum into speed/heading; upward lifts once it beats GRAV); mobs `mobWind` (push velocity `pwx/pwz`, Gazers also `pwy`/`pyo`, their home drifts too); streaks `sbWindFx`. `fu/wind1.py`.
- CHANGELOG v201 entry (label still v200 until publish); GLOSSARY: Update button, Supersede for Ledges.

## In progress
- Nothing.

## Decisions
- Ricky: ledges Supersede from their starting height.
- Mine: the Update button needs desktop app 1.3 (new IPC). Older apps and browsers get the Downloads page. Installing merges, so files the zip lacks stay.
- Ricky (Wind): direction along the strip or fixed, settable top speed, same strength everywhere inside, same on ground/air/Hover, cycle option, faint streaks, pushes all mobs incl. idle.
- Mine (Wind): walking mobs get no vertical push (Gazers do); friction still acts on a runner who isn't running, so a weak wind barely moves her standing; strongest wind wins where two overlap.

## Next steps
1. Publish when Ricky says: merge `next` into `main`, bump the label to v201. The desktop zip then carries app 1.3.0; reinstall the app once to get the button working.

## Gotchas
- `bake_models.py` re-bakes molly.glb too: check it is unchanged (it was here).
- `fu/gazer.py` fails at "hp with Barrier on" before these changes too (laser timing flaky).
- `net.fetch` in main.js; the Update check can't run in tests, so `upd1.py` mocks `window.polyrunner`.
- Shallow clone: `git -c push.negotiate=true push`. Tests leave `shots/` behind; don't commit it.
