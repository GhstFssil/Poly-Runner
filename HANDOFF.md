# Handoff

## Goal
Rig Editor point editing (Ricky 2026-11-30): six stages, full plan in BACKLOG.md (Rig Editor). Work on `next`; ask before publishing; Ricky picks the version split.

## Done
- v211 published (Path Editor 3D View, stages 1 to 3).
- Point-editing plan decided and recorded (BACKLOG.md).

## In progress
- Stage 1: ring count removed (fixed at 2), Length dots removed, Hair its own part, See-through switch per part.

## Decisions (Ricky, 2026-11-30)
- Rings per Side of the Max frozen at 2 (all three runners already use 2).
- Points keep lasting IDs and surface coordinates; corner edits apply before the welds, shown on the welded skin.
- Deleting is free for every point (no guardrails); holes fill flat.
- No automatic left/right mirroring; Ctrl+R / Ctrl+L copy; desktop Reload moves to F5.
- Hair locks are placed one by one (Add Lock); count, part and the three lengths go; old hair converted with no change in look.
- Undo and the Controls column come in stage 5.

## Next steps
- Finish stage 1, then stages 2 to 6 in order.

## Gotchas
- `tests/mk_test.py` hooks on the exact line `    renderer.render(scene, camera);`: keep other render calls off a line of their own.
- Headless: `Rig(draw=False)` draws nothing; use `draw=True` for screenshots.
- A `//` comment mid-line in an object literal swallowed the keys after it; put new keys on their own line.
- Flaky: `fu/deckstamp.py`, `fu/climb1.py`, `fu/comet3.py`, `fu/comet1.py` (Fly line), `fu/cam1.py`, `fu/v3pick1.py` (Shift+click). Don't run two browser tests at once.
