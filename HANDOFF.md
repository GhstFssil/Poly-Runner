# Handoff
Last updated 2026-12-05 (Physics Engine phase 6 done, on `next` for v216, unpublished). Overwrite each time; keep under 40 lines. Change record: HISTORY.md (don't read unless asked).

## Goal
The Physics Engine (PHYSICS.md): every movement formula in `src/physics/`, character stats as its inputs, dials to play with.

## Done (2026-12-05)
- Phases 2 (v215), 3, 4a-4h, 5 on `next` (see PHYSICS.md). Phase 4 completed. Phase 5 completed.
- Phase 6 (PHYSICS-PHASE6-PLAN.md; PHYSICS.md, Surface Run and 3D segments): Path Frames (`sbFrames`); 3D segments (`p3`, `pt0`, `pitch`, `sw`, `hx`; `sb3dSeg`); Surface Run in `src/physics/surface.js` replaces wall-running (`wallOn` kept as its flag); Stick; jumps straight out from the surface; the surface takes away what pushes into it on landing; 12 Camera Follow built-in dials (`cam.*`); her body takes the surface's frame; Segs on walls/3D segments float along the surface's up; Sidestep and Strafe move her across it.
- Path Editor: 3D switch, Start Pitch, Pitch, Loop Radius, Side Shift, Corkscrew Radius; banks any angle (±720); + Loop, + Corkscrew; Stay-On readout and red map stretches.
- Test Track: loop (R 40), corkscrew, ceiling run past the old end (new `track` keys).
- Phase 6 completed.

## In progress
- v216 waits on Ricky's go-ahead to publish. Tests run after phase 6 (Ricky: new and short only), ALL PASS: core/path_frames, core/stick, sandbox/wall_path_surface_run, ui/camera_follow, path_editor/loop_preset (all new), core/physics_same, core/dial_table, ui/physics_readout (built-in dial count 9 -> 21, rules 11 -> 12), core/dash_line_uneven.
- Not run since phases 5-6: the rest of `core`, `ui`, `sandbox`, `characters`, `path_editor`, `levels`. Oceana Crags has 4 wall segments (now on Surface Run): play it or run `levels` before publishing.

## Decisions
- (Ricky) Camera Follow as dials per yaw/pitch/roll; jump straight out from the surface; Stick alone; wall paths migrate to Surface Run (close-enough feel); bank limit lifted everywhere.
- (Claude) Defaults keep walls' camera as before: yaw 100%; pitch 100% from 60°; roll 100% from 100°. Ease 3-4/s, so on a loop the camera trails her a little.
- (Claude) Stick leaves under -0.02 of gravity. A wall exactly vertical holds (Stick 0); an overhang on a straight path does not.

## Next steps
1. Ricky: try the Test Track's loop, corkscrew and ceiling run; tune Camera Follow in the Physics Panel; say which dials become saved settings.
2. Ricky, wall feel changes (no change made): she now slides down a wall's face under full gravity across it (as before) but grip on a wall follows Stick; the old 0.7 jump-off kick is now a full jump out along the face; a much steeper face she runs into is only a hit when she runs into it or crosses it (running along beside it is not).
3. BACKLOG: half-buried walls can catch her and eat her speed; mobs, hearts, checkpoints and wind not on 3D segments yet.

## Gotchas
- One browser test at a time (about 2.3 GB each). `run_area.py all` takes about 80 min.
- Tests that place her more than once on loops: restart the layout each run (`__unhold()`, `__sbStart`), since a fall can leave her face down. `__put` now also clears Surface Run.
- Sample field `tx` is the texture; the frame's along is `tX` (capital). `pv` is the overpass flag; pitch is `pch`.
- The Path Editor's `seg3d` and the game's `sb3dSeg` must stay alike (`path_editor/loop_preset.py` compares them).
- `physLive()` settles the parts before reading. The Rig Editor's script reads the table through `window.__physDials`.
