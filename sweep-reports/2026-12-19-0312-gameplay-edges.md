# Gameplay edge cases, 2026-12-19 03:12 (Nightly-gameplay-edges)

Share: slice 2 of 15 (src/level1/level1.js, trees.js, props.js: the first valley's ground, walls, mounds, second valley, cave and doorway maths; stamped and Sunset Hill trees; signs, toxic bubbles, Segs).
Setup: main, Nightly-backlog, Nightly-bugs and Nightly-perf merged cleanly.

What I did: read the whole slice. This sweep runs no tests or browser (SWEEPS.md, Testing rules), so I could not drive it headless or take screenshots; this was a read-only check of edges (empty or capped lists, reset on layout change, NaN and zero-length cases, Seg pickup on a long time step).
Found: nothing clearly broken. Seg pickup is checked along her path, so a dropped frame cannot skip one. Trees and Segs rebuild on layout change (spawn.js, path-editor-host.js). Tree colliders handle a centred hit (d near 0). Capped tree and bubble counts stop cleanly.
Fixed: nothing. Questions: none new. One own entry (the cave-mouth sky slit, wall question) stays open and awaits Ricky's answer.
Limits: no visual checks possible tonight.
Time and efficiency: 6 min, efficiency 80 (biggest waste: the sweep cannot run the game, so little of the reading could be confirmed).
Efficiency proposals: none worth making.
Next three nights: slice 3 is 75 KB (8.9%), under 1.4 times the average.
Usage: weekly +0%, five-hour +2% (/12 = 0.2% of the week)
Counts: built 0, added 0, asked 0, resolved 0, own 0
