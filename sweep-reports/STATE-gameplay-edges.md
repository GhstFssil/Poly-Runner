Next slice: 3

## Tests added by nights
- (core) tests/core/seg_respawn.py, a respawn after losing all hearts picks up no Segs on the line back to the spawn (2026-12-05-gameplay-edges)
- (sandbox) tests/sandbox/ground_chunk.py, loading a layout again and again frees the old Ground Chunks' geometry (2026-12-06-gameplay-edges)
- (sandbox) tests/sandbox/target_halves.py, a target broken just before the layout is loaded again leaves no halves behind in the scene (2026-12-08-gameplay-edges)
- (characters) tests/characters/barrier_width.py, Molly's collision width is 1.6 in the Barrier (even after a stat change there) and her stats' width again once it ends (2026-12-11-gameplay-edges)
- (ui) tests/ui/clear_escape.py, Escape during a second Level Cleared headline in one session keeps the clear screen up and the count running, no pause menu (2026-12-12-run2-gameplay-edges)
- (rig_editor) tests/rig_editor/ringlet_limits.py, a pasted Ringlet Turns or Ringlet Width far past its slider is held (24 / 20x, least 0 / 0.05) and the model rebuilds in seconds, sound (2026-12-13-0645-gameplay-edges)
- (sandbox) tests/sandbox/cave_sky.py, no sky shows through a cave's mouth (2026-12-14-2230-gameplay-edges)
- (ui) tests/ui/escape_back.py, Escape acts as Back on the menu screens (2026-12-14-2230-gameplay-edges)
- (ui) tests/ui/heart_rows.py, hearts wrap after four (2026-12-14-2230-gameplay-edges)
- (ui) tests/ui/recorder_count.py, the Physics Recorder's Export count keeps up (2026-12-14-2230-gameplay-edges)
- (rig_editor) tests/rig_editor/tool_keys.py, Esc stops Add Lock; a preview tool never restores a pose the page lacks (2026-12-14-2230-gameplay-edges)
- (rig_editor) tests/rig_editor/copy_all.py, copying and applying all four pages keeps point edits and hair locks (2026-12-16-0230-gameplay-edges)
- (rig_editor) tests/rig_editor/comet_reset.py, Reset Comet's moves puts the open move's sliders back (2026-12-16-0230-gameplay-edges)
- (rig_editor) tests/rig_editor/reset_all_mobs.py, Reset All on Molly's page keeps the mobs' stats (2026-12-17-2245-gameplay-edges)
- (lib) tests/lib/sky_holes.py, the shared sky-hole probe (2026-12-17-2245-gameplay-edges)

- (core) tests/core/intro_breath.py, the breath waits through the Level Intro (2026-12-18-1512-gameplay-edges)

## Time and efficiency by nights
- 2026-12-12-gameplay-edges: 13 min, efficiency 70
- 2026-12-12-run2-gameplay-edges: 14 min, efficiency 72
- 2026-12-13-0645-gameplay-edges: 8 min, efficiency 78
- 2026-12-14-0345-gameplay-edges: 34 min, efficiency 62
- 2026-12-14-2230-gameplay-edges: 28 min, efficiency 65
- 2026-12-16-0230-gameplay-edges: 15 min, efficiency 70
- 2026-12-17-2245-gameplay-edges: 8 min, efficiency 60
- 2026-12-18-1512-gameplay-edges: 12 min, efficiency 75
- 2026-12-19-0312-gameplay-edges: 6 min, efficiency 80
