## Tests added by nights
- (ui) tests/ui/camera_zoom.py, Camera Zoom: wheel notches of 10%, held to 4 to 20, saved and read back (out-of-range saved value ignored), camera distance = zoom x speed stretch, stretch at most 30% (2026-12-06-backlog)
- (ui) tests/ui/free_look.py, Free Look: Caps Lock flips it; on, the mouse turns only the camera (standing and running, flat strip); off, the camera swings back and the mouse steers her again (2026-12-06-backlog)
- (sandbox) tests/sandbox/wind_push.py, Wind: pushes her the way it blows, never past its Top Speed; nothing beside it; streaks near her, none far off; On a Cycle: resting no push and no streaks, then blows again (2026-12-06-backlog)
- (core) tests/core/repo_paths.py, Repo paths: no build or test script names a fixed home folder; a copy of the repo elsewhere runs chk.py and setup.sh from any folder (2026-12-07-backlog)
- (core) tests/core/respawn_quiet.py, Respawn quiet: no respawn message text left in the game; out of hearts and time up each put her back at the start with full hearts, no "Back to" message (2026-12-08-backlog)
- (characters) tests/characters/wall_climb.py, Wall Climb: no grab without Pyrarmor; in it W + Space grabs a wall, W climbs at 20 Zips, she pulls up onto a top she can stand on, Space jumps her off away from it, S climbs down and lets go on the ground (2026-12-08-backlog)
- (path_editor) tests/path_editor/negative_length.py, Negative length: a file's negative segment lengths load as 0.5 (other lengths, 0 included, kept), on the first and a second path (2026-12-09-backlog)
- (sandbox) tests/sandbox/tree_foot.py, Tree foot: a lake tree rebuilt while Comet skims over the lake still stands on the bed, not on the water (2026-12-09-backlog)
- (sandbox) tests/sandbox/tree_foot_memory.py, Tree foot memory: each stamped tree's foot measured once per layout, reused on later rebuilds, measured again for a new layout (2026-12-09-backlog)
- (path_editor) tests/path_editor/layer_moves.py, Layer moves: moved onto a hidden or locked layer (Layer box, Move All to Layer) stamps leave the selection; Layer-Split Overlap skips a locked layer; unknown stamp types left out on load (2026-12-09-backlog)
- (sandbox) tests/sandbox/poison_clock.py, Poison clock: a Toxic Patch takes 2 hearts in 1.5 game seconds at 50 and at 5 frames a second (game time, not the wall clock) (2026-12-10-backlog)
- (path_editor) tests/path_editor/inspector_clamp.py, Inspector clamp: typed numbers held to the box's min and max, for the next stamp (Platform Thickness 0 -> 0.5, kept when placed) and a placed Ledge (Length -50 -> 1, 1e6 -> 5000, 30 kept) (2026-12-10-backlog)
- (sandbox) tests/sandbox/lambert_warnings.py, Lambert warnings: a layout with walls, a deck, a cave, ledges, a platform, a door, a plate, a target, a goal, a sign and mobs logs no flatShading warning (2026-12-10-backlog)
- (sandbox) tests/sandbox/fstep_clock.py, Fixed-step clock: after __unhold() a second __fstep run carries the clock on, so Surface Run catches her again (2026-12-11-backlog)
- (mobs) tests/mobs/push_out.py, Push out: a mob exactly on her pushes her straight back along her heading, at three headings (2026-12-11-backlog)
- (path_editor) tests/path_editor/path_cap.py, Path cap: a typed Length, Circular Deck Radius or Loop Radius that takes a path past 100000 is held to the most that fits, on a second path too; fitting and shortening edits kept (2026-12-11-backlog)
- (sandbox) tests/sandbox/wide_wind.py, Wide wind: a 600-wide and a 40-wide wind both blow where they lie, the stronger wins where they cross, nothing past the edges; a narrow-wind lookup under 20 microseconds (2026-12-11-backlog)
- (path_editor) tests/path_editor/short_chain.py, Short chain: a joined Seg Chain shorter than its Spacing keeps one seg at its end, in the editor and the game (2026-12-11-backlog-2)
- (path_editor) tests/path_editor/split_speed.py, Split speed: Layer-Split Overlap on 8 stamps with two 5000-long strips under 2 s, same piles (2026-12-11-backlog-2)
- (rig_editor) tests/rig_editor/labels.py, Labels: Rig Editor headings, buttons, tabs and labels in Title Case (2026-12-11-backlog-2)
- (path_editor) tests/path_editor/inspector_layout.py, Inspector layout: every stamp kind, labels of one or two words, fixed slots (Shape row 6, column 1), same slot before and after placing, no overflow, typed values land (2026-12-11-backlog-2)
- (sandbox) tests/sandbox/plates_targets.py, Plates and targets: on its own layout, the plate presses, the target is solid on foot and breaks to the Barrier at speed, the linked door opens (2026-12-11-backlog-2)
- (core) tests/core/gravity_ramp_dial.py, Gravity Ramp dial: a built-in dial at 0, one value for every character, a saved stat value dropped, Reset (2026-12-11-backlog-2)
- (core) tests/core/mud_grip.py, Mud grip: Mud Grip Speed (built-in dial, 30) brakes her on the mud below it, 10 lets her grip, Uphill Floor 0 changes nothing (2026-12-11-backlog-2)
- (rig_editor) tests/rig_editor/stat_groups.py, Stat groups: the Stats tab's eight headings in order, every stat once with its name and value unchanged (2026-12-11-backlog-2)
- (mobs) tests/mobs/zero_touch.py, Zero touch: a minion at Damage 0 touching her does nothing (hearts kept, no hurt flash); at Damage 1 the same touch costs a heart with a flash (2026-12-12-run2-backlog)
- (core) tests/core/terminal_velocity.py (changed), Terminal Velocity on Slopes: a climb is never held (gravity takes more than 5), a stop starts the held amount over (2026-12-13-0345-backlog)
- (sandbox) tests/sandbox/sparse_grid.py, Sparse grid: Oceana Crags Act 1 starts in under 4.5 s (5.5 s before, 3.1 s after) and she stands on its ground (2026-12-13-0345-backlog)
- (sandbox) tests/sandbox/layout_free.py, Layout free: loading a new layout frees every geometry of Oceana Crags that nothing else in the scene uses; she stands on the new layout (2026-12-13-0345-backlog)
- (sandbox) tests/sandbox/wind_foot.py, Wind foot: a wind under a moving platform starts at the ground, on a still platform at its top (2026-12-14-0000-backlog)
- (sandbox) tests/sandbox/plate_speed.py, Plate speed: a radius-0.5 plate is pressed when one frame carries her over it; a jump from place to place presses nothing between (2026-12-14-0000-backlog)
- (core) tests/core/mud_ramp.py, Mud ramp: at 5 Zips uphill she stops, turns round and slides back down (2026-12-14-0000-backlog)
- (path_editor) tests/path_editor/stamp_layer.py, Stamp layer: a stamp or paste onto a hidden or locked layer shows and unlocks it (2026-12-14-0000-backlog)
- (core) tests/core/faceplant_ledge.py, Faceplant instead of damage: a 1.5 ledge at 70 Zips trips her up onto it (no heart, speed kept); a 3 ledge bumps (2026-12-14-1845-backlog)
- (core) tests/core/level_intro.py, Level Intro: countdown from 3, she and the clock wait, Go!, then she runs (2026-12-14-1845-backlog)
- (sandbox) tests/sandbox/object_foot.py, Object foot: a wind first felt while Comet skims over it still starts at the lake bed (2026-12-14-1845-backlog)
- (sandbox) tests/sandbox/blocked_run.py, Blocked run: held against a tunnel's end wall, her speed stays 0 (2026-12-14-1845-backlog)
- (core) tests/core/level_start_pose.py, a Runner's Pose start animation (2026-12-15 17:30)
- (path_editor) tests/path_editor/start_animation.py, the Start Animation setting (2026-12-15 17:30)
- (sandbox) tests/sandbox/glance_off.py, sliding along a ledge face at a slant (2026-12-15 17:30)
- (core) tests/core/glance_off_slide.py, Glance-off slide: held into a tall ledge at a slant for 3 s, she loses 30 Zips at most once (2026-12-16-2030-backlog)
- (rig_editor) tests/rig_editor/recolour.py, Recolour: a jumpsuit, hair or skin colour change repaints the same mesh with no rebuild and gives the colours a full rebuild would; an eye colour still rebuilds (2026-12-17-2200-backlog)
- (rig_editor) tests/rig_editor/reset_part_points.py, Reset Part points: Reset Part puts back that part's hand-moved points and leaves another part's (2026-12-17-2200-backlog)

## Time and efficiency by nights
- 2026-12-12-run2-backlog: 10 min, efficiency 82
- 2026-12-13-0345-backlog: 15 min, efficiency 80
- 2026-12-14-0000-backlog: 15 min, efficiency 78
- 2026-12-14-1845-backlog: 17 min, efficiency 80
- 2026-12-15-1730-backlog: 16 min, efficiency 82
- 2026-12-16-2030-backlog: 3 min, efficiency 85
- 2026-12-17-2200-backlog: 20 min, efficiency 85

## Time and efficiency by nights
- 2026-12-18-1112-backlog: 6 min, efficiency 85
- (core) tests/core/barrier_bounce_shake.py, Barrier bounce shake: dropping onto flat ground in the Barrier shakes the camera (2026-12-19-0048-backlog)

## Time and efficiency by nights
- 2026-12-19-0048-backlog: 8 min, efficiency 85
