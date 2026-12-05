# Handoff
Last updated 2026-12-05 (Physics Engine phase 4 done, on `next` for v216, unpublished). Overwrite each time; keep under 40 lines. Change record: HISTORY.md (don't read unless asked).

## Goal
The Physics Engine (PHYSICS.md): every movement formula in `src/physics/`, character stats as its inputs, dials to play with.

## Done (2026-12-05)
- Phase 2 (v215, published); phase 3 (Dial Table, Physics Readout, Physics Panel) and 4a-4c (Velocity Parts, Terminal Velocity, Gravity Ramp) on `next`.
- 4d Fading Drive `stat.driveFade` (% of top speed, 0 off): drive x sqrt(share left) over that last share; she still reaches top. Test `core/fading_drive.py`.
- 4e Overspeed Drag `stat.overDrag` (Zips/s², -1 = her Friction): driving past top only; coasting stays Friction. Test `core/overspeed_drag.py`.
- 4f Uphill Floor is now `stat.minUp` (30 Zips); built-in dial `phys.minUp` removed (built-in dials 10 -> 9). Test `core/uphill_floor.py`.
- 4g Friction Fades on Slopes `stat.fadeFric` (off): friction x cos(slope), sliding check too; Overspeed Drag doesn't fade. Test `core/friction_fades_on_slopes.py`.
- 4h Wind's change to her speed is a push both ways (`vpPush`, one call in loop.js). Test `core/velocity_parts_wind.py`.
- Stat dials 21 -> 25, rules 9 -> 11 (Drive, Overspeed Drag); dial_table and physics_readout updated (they now use `phys.steepRelMin` as the sample built-in dial). GLOSSARY, PHYSICS.md, CHANGELOG updated.
- All defaults keep movement exact: `physics_same.py` passes. Tests run after the whole phase (Ricky): see In progress.

## In progress
- v216 waits on Ricky's go-ahead to publish. Tests run 2026-12-05 after the phase: `core` 28/28 and `characters` 10/10 pass, plus `ui/physics_readout`. `core/gravity_ramp.py` (4c) expected x2.9 after 3 s at 50%/s; corrected to x2.5 (the game was right).

## Decisions
- (Ricky) Built-in constants are Dev Mode dials, session only; promote ones he likes to stats later (Uphill Floor done in 4f).
- (Claude) New behaviour is off or equal to before by default (Overspeed Drag -1 = Friction), so nothing changes until Ricky turns it on.
- (Claude) Fading Drive uses a square-root fade so she reaches top speed in finite time (a linear fade never quite gets there).
- (Claude) The surface removing what pushes into it as 3D vectors moves to phase 6: in today's 2D model landing already clears vy and keeps ground speed.
- (Claude) Uphill Floor still sets the mud ramp's grip speed (as before); split later if Ricky wants.

## Next steps
1. Ricky: try the new stats in the Rig Editor (Fading Drive, Overspeed Drag, Friction Fades on Slopes, Uphill Floor) and the Readout; publish v216 when happy.
2. Phase 5: test track and measured curves.

## Gotchas
- One browser test at a time (about 2.3 GB each). `run_area.py all` takes about 80 min.
- Tests' `place(h=...)`: her heading snaps back to the camera's (about 0, facing -z) within a few frames; design tests around heading 0.
- Molly's shipped Friction is 2.4 Zips/s², not the 11.4 default: read `stat.fric`'s live value in tests.
- The Uphill Floor holds in physSpeed; turn scrub later in the step can take a sliver off.
- `physLive()` settles the parts before reading (books only). The Rig Editor's script reads the table through `window.__physDials`.

Phase 4 completed
