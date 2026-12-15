# Gameplay edge cases, 2026-12-14 22:30 (branch Nightly-gameplay-edges)

Share: older `gameplay-edges` entries in BACKLOG.md first, then slice 13 of 15 (src/characters/rig-editor.html 1159-1722: preview tools, hair locks, mirroring, stat rows, undo, pages).
All shared branches merged without conflicts.

## Backlog entries built
- (C261209) Sky slits at cave mouths. The tunnel gives: a rock lining now runs from the ground's cut edge to the tunnel (a headwall above the roof, a ledge and face beside the walls) (src/sandbox/sandbox.js, sbCaveLining). A first try (carrying the roof out of the mouth) stuck out as an awning at 15 degrees and was replaced. Magenta-sky probe, 800x500 view from just in front: 1146-4085 pixels of sky before, 0 after at 15, 30, 45 and 60 degrees. Higher and side views: much less, not zero (small slivers on the trench floor in front of the mouth; logged). Round caves and a cave into a hill checked by eye. Tests: sandbox/cave_sky (new), cave_mouth, cave_shaft, ground_chunk, levels/every_way_in.
  Screenshots in sweep-reports/2026-12-14-2230-gameplay-edges/ (before on top, after below).
- (C261212) Physics Recorder's Export count refreshes about once a second while recording. Test: ui/recorder_count (new).
- (C261212) Escape is Back on Characters, Changelog, Dev Tools, Saves, Physics and Pick a Character; nothing while the Rig Editor is open over Dev Tools. Tests: ui/escape_back (new), ui/clear_escape.
- (C261212) Hearts wrap after four. Test: ui/heart_rows (new), up to 12 hearts at 480 px wide.
- (C261213) Rig test harness has paste(settings); ringlet_limits and pasted_settings use it (both pass).
- (C261214) tests/lib/rig_visual.py imports numpy only for the green-pixel count, so the close-ups run here (checked). Counting green pixels still needs numpy.

Left: (C261212) the SWEEPS.md testing-rule change: it rewrites SWEEPS.md, which only the backlog sweep does.

## Slice 13: found and fixed
- Esc did not stop Add Lock while an editor button had the focus (the editor stops its keys before they reach the window). The listener now runs first.
- A preview tool turned on in Molly's Barrier pose, then turned off on Comet's page, gave Comet the Barrier pose (likewise Brass with Runner's Pose or Strafe).
  Both: test rig_editor/tool_keys (new); pages, hair_locks, brass_page pass.
Also tried, no fault found: no locks at all with Draw, mirror and Points; undo and redo past both ends; every part at zero length and width with extreme taper values; page switching with mirror and undo.

## For Ricky
No new questions. No efficiency proposals (dial 0).

Time: 28 min. Efficiency 65: the biggest waste was the cave fix, five build-and-probe rounds, one of them a wrong approach.

Counts: built 6, added 1, asked 0, resolved 0, own 2
