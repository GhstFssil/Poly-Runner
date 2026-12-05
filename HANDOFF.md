# Handoff
Last updated 2026-12-05 (Physics Engine phase 3, on `next` for v216, unpublished). Overwrite each time; keep under 40 lines. Change record: HISTORY.md (don't read unless asked).

## Goal
The Physics Engine (PHYSICS.md): every movement formula in `src/physics/`, character stats as its inputs, dials to play with.

## Done (2026-12-05)
- Phase 2 (v215, published): rules moved into `src/physics/physics.js` unchanged; `tests/core/physics_same.py`.
- Phase 3 (on `next`): the Dial Table, `src/physics/dials.js`. Stat dials = the 20 stats (same keys, labels, ranges, defaults); RIGCFG, the Rig Editor's `DEF` / `STAT_ROWS`, the stat cards and Movement details read it. 9 built-in dials (`phys.*`) for the physics.js constants, Dev Mode only, session only.
- Dev Mode: Physics Readout switch (under the speedometer, with the limit holding her) and the Physics Panel (title and pause Dev Mode). Tests `tests/core/dial_table.py`, `tests/ui/physics_readout.py`. physics_same still passes.
- Merged `main` and all five `Nightly-*` branches (2026-12-05) into `next`: tree trunk foot fix, respawn Seg pickup fix ship with v216 (in its CHANGELOG entry).
- GLOSSARY: Dial Table, Built-in Dial, Physics Readout, Physics Panel.

## In progress
- Nothing. v216 waits on Ricky's go-ahead to publish (merge `next` into `main`, bump the label).

## Decisions
- (Ricky) Phase 2 is a pure move; velocity as parts moves to phase 4.
- (Ricky, 2026-12-05) Built-in constants become dials changed only in Dev Mode, not saved, not per character (option a); promote ones he likes to stats later.
- (Claude) Readout data (`PHYS.fricN`, `PHYS.lim`) is written by the rules but never read by them, so movement is exact.
- (Claude) `physics_same.py --record` only when a movement change is meant.

## Next steps
1. Ricky: try the Physics Panel and Readout; say which built-in dials should become stats; publish v216 when happy.
2. Phase 4: velocity parts on the surface, Gravity Ramp + Terminal Velocity (migrate `stat.fall`), fading drive, Overspeed Drag, uphill floor as a stat, friction falloff; each off by default.
3. Maybe dials for the other constants (`BOUNCE_*`, `RP_*`, `FP_*`, `DASH_*`, `HOV_SKIM`): other areas.
4. Older: the BACKLOG entries from 2026-12-04.

## Gotchas
- One browser test at a time (about 2.3 GB each). `run_area.py all` takes about 80 min.
- The Rig Editor's script is separate from the game script: it reads the table through `window.__physDials` when it boots.
- Physics Panel buttons from the pause menu: tests click them by script (Playwright's click on `#bDev` timed out after Escape).
- `ticks()` only counts while playing; swiftshader runs heavy scenes slowly.
