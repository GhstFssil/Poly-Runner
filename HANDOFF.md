# Handoff
Last updated 2026-12-05 (Physics Engine phase 4a, on `next` for v216, unpublished). Overwrite each time; keep under 40 lines. Change record: HISTORY.md (don't read unless asked).

## Goal
The Physics Engine (PHYSICS.md): every movement formula in `src/physics/`, character stats as its inputs, dials to play with.

## Done (2026-12-05)
- Phase 2 (v215, published): rules in `src/physics/physics.js` unchanged; `tests/core/physics_same.py`.
- Phase 3 (on `next`): the Dial Table (`dials.js`), Physics Readout, Physics Panel; built-in `phys.*` dials, Dev Mode only.
- Phase 4a (on `next`): Velocity Parts, `VP` in physics.js: drive, gravity, pushes along her heading (sum = speed), gravity and pushes in vy (sum = vy). Books only: no rule reads them, physics_same still passes. The Physics Readout shows them. Test `tests/core/velocity_parts.py`. GLOSSARY: Velocity Parts. PHYSICS.md: its section.
- Merged `main` and all five `Nightly-*` branches into `next` (no new nightly reports since).

## In progress
- Nothing. v216 waits on Ricky's go-ahead to publish (merge `next` into `main`, bump the label).

## Decisions
- (Ricky) Built-in constants are Dev Mode dials, session only (option a); promote ones he likes to stats later.
- (Claude) Phase 4a keeps the parts as books so movement stays exact; behaviour changes come one by one, each off by default.
- (Claude) A loss made outside the engine (friction, scrub, bumps, cfac) comes off every part in proportion; an outside gain (dash, Runner's Pose, Style Boost, wind, a set speed) is a push. Easy to change in `vpTo` / `vpY`.
- (Claude) `physics_same.py --record` only when a movement change is meant.

## Next steps
1. Ricky: try the Readout's parts line; publish v216 when happy; say which built-in dials become stats.
2. 4b Terminal Velocity: a stat capping gravity's part (gy, and grav on slopes); `stat.fall` stays until Ricky picks the migration (see the report's question).
3. 4c Gravity Ramp: gravity's acceleration grows while it pulls, uncapped, resets when gravity's part reaches 0.
4. 4d fading drive (no hard top-speed cap), 4e Overspeed Drag stat (splits FRIC's second job), 4f Uphill Floor as a stat, 4g friction x cos(slope).
5. 4h wind credited as a push both ways; the surface removing what pushes into it (needs 3D parts; ties to phase 6).

## Gotchas
- One browser test at a time (about 2.3 GB each). `run_area.py all` takes about 80 min.
- `tests/swallow.py` flags comments that look like code (`a + b = c;`): word comments.
- `physLive()` settles the parts before reading (books only). Parts carry across teleports until the next speed change; tests stand her still one frame first.
- The Rig Editor's script is separate: it reads the table through `window.__physDials`.
- `ticks()` only counts while playing; swiftshader runs heavy scenes slowly.
