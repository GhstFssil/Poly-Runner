# Gameplay edge cases, 2026-12-13 06:45 (Nightly-gameplay-edges)

## Share
Slice 11 of set `gameplay`: src/characters/rig-editor-start.html 120-164 (joint tables, slider meta, stat groups) and src/characters/rig-editor.html 1-473 (run defaults, hair lock conversion and cleaning, settings upgrade, the stat holds, loading saved and pasted settings, part profiles and bulges, ring lists, the Points tool's point edits and added/deleted points, the drawn face, ears and nose, the hair cap and hair locks, building a part). Next three slices (12, 13, 14) are all under 1.4x the average share.

## Setup
Merged origin/main, Nightly-backlog, Nightly-bugs and Nightly-perf cleanly. Nightly-path-editor-edges and Nightly-tests were already in. No conflicts.

## What I drove (headless, Rig Editor, Apply Pasted Settings)
Pasted null, an array, a number, a string; junk hair locks (missing fields, duplicate ids, self-mirror, huge thickness); no locks; Sides per Ring 5 and 48; every Face stat 0 and every Face stat 50; every part's peak at 0 and 1; Thinnest Strip 20; Irregularity, Contour Shift and Shading Variation at 5; both bulges on every part at their extremes; every part length 0; Overall Scale 0; junk point edits and junk added/deleted points; Ringlet Turns 6, 50, 500 and 10000; Ringlet Width 10000; Lock Taper 1 with ringlets.
Everything built without broken points and with no console errors, except below. (Face stats all at 50 let the nose reach about 8 m out: within the held limits, which allow far past the sliders on purpose; not changed.)
Behaviour only: no screenshots tonight (the one fault was a rebuild time, not a look).

## Found and fixed
- **Ringlet Turns and Ringlet Width had no hold.** Every other stat is held "to the nearest value that still works" (the HOLDS comment), but `hair.ring` and `hair.ringW` fell through to +/-10000. A pasted Ringlet Turns of 10000 froze the editor for 68 s and built 1.44 million triangles with Molly's 3 locks (more locks: worse); 500 turns already took 2.8 s and 75k triangles. Ringlet Width 10000 threw strands 576 m out. Fix: holds `hair.ring` 0 to 24 (4x the slider's 6; 50 turns rebuilt in 0.6 s) and `hair.ringW` 0.05 to 20 (5x the slider's 4), src/characters/rig-editor.html HOLDS. Test: tests/rig_editor/ringlet_limits.py. Ran ringlet_limits, ringlets, pasted_settings, stat_limits: 4 pass.

## For Ricky
Nothing needs a decision. (The two limits are guardrails past the sliders, not tuning; change them freely.)

## Time and efficiency
8 min, efficiency 78. Biggest waste: my first probe emptied the hair locks before its ringlet cases, so those had to run again; and one wait loop around the test run was not needed.
Improvement proposed: a `paste()` helper on the Rig test harness (three tests and tonight's probes each write their own Apply Pasted Settings line).

Counts: built 0, added 0, asked 1, resolved 0, own 2
