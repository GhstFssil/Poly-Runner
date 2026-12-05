# Handoff
Last updated 2026-12-05 (Physics Engine phase 2, v215). Overwrite each time; keep under 40 lines. Change record: HISTORY.md (don't read unless asked).

## Goal
The Physics Engine (PHYSICS.md): every movement formula in `src/physics/`, character stats as its inputs, dials to play with.

## Done (2026-12-05)
- Phase 2, an exact move (v215, published): `src/physics/physics.js` (loads right after `start.html`) holds the movement constants, the stat-set variables, the slope helpers, and five rules `loop.js` calls in the old order: `physSlope`, `physSpeed`, `physFallLine`, `physSteer`, `physAir`.
- `tests/core/physics_same.py`: 16 cases (flat, coast, brake, steer, drift, past top speed, up/down/across a hill, standing on it, jump, fall, Barrier roll and slam) at exactly 1/60 s per frame, compared every 5 frames with `tests/fixtures/physics_same.json`. Test-copy hooks `__fstep(n, ms, keys)` / `__unhold()` (mk_test.py) run frames on their own clock.
- GLOSSARY: Physics Engine (no longer proposed), physics area. ARCHITECTURE, PHYSICS.md updated.

## In progress
- Nothing.

## Decisions
- (Ricky) Phase 2 is a pure move; velocity as parts (drive, gravity, pushes) moves to phase 4.
- (Claude) Constants keep their names (`MIN_UP`, `SCRUB`...) so other areas (brass.js, molly.js, molly-moves.js) are untouched; phase 3 turns them into the dial table.
- (Claude) `physics_same.py --record` rewrites the fixture: only when a movement change is meant. New behaviour in phases 3-4 is off by default, so the fixture must keep passing.

## Next steps
1. Phase 3 plan for Ricky: the dial table (key, label, unit, range, default, characters) fed by the character stats, Dev Mode readouts. Physics panel = formulas here, stats tab = inputs (Ricky, 2026-12-03).
2. Then phase 4: velocity parts on the surface, Gravity Ramp + Terminal Velocity (migrate `stat.fall`), fading drive, Overspeed Drag, uphill floor as a stat, friction falloff; each off by default.
3. Older: the BACKLOG entries from 2026-12-04 (Save to Game from Barrier mode; `stomp_and_damage_tiers` sleeps).

## Gotchas
- One browser test at a time (about 2.3 GB each). `run_area.py all` takes about 80 min.
- `physics_same.py` holds the browser's frames while it runs (`__held`); it calls `__unhold()` at the end.
- The game is one script: anything moved into `physics.js` must not be read at load time by `start.html` (nothing is now).
- `ticks()` only counts while playing; swiftshader runs heavy scenes slowly.
