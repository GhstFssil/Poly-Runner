# Physics Engine phase 7: the rest onto the engine (plan)
**Done: published in v216 (2026-12-05).** Kept as a record; PHYSICS.md, Phase 7, describes what was built.
Written 2026-12-05 from `next` (phase 4c, v216 unpublished) while phases 4-6 are in progress. Phase 7 was not defined before this plan (PHYSICS.md lists 1-6); Ricky accepted this scope on 2026-12-05 and scheduled the work for 19:00 that night, to start only once phase 6 is done.

## Goal
When phase 7 is done, every movement formula is in `src/physics/`, as the project set out (Ricky, 2026-12-03). No other file sets `speed`, `heading` or `vy` directly. Every movement number is a dial. The Faceplant item in BACKLOG ("paused until this lands") can then start.

## Where things stand (2026-12-05, `next`)
- The engine has `physSlope`, `physSpeed`, `physFallLine`, `physSteer`, `physAir`, plus Velocity Parts (`VP`, `vpTo`, `vpY`). Changes made outside the engine are settled into the parts at the next step.
- About 40 direct writes to `speed` / `vy` are still outside `src/physics/`:
  - `loop.js`: Dodecadash, Runner's Pose, wind, Faceplant, jump, Style Boost ramp, bumps, wall check, launches, landing and bounce.
  - `sandbox.js`: Wall paths, platform carry, cave ceilings.
  - `brass.js`: punch lunge, Wall Climb.
  - `molly-moves.js`: dropping off ground.
- Not yet dials: `BOUNCE_KEEP`, `BOUNCE_MIN`, `RP_TIME`, `RP_SPEED` (start.html); `FP_MIN`, `FP_DECEL`, `DASH_RATE`, `DASH_MAX` (molly.js); `HOV_SKIM` (comet.js); bump rules (-30 Zips, a heart at 50 Zips); the Style Boost ramp (+20 Zips).

## Before starting (check against what 4-6 delivered)
- Read HANDOFF.md and PHYSICS.md. Drop any step below that 4h (wind as a push) or phase 6 (surfaces, the surface removing what pushes into it) already covered.
- Phase 5's test track and measured curves are the yardstick. Every 7 step must leave them, and `tests/core/physics_same.py`, unchanged unless the step is meant to change feel.
- Merge `main`, `next` and every `Nightly-*` branch first (CLAUDE.md, Shipping).

## Dials or stats (Ricky, 2026-12-05)
- A number tied to one character's move is a **stat** (`stat.*`, Rig Editor Stats tab, per character), default = today's value: Dodecadash (`DASH_RATE`, `DASH_MAX`), Runner's Pose (`RP_TIME`, `RP_SPEED`), Faceplant (`FP_MIN`, `FP_DECEL`), Barrier bounce (`BOUNCE_KEEP`, `BOUNCE_MIN`), Water Skim (`HOV_SKIM`), Star Throw charge, Brass's lunge and climb jump (already `brassC`).
- A number tied to a stamp or sandbox trait is a **built-in dial** (`phys.*`, Dev Mode, session only): bump rules, the Style Boost ramp, the mud ramp, wind, Wall paths, platform carry.
- Defaults stay as today; no plans to change them in this phase.

## Steps (one commit each, on `next`; exact moves first, behaviour changes off by default)
- **7a. One way in.** The engine gets a few calls that every outside change goes through, each crediting the right part:
  - a push along her heading or in vy (dash, launch, lunge, wind);
  - a set speed;
  - a stop;
  - a loss (bump, scrub).

  Swap the direct writes for these calls, file by file, with no change in movement. Add a check, `tests/core/physics_engine.py`, that fails if any file outside `src/physics/` and the test hooks (`__st`, `mk_test.py`) writes `speed` or `vy`. While 7b-7d are under way it fails, listing what is left, and every file's count must go down.
- **7b. Ground into the engine.** Move these out of `loop.js` into `physGround` / `physLand`, an exact move like phase 2:
  - pinning her to the ground;
  - the wall check (`climbRise`);
  - bumps;
  - launching off lips (`LAUNCH_ANGLE`);
  - losing her footing on steep ground;
  - landing (`landFall`, cfac);
  - the Barrier bounce.

  The bump rules become built-in dials; the Barrier bounce becomes stats.
- **7c. Wind, Wall paths, platforms.** Move `sbWindAt` / `sbWindDv`, wall-path enter, run and leave, and platform carry from `sandbox.js` into the engine. Their geometry lookups stay in sandbox, and the engine only reads them. Wind credits a push both ways if 4h hasn't done this. Platform carry becomes the surface's own velocity (phase 6's surfaces).
- **7d. The per-character moves:**
  - Molly: Dodecadash, Runner's Pose, Faceplant, the jump, the Style Boost ramp.
  - Brass: punch lunge, Wall Climb and its jump.
  - Comet: Hover, Fly, Water Skim.

  Each one calls the engine (7a) instead of setting speed. Their constants become stats or dials as above, so the "Not yet dials" list in PHYSICS.md is empty.
- **7e. Patches to forces (feel changes, each behind a built-in dial, off):** the mud ramp, Star Throw charge and Faceplant's slowdown, which now each patch `speed`, become forces on the parts, each behind its own switch (a stat for Star Throw and Faceplant, a built-in dial for the mud ramp), off. Off, she moves exactly as before.
- **7f. Close-out:**
  - New `stat.*` keys default to today's values, so no save migration is needed and frozen keys stay untouched.
  - Remove books-only code that no rule needs once the rules read the parts.
  - Rewrite PHYSICS.md's inventory to the final state.
  - Update GLOSSARY (Physics Engine entry, new dials), ARCHITECTURE (what moved out of loop.js and sandbox.js), BACKLOG (close the Physics Engine entry; Faceplant unpaused) and the CHANGELOG under the next version.

## Tests (Ricky, 2026-12-05)
- Every step: build, `chk.py`, `mk_test.py`, then a few quick smoke tests only: `physics_same.py`, `tests/core/physics_engine.py` (count going down; it passes after 7d), and one short test for what the step touched.
- At the end: only the new tests and short ones (phase 5's curves, `dial_table.py`, `physics_readout.py`); full area runs wait for publishing.
- New tests, one per feature, named by GLOSSARY term, for any dial added in 7b-7e (for example `core/bump.py`, `characters/dodecadash.py` if not already covered).

## Risks
- `loop.js` order matters: sub-steps, the wall check, then landing. Moves keep the call order, and `physics_same` checks it.
- `sandbox.js` is 1900 lines and the nightly sweeps touch it. Do 7c in one sitting, and merge the sweeps first.
- The Rig Editor reads dials through `window.__physDials`, so new stat dials need its `STAT_ROWS`. Dial counts in `dial_table.py` / `physics_readout.py` change with each new dial.
- Faceplant writes `fpSpeed` alongside `speed` in wind and platform carry. Untangle this in 7d, not before.

## Questions
None open (answered 2026-12-05).
