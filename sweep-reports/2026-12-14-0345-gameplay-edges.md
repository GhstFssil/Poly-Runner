# Gameplay edge cases sweep, 2026-12-14 03:45 (Nightly-gameplay-edges)

## Share
Slice 12 of set `gameplay`: `src/characters/rig-editor.html` 475-1119 (the knee pad and part builder's end, the skeleton, side-joint blends and weights, the welded hips and shoulders, `rebuild`, the face sheet, picking, the pose and animation functions). None of slices 13-15 is oversized.
Setup: merged origin/main, Nightly-backlog, Nightly-bugs and Nightly-perf cleanly; the others were already in. The sweep lock was held and the newest log was this run's own.

## Result
Nothing broken found. No code changed, so no tests were added or run as checks.

## Tried (headless Rig Editor, default Molly)
- Every part's sliders at both ends, one at a time, then all of a part's together: the model always rebuilt, no broken points, weights add to 1, the face stayed, no errors.
- Every animation's sliders at least, most and mixed, at seven points of the cycle: no bone went non-finite or flew off.
- All points (and every other point) of each part deleted: the model still built.
- Every part see-through then a click; Ponytail off with a ponytail part or the Hair selected, then clicks and the Points tool; Scale 0.05: no errors.
- Rebuilds, page switches and reopening the editor: geometry, texture and program counts stayed level (4 / 2 / 4).
- Close-ups of hip and shoulder in Jump, Slide, Faceplant, Runner's Pose and Mid Run, and `tests/tools/joint_see_inside.py`: a few see-inside pixels at joints in some poses (under 200 in the worst view, at a close zoom). Faceplant, Runner's Pose and Slide counts are identical on v218.5, so nothing new; left alone.

## Setup oddity
`tests/lib/rig_visual.py` imports numpy at the top and numpy is not installed here, so the nine Rig Editor close-up tools in `tests/tools/` cannot start. I ran them with an empty stand-in module in /tmp (only `greens()` uses numpy). No test file imports it.

## For Ricky
- Efficiency: `tests/lib/rig_visual.py` imports numpy only inside `greens()`, so the Rig Editor close-up tools start on this server; Rec: yes (85%).

## Time and efficiency
34 min, efficiency 62. Biggest waste: probe and see-inside runs cut off by the 240 s limit and started again in pieces.

Counts: built 0, added 0, asked 1, resolved 0, own 0
