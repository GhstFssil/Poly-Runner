Next part: core 1/3

## Tests added by nights
- (characters) tests/characters/strafe_streaks.py, a Q/E sidestep shows 9 Strafe streaks that are gone 0.6 s later, none before (2026-12-15-0115-tests; hook __streaks in tests/mk_test.py)
- (core) tests/core/sidestep.py, left / right button walks her sideways at the Sidestep speed, Step clips show, the run wins over them; now waits for her heading to settle after the spawn (2026-12-06-tests)
- (path_editor) tests/path_editor/presets.py, Save Selection, Stamp lays a linked copy where clicked, one undo, kept after a reload, ✕ deletes (2026-12-09-tests)
- (path_editor) tests/path_editor/duplicate.py, Duplicate one stamp 12 over, a selection 20 over with links joined to the copies, one undo each (2026-12-09-tests)
- (rig_editor) tests/rig_editor/see_through.py, See-through draws the Hair faint (its own material group, dashed chip), a click on it reaches the Head under it, remembered after a reload (rigSee), never a stat, off again (2026-12-10-tests)
- (rig_editor) tests/rig_editor/comet_upgrade.py, Comet settings saved before v208 open as three Hover speeds (pose + 0, half, all of the old lean) and per-animation star turn speeds (2026-12-10-tests)
- (core) tests/core/dodecadash.py, in the Barrier S held then let go launches her at 20 Zips per second held, held to 120, under 0.25 s nothing (2026-12-12-tests)
- (core) tests/core/jump_buffer.py, Space pressed 0.1 s before landing jumps on landing, 0.4 s before is forgotten (2026-12-12-tests)
- (core) tests/core/spawn_effect.py, a respawn starts the spawn effect, red for Molly, blue for Comet, over by 1.2 s (2026-12-12-tests)
- (sandbox) tests/sandbox/height_modes.py, an Additive hill stacks on the hill it crosses (heights add), an Independent one shows the taller of the two; Additive Crags stand on a hill, Independent ones lower than it leave it unchanged (2026-12-12-run2-tests)
- (sandbox) tests/sandbox/cave_mouth.py, where a cave goes into a hill no Ground Chunk triangles are left across its opening (28 without the cave), and she runs 30 into the tunnel under its roof (2026-12-12-run2-tests)
- (sandbox) tests/sandbox/chunk_streaming.py, moved far off, Ground Chunks build one a frame, hers first then nearest first; those round the start drop out; two chunks across a hill share their edge heights (2026-12-12-run2-tests)
- (sandbox) tests/levels/grass_canyon_act1.py, Grass Canyon Act 1 starts from Levels as the official layout, she runs, its Map draws (2026-12-14-0615-tests)
- (sandbox) tests/sandbox/sink_poison.py, in the Sink she loses a heart a second and is sent back; the rock outside does not hurt (2026-12-14-0615-tests)
- (sandbox) tests/sandbox/crag_spikes.py, Oceana Crags' level2 ground is the shelf plus tall spikes (2026-12-14-0615-tests)
- (core) tests/core/fall_line.py, the fall line turns her heading downhill across a slope (grip turned down), not on flat ground or with S held (2026-12-16-0500-tests)
- (core) tests/core/pitch.py, her frame noses up uphill, down downhill, level on flat ground and in the air; hook __bodyFwd in tests/mk_test.py (2026-12-16-0500-tests)
- (core) tests/core/drift_crouch.py, A / D at 30 Zips or more shows the Drift crouch clip on that side, not slower, gone when let go (2026-12-16-0500-tests)
- (mobs) tests/mobs/power_refill.py, beating a minion adds 5 to the Power Line, a Big Minion 20 (2026-12-17-2315-tests)
- (mobs) tests/mobs/minion_chase.py, within 100 units a minion runs at her and tops out at its top speed, an idle one and one beyond 100 stay put (2026-12-17-2315-tests)
- (mobs) tests/mobs/big_rest.py, for 1.5 s after it is damaged a Big Minion's touch does not hurt her, after that it does (2026-12-17-2315-tests)
- (ui) tests/ui/changes_screen.py, the Changes button opens the version list (newest open), Back closes it (2026-12-18-1648-tests)
- (ui) tests/ui/scoring.py, the Level Cleared score is a whole number of tenths x 100 x 2^hearts + Segs, at 3 and 1 hearts (2026-12-18-1648-tests)

## Time and efficiency by nights
- 2026-12-12-tests: 32 min, efficiency 80
- 2026-12-12-run2-tests: 15 min, efficiency 74
- 2026-12-13-1115-tests: 20 min, efficiency 78
- 2026-12-14-0615-tests: 10 min, efficiency 75
- 2026-12-15-0115-tests: 9 min, efficiency 85
- 2026-12-16-0500-tests: 10 min, efficiency 78
- 2026-12-17-2315-tests: 9 min, efficiency 88
- 2026-12-18-1648-tests: 12 min, efficiency 78
- 2026-12-19-0448-tests: 3 min, efficiency 92
