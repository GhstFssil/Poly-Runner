# Handoff
Last updated 2026-12-05 (Physics Engine phase 4c, on `next` for v216, unpublished). Overwrite each time; keep under 40 lines. Change record: HISTORY.md (don't read unless asked).

## Goal
The Physics Engine (PHYSICS.md): every movement formula in `src/physics/`, character stats as its inputs, dials to play with.

## Done (2026-12-05)
- Phase 2 (v215, published): rules in `src/physics/physics.js` unchanged; `tests/core/physics_same.py`.
- Phase 3 (on `next`): the Dial Table (`dials.js`), Physics Readout, Physics Panel; built-in `phys.*` dials, Dev Mode only.
- Phase 4a (on `next`): Velocity Parts, `VP` in physics.js: drive, gravity, pushes along her heading (sum = speed), gravity and pushes in vy (sum = vy). Books only: no rule reads them, physics_same still passes. The Physics Readout shows them. Test `tests/core/velocity_parts.py`. GLOSSARY: Velocity Parts. PHYSICS.md: its section.
- Phase 4b (on `next`): Terminal Velocity replaced Max Fall Speed (Ricky, 2026-12-05): caps gravity's part of vy (`TERM_V`, saved as `stat.fall`, so old values carry over); pushes add on top, unclamped. Built-in dial Terminal Velocity on Slopes (`phys.termSlope`, off) caps `VP.grav` on the ground, both ways. Test `tests/core/terminal_velocity.py`; dial counts 9 -> 10 in dial_table and physics_readout.
- Phase 4c (on `next`): Gravity Ramp, `stat.gramp` (%/s, 0 off): gravity x (1 + ramp x seconds pulled), air clock resets on landing, ground clock runs while the slope pulls and resets when gravity's part reaches 0 or flips. Readout shows the multiplier. Test `tests/core/gravity_ramp.py` written, NOT run (Ricky: no tests until publishing); stat dials 20 -> 21 in dial_table and physics_readout.
- Merged `main` and all five `Nightly-*` branches into `next` (no new nightly reports since).

## In progress
- v216 waits on Ricky's go-ahead to publish. Ricky (2026-12-05): no more area runs until we're ready to publish. Before publishing, run `core` (incl. the unrun `gravity_ramp.py`; 4b's run stopped after 20 of 22: velocity_parts, water_slowdown not reached) and `characters`. `core/relative_slope_check.py` failed once in that run, then passed twice (flaky; real-time `frames()`).

## Decisions
- (Ricky) Built-in constants are Dev Mode dials, session only (option a); promote ones he likes to stats later.
- (Claude) Phase 4a keeps the parts as books so movement stays exact; behaviour changes come one by one, each off by default.
- (Claude) A loss made outside the engine (friction, scrub, bumps, cfac) comes off every part in proportion; an outside gain (dash, Runner's Pose, Style Boost, wind, a set speed) is a push. Easy to change in `vpTo` / `vpY`.
- (Ricky) Max Fall Speed migrates into Terminal Velocity. (Claude) The key stays `stat.fall` (frozen), so no save migration code; the slope cap is a dial, off, so ground feel is unchanged until he turns it on.
- (Claude) `physics_same.py --record` only when a movement change is meant.

## Next steps
1. Ricky: try the Readout's parts line; publish v216 when happy; say which built-in dials become stats.
2. Ricky: try Terminal Velocity on Slopes (uphill it also limits what gravity takes, so a coast up a long hill levels off) and Gravity Ramp (Rig Editor Stats).
3. 4d fading drive (no hard top-speed cap), 4e Overspeed Drag stat (splits FRIC's second job), 4f Uphill Floor as a stat, 4g friction x cos(slope).
4. 4h wind credited as a push both ways; the surface removing what pushes into it (needs 3D parts; ties to phase 6).

## Gotchas
- One browser test at a time (about 2.3 GB each). `run_area.py all` takes about 80 min.
- `tests/swallow.py` flags comments that look like code (`a + b = c;`): word comments.
- `physLive()` settles the parts before reading (books only). Parts carry across teleports until the next speed change; tests stand her still one frame first.
- The Rig Editor's script is separate: it reads the table through `window.__physDials`.
- `ticks()` only counts while playing; swiftshader runs heavy scenes slowly.
