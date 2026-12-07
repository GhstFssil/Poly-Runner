# Physics Engine phase 6: 3D path surfaces and loops (plan)
**Done: published in v216 (2026-12-05).** Kept as a record; PHYSICS.md describes what was built.
Plan written 2026-12-05; decisions settled the same day. Built the same day on `next` (v216, unpublished): see PHYSICS.md, Surface Run and 3D segments, for what was built while phases 4 and 5 are in progress on `next`. Starts once both are done. Terms marked **(proposed)** go into GLOSSARY.md in the change that builds them. Units: TILE 2, 1 Zip = 2 u/s; GRAV 20 Zips/s^2 (40 u/s^2).

## Goal
A path segment can pitch and bank to any angle: banks past 90°, climbs past vertical, loops, corkscrews, a run along a ceiling. She runs on it with the same engine as everywhere else (drive, gravity, pushes, friction, Terminal Velocity, Gravity Ramp, Overspeed Drag), measured on the surface instead of on the height map. Layouts without 3D segments play exactly as before.

## What phase 6 needs from phases 4 and 5
- 4a to 4g: Velocity Parts, Terminal Velocity, Gravity Ramp, fading drive, Overspeed Drag, the Uphill Floor stat, friction x cos(slope). Phase 6 reuses these rules unchanged; it only changes which direction is "down the surface".
- 4h: wind as a push both ways, and the surface removing what pushes into it. If 4h's second half (3D parts) is not done by then, it becomes 6a.
- Phase 5: the test track and its measured curves. Phase 6 must leave every phase 5 curve unchanged off 3D segments, and adds its own pieces to the track (6i).

## The one new rule: Stick **(proposed)**
On any surface, the push the surface gives her = speed^2 x its curve along her path + gravity's part into the surface.
- Flat ground: no curve, all of gravity into it: she stays on.
- Inside a loop of radius R, at the top: speed^2 / R - GRAV. Under zero, she leaves the surface and falls.
- A crest (the surface curving away): GRAV x cos(slope) - speed^2 / R. Under zero, she launches. On 3D segments this replaces `LAUNCH_ANGLE` and `DROP_SLOPE`; the height map keeps them.
- Example: a 10-tile loop (R = 20 u) holds her at the top at 14.1 Zips or more; coasting in with no friction or drive she needs about 31.6 Zips at the bottom (speed^2 = 5 GRAV R).
- Friction scales with that push (push / GRAV), which is 4g's friction x cos(slope) in its general form: more friction at the bottom of a loop, less at the top.

## Sub-phases (each off by default or limited to 3D segments; `physics_same.py` and the phase 5 curves stay green after each)
- **6a 3D Velocity Parts** (if not done in 4h): drive, gravity and pushes as 3D vectors; the surface takes away the part into it. Books first (no rule reads them), as in 4a.
- **6b Path Frames (proposed)**: every path sample gets a full frame: position, along (tangent), up (the surface's normal), across. Built from each segment's Bend, Rise, Bank and the new Pitch. Test: for every shipped layout the frames give the same heights and banks as today (`core/path_frames.py`).
- **6c Surface Run (proposed)**: a movement mode in `src/physics/` that moves her by (segment, along, across) on the frames, with the engine's rules split along the surface: gravity's part along it goes to the slope rules, its part into it goes to Stick. The wall path mode (`sbWallMove`, `wallOn`) moves onto it (Decisions, 4) and the old wall code is removed.
- **6d Leaving the surface**: Stick under zero, a jump, or the segment's edge or end hands her 3D velocity to ordinary flight (as `sbWallLeave` does). Landing back on a 3D segment keeps only the part along it (the part into it is lost, as with landing now).
- **6e 3D segments in the game**: a segment set to 3D is out of the height map (like a wall path today, `wl`); built as a ribbon mesh with thickness from the frames; one-sided (she stands on the side its up points to). Handover onto and off a 3D segment where frames meet keeps her 3D velocity.
- **6f Camera and model**: her body's up follows the surface's up. Steering stays relative to her heading on the surface (as on walls now). Camera Follow dials (Decisions, 1).
- **6g Path Editor tools** (the part Ricky uses most):
  - Segment inspector: a 3D switch per segment; with it on, Start / End Pitch. Bank past ±90 (a full twist) on every segment (Decisions, 5).
  - Presets that write ready segments: **Loop (proposed)** (radius, sideways shift so the way out clears the way in, flat run in and out) and **Corkscrew (proposed)** (length, turns, radius).
  - **Stay-On readout (proposed)**: per 3D segment, the least speed at its entry that holds her through it, with the chosen character's stats; the stretch she falls from at her top speed shown red on the map and in the 3D View.
  - Map: 3D segments drawn as their footprint with a marker; the 3D View draws them as built.
- **6h Moves and stamps on 3D segments**: go through each character's moves on a 3D segment (Molly: Barrier, Dodecadash, Drift, Sidestep, Runner's Pose, Lock Heading; Comet: Hover, Fly; Brass: Wall Climb, Punch). Each either works in the surface's frame or is blocked there; list which in GLOSSARY. Stamps: Segs and Seg Chains follow 3D segments first; hearts, checkpoints, wind later. Mobs stay off 3D segments for now.
- **6i Test track and curves**: phase 5's track gets a loop, a corkscrew and a ceiling run; measured: entry speed vs where she falls off, against the Stick prediction.

## Decisions (Ricky, 2026-12-05)
1. Camera: dials, not a fixed choice. **Camera Follow (proposed)**: for each of yaw, pitch and roll, how closely the camera follows her frame (0 = stays with the world, 1 = locked to her) and what starts it following (a speed in Zips and a surface angle in degrees; under either it eases back toward the world). Built-in dials (`cam.*`) in the Dial Table and Physics Panel, Dev Mode, session only, like the other built-in dials; promote to saved settings later if wanted. Part of 6f.
2. Jumping on a 3D segment: straight out from the surface (its up).
3. Stick alone: no extra cling stat.
4. Wall paths migrate to Surface Run (6c); the old wall code goes once it matches.
5. The ±90° bank limit lifts everywhere: a bank past 80° (today's wall cut-off, `wl`) runs on Surface Run, on any path.

## Saved data
New segment keys (proposed: `p3` 3D switch, `pt0` / `pitch` Start / End Pitch) are frozen once shipped. A segment without them loads as today, so no migration. Both loaders (game and Path Editor) read them.

## Tests (named by the area rules, written with each sub-phase)
`core/path_frames.py`, `core/surface_run.py`, `core/stick.py`, `sandbox/loop.py`, `sandbox/corkscrew.py`, `sandbox/wall_path_surface_run.py`, `path_editor/loop_preset.py`, `path_editor/stay_on_readout.py`, `characters/moves_on_3d_segments.py`. Run per CLAUDE.md, at Ricky's pace (on hold until publishing, as for v216).

## Risks
- Frame jitter where Pitch changes quickly: frames blended smoothly per sample (as `smooth01` does for bank now).
- Performance: one nearest-segment search per sub-step on 3D segments, through the existing `sbNear` hash.
- Overlaps the 2D map cannot show well (a loop over its own way in): the 3D View and the map marker cover it.
- The camera on loops is the biggest feel question; 6f may take a few rounds of Ricky's play-testing.
