# Handoff

## Goal
Rig Editor point editing (Ricky 2026-11-30): six stages on `next`. All six done; unpublished as v212. Ask before publishing; Ricky picks the version split.

## Done (on next, unpublished: v212)
- Stages 1 to 5: rings fixed at 2, Hair its own part, See-through; Points tool with lasting IDs and edits; add / delete points; Ctrl+R / Ctrl+L mirror copies (desktop Reload on F5); hair locks one by one, undo / redo, Controls column. Path Editor 3D View mobs fix. Details: ARCHITECTURE.md (Rig Editor tools), GLOSSARY.md (Points, point ID, point edits, weld points).
- Stage 6 (2026-12-01): weld stats `wHip.*` / `wShoulder.*` (`cutBody`, `cutLimb` cm; `tilt` deg, + = further back at the front, by figure z from the limb root; `rows` whole; `bulge` cm, out from the limb's axis, sin across the bridge), group Welds in rig-editor-start.html. All 0: same model (points1 unchanged). Rows > 0 use `bridgeRows` (same walk as `bridgeLoops`, rungs split into rows); 0 keeps `bridgeLoops`.
- Weld points: `weldPoints` (in `rebuild`, inside the weld's try, after the mirror copy): IDs `<limb key>:weld.<b|l|r<k>>@<deg>` (b body cut edge, l limb cut edge), PTPOS recorded, edits via `ptFig` on the limb prim, then the ptOps that reference weld points (or points added on them) run on the body list and each limb list. `weldMirror`'s `pt` now carries `cut` / `wr`. `PIDV` now holds any part's ID (body facets at a cut can be built on). `ptJac` treats weld points as round-the-axis. Test `fu/points5.py`.

## In progress
- Nothing.

## Decisions (Ricky, 2026-11-30 / 12-01)
- Rings frozen at 2; points keep lasting IDs and surface coordinates; deleting is free (holes fill flat); no automatic mirroring; locks placed one by one, each with Thickness and Keep Out of Mirroring.
- (Claude, stage 6, unreviewed) Weld points belong to the limb (dots on Thighs / Upper Arms); the hip's centre-line points belong to the left thigh; weld point edits apply after the welds (they don't exist before).

## Next steps
- Ricky: try stage 6, then publish v212 (or split) when happy.

## Gotchas
- Weld point IDs are by rounded angle: a big stat change can shift which loop point gets which degree (edits on it then follow the new holder).
- Big Cut Tilt / Cut Back can make a cut not come out as one loop: that joint falls back to the unwelded build (as before for any weld).
- `buildSeg` has its own local `rad` (a function): use `Math.PI/180` there.
- Fill rings come and go by the ring spacing rule as stats change; their edits wait until the ring is back.
- `tests/mk_test.py` hooks on the exact line `    renderer.render(scene, camera);`: keep other render calls off a line of their own.
- Headless: `Rig(draw=False)` draws nothing; use `draw=True` for screenshots. `rw4.py` / `rm1.py` take a JSON list of [name, stats] as argv.
- A `//` comment mid-line in an object literal swallowed the keys after it; put new keys on their own line.
- Flaky: `fu/deckstamp.py`, `fu/climb1.py`, `fu/comet3.py`, `fu/comet1.py` (Fly line), `fu/cam1.py`, `fu/v3pick1.py` (Shift+click). Don't run two browser tests at once.
