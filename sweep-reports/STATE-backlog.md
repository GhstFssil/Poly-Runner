## Tests added by nights
- (ui) tests/ui/camera_zoom.py, Camera Zoom: wheel notches of 10%, held to 4 to 20, saved and read back (out-of-range saved value ignored), camera distance = zoom x speed stretch, stretch at most 30% (2026-12-06-backlog)
- (ui) tests/ui/free_look.py, Free Look: Caps Lock flips it; on, the mouse turns only the camera (standing and running, flat strip); off, the camera swings back and the mouse steers her again (2026-12-06-backlog)
- (sandbox) tests/sandbox/wind_push.py, Wind: pushes her the way it blows, never past its Top Speed; nothing beside it; streaks near her, none far off; On a Cycle: resting no push and no streaks, then blows again (2026-12-06-backlog)
- (core) tests/core/repo_paths.py, Repo paths: no build or test script names a fixed home folder; a copy of the repo elsewhere runs chk.py and setup.sh from any folder (2026-12-07-backlog)
- (core) tests/core/respawn_quiet.py, Respawn quiet: no respawn message text left in the game; out of hearts and time up each put her back at the start with full hearts, no "Back to" message (2026-12-08-backlog)
- (characters) tests/characters/wall_climb.py, Wall Climb: no grab without Pyrarmor; in it W + Space grabs a wall, W climbs at 20 Zips, she pulls up onto a top she can stand on, Space jumps her off away from it, S climbs down and lets go on the ground (2026-12-08-backlog)
- (path_editor) tests/path_editor/negative_length.py, Negative length: a file's negative segment lengths load as 0.5 (other lengths, 0 included, kept), on the first and a second path (2026-12-09-backlog)
- (sandbox) tests/sandbox/tree_foot.py, Tree foot: a lake tree rebuilt while Comet skims over the lake still stands on the bed, not on the water (2026-12-09-backlog)
