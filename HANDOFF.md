# Handoff

## Goal
Work through BACKLOG.md's Planned groups (sorted 2026-12-02). Group 1 (Path Editor tools) done on `next`, not published.

## Done (on `next`, unpublished; CHANGELOG entry under v213)
- Type sections: several stamps selected -> one inspector per kind (`renderGroup` -> `groupSection`); (mixed) where they differ; a change runs `applyOk` (split out of the inspector's change handler) on each selected stamp of that kind. `renderInsp`'s body is now `inspHTML(o, ghost)`. Every box a single stamp has (Ricky, 2026-12-02: no nudges or special cases; stacking them on one spot is his call); buttons stay out. Test `fu/pegrp1.py`.
- Drawn terrain patches: Draw + Terrain Patch -> `drawPatch` (stroke thinned, then simplified to the Draw tolerance), `shape: 'drawn'`, `points` centred in the patch's frame, rot 0, free. Width / Length stretch the outline. Game: `patchRec` gives every patch `pd` (signed distance, + inside); `level3H` and the toxic-tree check in props.js use it. Test `fu/patch2.py`.

## In progress
- Nothing.

## Decisions
- (Claude, unreviewed) A drawn patch is picked by its bounding box on the map (clicking its notch picks it). Its soft edge draws as a faint band, not dashed offset lines. Choosing Drawn never becomes the next stamp's shape.

## Next steps
- Ricky: try both tools; then group 1 of Planned (Rig Editor: leg rotation) needs his answer first.

## Gotchas
- `tests/peinsp.py` fails on some seeds before this change too: `pathdraw` as the first pick times out (no inspector), and Gap / Ledge / Platform `follow` slots differ between next and placed.
- `tests/mk_test.py` hooks on the exact line `    renderer.render(scene, camera);`: keep other render calls off a line of their own.
- Flaky: `fu/deckstamp.py`, `fu/climb1.py`, `fu/comet3.py`, `fu/comet1.py` (Fly line), `fu/cam1.py`, `fu/v3pick1.py` (Shift+click). Don't run two browser tests at once.
