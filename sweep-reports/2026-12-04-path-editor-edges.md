# Nightly 2026-12-04-path-editor-edges: Path Editor edge cases, slice 1 of 5

## Share
Slice 1: `path-editor.html` lines 1-485: the page and panels, the layout state and undo history, the path builder (`build`, `at`, `nearest`, `vcurves`, discs), crag and tree patch layouts, stamp positions (`pos`, `place`, `mk`, `base`, `shapeAt`, `caveEnd`), hit tests. First night of this sweep: the branch was made from `main`.

## What I tried
Loaded layouts through Load From Box and checked the message, page errors, NaN/null in the export, and that the export loads back identical:
an empty path; zero-length segments; negative lengths; text where numbers go; a 200000-long segment and a 3600° curve; old `straight`/`arc` segments; a circular deck with radius 0 and ±90° slope and bank; stamps far before and after the path end; a Seg Chain with length and spacing 0; crag patches with count 0 and 5000; extra paths with no segments; a chain of caves with depth 0 and ±90° angles; pieces joined to themselves and to each other in a loop.
All fine except the two below.

## Found and fixed
- **A long path broke the map.** Each path's distances count from path number × 100000, and the map's drawing worked out which path a point is on from that without the clamp `at()` uses. A path longer than 100000 units (six segments at the inspector's longest Length, 20000), or a file with negative lengths, pointed at a path that doesn't exist: every redraw threw, and Load From Box said "That is not a path file." after it had already replaced the layout. Fix: `pathLayerOf` clamps the path number like `at()` (one line, `path-editor.html` ~218).
  Test: `tests/path_editor/path_long.py` (3 of 7 checks fail on the old editor, all pass now).

## For Ricky (in BACKLOG.md)
- Paths over 100000 units: with a second path, the first path's tail shares distances with the second path, so a stamp snapped past 100000 on path 1 lands on path 2 (editor and game, `STRIDE` / `pk * 100000` in `sandbox.js`), and the "Path 1: length …" line under the pieces stops at 99996. Cap a path's length, or widen the stride?
- Negative segment lengths from a file are kept (the path runs backwards); the inspector's minimum is 0.5. Clamp them on load (`upgSeg`)?

## Setup oddities
- The test harness hardcodes `/home/claude/poly-runner`; this clone is at `/home/user/Poly-Runner`, so I symlinked it (nothing in the repo changed).
- Python Playwright wasn't installed: installed `playwright==1.63.0` to match the preinstalled browser.

## Tests
`path_editor`: 31 pass, 0 flaky, 0 failing (path_long.py included). `levels --only every_way_in`: pass.
