# Handoff

## Goal
v207 batch on `next`, unreleased (v206 is the current release; label still v206). Waiting on Ricky to publish.

## Done (on `next`, CHANGELOG entry v207)
- Sunset Hill, Act 1 is official Level 3 (`OFFICIAL_L3`, `src/data/sunset-hill.json`; Level Select row + Map; Path Editor Import Sunset Hill). Test `fu/lv3.py`.
- Invulnerable (`invulnMode`) also blocks fall, collision and toxic damage and drowning. Test `fu/invuln2.py`.
- Tip Areas: Lingers For (JSON `linger`, seconds, default 6, not written when 6). Test `fu/tiplinger1.py`.
- Toxic Trees (`TOX_SET`, `treeTox`) and no trees on or through platforms (`treeBlocked`, every non-door mover over its whole travel), in `src/level1/trees.js`, worked out once per tree per layout. Test `fu/trees2.py`.
- Path Editor strip picking (`hit`): inside the outline only, no round reach past the ends. Test `fu/pehit1.py`.

## Decisions
- None new.

## Next steps
- Publish v207 when Ricky says (bump the label in that push).
- Open question: should mob damage to Molly also go in halves?

## Gotchas
- Game internals aren't globals in tests: use `__dbg()`; `__treeDbg(x, z)` now also returns per-set counts (last = Toxic Trees) and tree positions.
- Hidden Path Editor layers still build in the game.
- Toxic Trees cost: the first build of an area inside a big toxic patch is ~3x slower (one-time per area, cached).
- `pefuzz.py` reports `errs 1` before and after these changes (already there).
- Slow test frame rate: falls take ~8 s of wall time; toxic drains a full 3 hearts in under 3 s.
