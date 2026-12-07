# Nightly gameplay edge cases, 2026-12-07

Branch `Nightly-gameplay-edges`. Slice 4 of set `gameplay`: `src/sandbox/sandbox.js` 363-893 (Caves: tunnels, shafts, joined tunnels, the carved mouth, cave meshes; the Sandbox ground function `level3H`, ledges, doors, movers, Oceana decks and slabs; Walls and 3D segments: `sbWallMeshes`).

## Setup
- Merged `origin/main`, `Nightly-backlog`, `Nightly-bugs`, `Nightly-perf` into the branch (path-editor-edges and tests already in). No conflicts.
- Python Playwright was missing again in the cloud container; installed `playwright==1.63.0` with pip for the session (no repo change).

## What I drove (headless)
- **35 odd caves, built and checked:** every shape (rect, tri, hex, oct, circle), roll 90 and 45, angle 0 / 79.99 / 80 / 1000 / -85 / -200, depth -5, 0.1 and 10,000 (6,668 samples), curvature 720, slope +-200, carve -50 / 100 / 500, width negative, 0.01 x 0.01 and 500 x 300, a 20 x 0.05 slit, `after` a missing id, `after` itself, two caves after each other (a cycle), shaft after shaft, shaft to tunnel (turn 180, a tri shaft, a tiny shaft into a big tunnel), a chain of five, caves at and past the path's end, two overlapping. Every sample, shaft wall, cave mesh vertex and the ground on a 4-unit grid around them stays finite; no page errors.
- **Running through tunnels** at 0, 40 and 120 Zips (rect 20 and 45 degrees, tri, circle rolled 45, curvature 720, slope +200 and -60, 3 x 3, 12 x 1.5, 60 x 40, a climb chain, a five-piece zigzag chain): she never falls through a floor, never goes NaN, stops at the end wall.
- **Walls and 3D segments** (fresh browser per run, 30 Zips holding W and 80 Zips coasting): a wall as the first and last piece, bank 80 / 80.01 / 180 / -120, a wall 1 long, a 3D segment alone, of length 0, a small loop, a corkscrew, pitch 90 and -90, curvature 720, 80 wide and 0.1 wide, two 3D segments in a row. No NaN, no page errors, Surface Run catches her where it should.
- **Close-ups:** `sweep-reports/2026-12-07-gameplay-edges/cave_sheet.jpg` (a 20-degree tunnel: mouth, inside, looking back, from the side; a carved octagonal shaft from above and inside, and its joined tunnel; a rolled circle tunnel's mouth and its joint to a triangle tunnel). No gaps, holes, floating or sunk pieces seen.

## Found and fixed
Nothing clearly broken.

## Checked and explained (not bugs)
- Running down a 45-degree tunnel costs a heart at the bottom: she leaves the floor at the mouth and falls; the same happens on an open 45-degree path (it costs a heart there too). Physics as designed.
- In my first wall runs she went straight through loops and walls. Cause: the test clock. `__fstep` restarts its clock at 1e6 after `__unhold()`, but Surface Run's catch pause (`wallCool`, set to the clock + 250 ms when she leaves a wall) keeps the old clock's value, so in the next run on the same page Surface Run cannot catch her. Not a game fault (the real clock never goes back); a trap for tests (see For Ricky).

## Tests
No game change, no new test. Sanity run on the merged build: `sandbox` cave_shaft, ground_chunk, joined_tunnels, sloped_tunnel_floor, wall_path_surface_run: 5 pass.

## For Ricky (also in BACKLOG)
- **Speed builds while she is blocked:** pressed against a tunnel's end wall after landing there, she does not move but her speed (and the Speedometer) climbs to about 65 Zips over 4 s of holding W. Elsewhere she bounces off the end wall and walks back out. Intended? Steps: a cave at 45 degrees, depth 60; run in from 0 Zips holding W.
- **Test trap:** `__fstep` restarts its clock after `__unhold()`; timers stored on the old clock (`wallCool`) then block Surface Run in the next run on the same page. Carry the clock on, or reset such timers in `__unhold`? (tests/mk_test.py)
- **Console noise:** every cave, wall and many stamp meshes print "MeshLambertMaterial: 'flatShading' is not a property of this material" (three.js r128 Lambert has no flat shading; these meshes are flat anyway, each triangle has its own vertices). Drop the option? (src/sandbox/sandbox.js 500, 877, 913, 971, 1219 and others)

## Limits
None hit. Next three nights (slices 5, 6, 7: 7.9%, 6.4%, 6.5%): none over 1.4 times the average (6.7%).
