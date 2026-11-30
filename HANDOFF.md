# Handoff

## Goal
v207 released (2026-11-29). Nothing in progress.

## Done (v207)
- Sunset Hill, Act 1 is official Level 3 (`OFFICIAL_L3`, `src/data/sunset-hill.json`; Level Select row + Map; Path Editor Import Sunset Hill). Test `fu/lv3.py`.
- Invulnerable (`invulnMode`) blocks all harm: mobs, falls, collisions, toxic ground, drowning. Test `fu/invuln2.py`.
- Tip Areas: Lingers For (JSON `linger`, seconds, default 6). Test `fu/tiplinger1.py`.
- Toxic Trees (`TOX_SET`, `treeTox`); no trees on or through platforms (`treeBlocked`), in `src/level1/trees.js`. Test `fu/trees2.py`.
- Path Editor strip picking (`hit`): inside the outline only. Test `fu/pehit1.py`.
- Spawners: Spawns (JSON `mob`: minion / bigminion / gazer); they no longer reuse placed mobs. Pools: 60 minions, 8 Big Minions, 8 Roost Gazers, shared with placed ones. Test `fu/spawnmob1.py`.
- Comet: Fly from a Hover jump starts at the top (`FLY_APEX` 0.5 u/s), `src/characters/comet.js`. Test `fu/flyapex1.py`.

## Decisions
- Fly: starts when her upward speed is basically 0 (Ricky).

## Next steps
- None queued. Open question: should mob damage to Molly also go in halves?

## Gotchas
- Game internals aren't globals in tests: use `__dbg()`; `__treeDbg(x, z)` also returns per-set counts (last = Toxic Trees) and positions.
- Hidden Path Editor layers still build in the game.
- Toxic Trees: the first build of an area inside a big toxic patch is ~3x slower (one-time, cached).
- `pefuzz.py` reports `errs 1`; it did before v207 too.
- Slow test frame rate (~10 fps): falls take ~8 s of wall time; rAF recorders get few frames.
