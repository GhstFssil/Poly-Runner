# Handoff

## Goal
Path Editor 3D View (Ricky 2026-11-28/30): all decided stages done on `next` (for v211): view, click to select, column handles, G carry, camera readout. BACKLOG entry removed. Ask before publishing.

## Done (on `next`, for v211)
- Stage 1: `◉ 3D View` (`pe3D`) replaces Live preview; host `src/ui/path-editor-host.js` (`v3Start` / `v3Stop` / `v3Build` / `v3Rebuild` / `v3Frame`, state `V3`); loop hands the frame to `v3Frame` while `v3On`. Space locks the mouse, WASD fly, Q up, E down, wheel speed, F flies to the selection; crosshair `#v3Hair`; yellow rings (`V3.marks`, polled 0.15 s).
- Stage 2: `v3Pick` -> editor `HOST.__pe.pickAt` / `pickId` (footprints at map zoom 4, fallbacks near the hit / line of sight). Column handles `#gripKeys`, `#gripSide`, `#v3Grip` (`polyrunner-pe-cols`).
- Stage 3 (carry): G -> `v3CarryStart` asks the editor `carryShot()` (spots + the map's drawing of the selection on a canvas) -> a flat see-through plane (CanvasTexture, depthTest off) plus the rings ride `camera + dir * dist` each frame (`v3CarryPlace`); offsets kept in world (group spacing; camera turns don't turn it). Shift+wheel distance (deltaY or deltaX, 4-600). G drops (`v3CarryDrop(false)`), right-click drops onto the ground (`true`; camera y moves by the same drop, so it stays in the crosshair), Esc cancels. Clicks don't pick while carrying. Drop = editor `carryDrop(moves)`: one `snap()`, `place2` (path snapping as a map drag), true Y: ground-sitting stays on the ground if within 0.75 of it, else `ya` = y - `SB.y0` (and `o.y` deleted, as the inspector does); right-click drop deletes `ya`; gaps never get one; joined pieces ride along. Note in `pe3DMsg` counts ground stamps that would get a fixed height.
- Camera readout `#v3Where` (Ricky 2026-11-30): top left of the 3D View, `X Y Z facing ±X/±Z` (X, Z map units; Y from `SB.y0`, like the inspector).
- Editor-side hooks live in `tools/mk_pe_embed.py` (the glue appended to the embed), not `path-editor.html`. Shortcuts panel lists G, Shift+Wheel, Right-click, Esc.
- Tests: `fu/v3view1.py`, `fu/v3pick1.py`, `fu/v3carry1.py` (in each SWEEP-*.md map). CHANGELOG v211 has 4 lines; GLOSSARY: carry, camera readout.

## Next steps
- Ricky: try G carry in a browser (pointer lock and right-click aren't fully exercised headless).
- Ricky: build Oceana Crags Act 2 (Level 4) on the `crags2` ground; then `OFFICIAL_L4`.

## Gotchas
- `tests/mk_test.py` hooks on the exact line `    renderer.render(scene, camera);`: keep other render calls off a line of their own.
- After Ctrl+Z the editor clears the selection: tests re-pick before the next G.
- `v3pick1.py` Shift+click checks are flaky (one of the two fails at random, before stage 3 too).
- Headless: `Rig(draw=False)` draws nothing; use `draw=True` for screenshots. Fly tests set `__v3dbg({sp:400})`.
- A `//` comment mid-line in an object literal swallowed the keys after it; put new keys on their own line.
- Flaky: `fu/deckstamp.py`, `fu/climb1.py`, `fu/comet3.py`, `fu/comet1.py` (Fly line), `fu/cam1.py`. Don't run two browser tests at once.
