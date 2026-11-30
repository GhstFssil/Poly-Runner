# Handoff

## Goal
Path Editor 3D View (BACKLOG, Ricky 2026-11-30). Stages 1 (view) and 2 (click to select) and the column handles done; stage 3 (G carries the selection; design in BACKLOG) next. Work on `next`; ask before publishing.

## Done (on `next`, for v211)
- Stage 1: `◉ 3D View` button (`pe3D`, `pe3DMsg`; `HOST.__v3On`, `__v3Toggle`, `__v3`, `__v3Msg`, `__v3Reset`) replaces Live preview. Host (`src/ui/path-editor-host.js`): `v3Start` / `v3Stop` / `v3Build` / `v3Rebuild` / `v3Frame`, state in `V3`. The loop (`src/core/loop.js`) hands the whole frame to `v3Frame` while `v3On`: game paused, Molly hidden, chunks / trees / Segs / sun / Act 2's sea follow the camera, fog `V3_FOG` 800 and `VIEW_AHEAD` `V3_VIEW` 820 while on (restored off).
- Controls: Space locks / frees the mouse (window capture listener: the 3D View's keys come first, the paused game never sees a key); while locked WASD fly along the look, Q up, E down, wheel speed (4-400 u/s); F flies to the selection (any time, not typing). Crosshair `#v3Hair`. Selection: editor `HOST.__pe.selIds()`, polled every 0.15 s; yellow ring + beam per stamp (max 60) at `sbShowY`, drawn through the ground.
- Layout: 3D (45%) | Shortcuts (with a 3D View keys section, `.k3d`) | side panel (sticky; Inspector `order:-1` at its top, accent border) | 2D map; `.app.v3` class while on.
- Off: Molly respawns at the start, paused. Play in Sandbox works from the 3D View.
- Test `fu/v3view1.py` (added to the Path Editor line of each SWEEP-*.md test map). CHANGELOG v211 entry; GLOSSARY "3D View".

- Stage 2: `v3Pick` raycasts the scene (skips sky, Molly, rings, hidden things) and asks the editor `HOST.__pe.pickAt(x, z, add)`: footprints as at map zoom 4 (the map's zoom must not widen a 3D click), nearest first, again cycles; fallbacks: nearest stamp within 6 of the hit, then the stamp nearest the line of sight (up to 25 past the hit; finds caves when the camera is inside rock). Sky / empty ground clears. Locked: click = crosshair. After a pick the map canvas has focus, so Delete, Ctrl+Z etc. reach the editor (locked too: only fly keys are taken). F refreshes the rings first.
- Column handles: `#gripKeys`, `#gripSide` (in the editor, `.app.v3` grid `--kw`, `--sw`) and `#v3Grip` (host, `V3.split` 20-80%); kept in `polyrunner-pe-cols`. Test `fu/v3pick1.py`.

## Decisions (Ricky, 2026-11-30)
- Stage 2 picks by the editor's own footprints, not mesh ids (terrain stamps have no meshes). No Molly in the 3D View; it replaces Live preview entirely; Q up, E down; crosshair; Space toggles the mouse lock; Inspector and Shortcuts between the 3D View and the map.

## Next steps
- Stage 3 per BACKLOG: G picks up / drops; see-through copy on the crosshair line every frame, commit on drop (one undo step, editor snapping); Shift+wheel distance (read deltaX too); right-click snaps straight down and the camera follows; Esc cancels.
- Ricky: build Oceana Crags Act 2 (Level 4) on the `crags2` ground; then `OFFICIAL_L4`.

## Gotchas
- `tests/mk_test.py` hooks on the exact line `    renderer.render(scene, camera);`: keep any other render call off a line of its own.
- The 2D map is narrow in the 3D View (~290 px at 1600 wide).
- Headless frames are slow: fly tests set `__v3dbg({sp:400})`.
- `pefuzz.py` reports `errs 1` on `next` before this change too.
- A `//` comment mid-line in an object literal swallowed the keys after it; put new keys on their own line.
- Flaky: `fu/deckstamp.py`, `fu/climb1.py`, `fu/comet3.py`, `fu/comet1.py` (Fly line), `fu/cam1.py`. Don't run two browser tests at once.
- Game internals aren't globals in tests: use `__dbg()` / `__v3dbg()`.
