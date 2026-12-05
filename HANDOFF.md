# Handoff
Last updated 2026-12-05 (Physics Engine phase 7 done, on `next` for v216, unpublished). Overwrite each time; keep under 40 lines. Change record: HISTORY.md (don't read unless asked).

## Goal
The Physics Engine (PHYSICS.md): every movement formula in `src/physics/`, character stats as its inputs, dials to play with. With phase 7 this is done.

## Done (2026-12-05)
- Phases 2 (v215), 3, 4a-4h, 5, 6 on `next` (see PHYSICS.md). Phase 4 completed. Phase 5 completed. Phase 6 completed.
- Phase 7 (PHYSICS-PHASE7-PLAN.md; PHYSICS.md, Phase 7). Phase 7 completed.
  - 7a Engine Calls (`physSpeedTo`, `physVyTo`, `physHeadingTo`): nothing outside `src/physics/` writes speed, vy or heading; `tests/core/physics_engine.py` (a source scan, seconds).
  - 7b `src/physics/ground.js` (`physMove`): the sub-step move from `loop.js`, unchanged. Bump Dials; Barrier Bounce stat.
  - 7c Wind and platform momentum into physics.js (`physWind`, `physCarry`, `physAddVel`).
  - 7d Move Stats (11 `stat.*`: Dodecadash, Runner's Pose, Faceplant, Hover Faceplant, Water Skim, Lock Heading) and built-in dials (Style Boost speed and lift, Mob Bump). Defaults unchanged.
  - 7e Patches as Forces, all off: `stat.fpForce`, `stat.starForce`, `phys.mudForce` (`physFaceplant`, `physMudTurn`).
  - Dial counts now: 28 built-in, 39 stat dials (dial_table, physics_readout updated). CHANGELOG v216: an "Under the hood" group. BACKLOG: Physics Engine entry closed, so the Faceplant item is no longer paused.

## In progress
- v216 waits on Ricky's go-ahead to publish.
- Tests run after phase 7 (Ricky: smoke per step, new and short at the end), ALL PASS: core/physics_engine, physics_same, patches_as_forces (new), dial_table, velocity_parts, velocity_parts_wind, platform_momentum, terminal_velocity, stats_in_zips, reset_stats, relative_slope_check, lock_heading; ui/physics_readout; characters/water_skim, shipped_defaults; rig_editor/stat_limits.
- Not run since phases 5-7: the rest of `core`, `ui`, `sandbox`, `characters`, `mobs`, `path_editor`, `levels`. Run them before publishing (about 80 min for all).

## Decisions
- (Ricky) A character's move number is a stat; a stamp or sandbox trait is a built-in dial. Defaults stay as they are; no default changes planned in phase 7.
- (Claude) Engine Calls only assign; the Velocity Parts still settle lazily at the next step, so movement stays exact (settling at once would change Gravity Ramp timing).
- (Claude) Lock Heading's numbers count as a character move (stats, Molly and Comet); the bump numbers and Mob Bump as world traits (dials).
- (Claude) With Faceplant Skid as a Force on, the skid adds to her own ground friction (on flat ground she stops a little sooner than with it off).
- (Claude) Left as code: the jump's shape (short hop 0.35, Barrier 0.7071), the 40-unit cap on a lip launch, `brass.*` / `comet.*` move settings (already per character). `BOUNCE_MIN` (start.html) was never used.

## Next steps
1. Ricky: run or play the untested areas, then publish v216 when happy.
2. Ricky: try the new Stats-tab numbers and the three force switches; say which built-in dials should become saved settings.
3. BACKLOG: half-buried walls can catch her and eat her speed; mobs, hearts, checkpoints and wind not on 3D segments yet; Faceplant on lower-body hits (now unblocked).

## Gotchas
- One browser test at a time (about 2.3 GB each). `run_area.py all` takes about 80 min.
- Move stats in molly.js, comet.js and lock-heading.js are declared without values: `rigRead()` in molly.js runs `applyStats` before those parts load, and an initializer there would reset them.
- `physics_same.py --record` only when a movement change is meant. `physLive()` settles the parts before reading.
- The Path Editor's `seg3d` and the game's `sb3dSeg` must stay alike (`path_editor/loop_preset.py`).
