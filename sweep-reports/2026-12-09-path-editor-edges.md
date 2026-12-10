# Nightly 2026-12-09-path-editor-edges: Path Editor edge cases, slice 1 of 5

## Share
Slice 1: `path-editor.html` lines 1-477: the page, layout state, saving and loading in this browser, undo history, the path builder (`build`, `seg3d`, circular decks, `vcurves`, `at`, `nearest`), crag and tree patch layouts, stamp positions (`pos`, `place`, `mk`). Second pass over this slice: the first (2026-12-04) tried odd layout files through Load From Box, so tonight compared what the editor draws with what the game builds, and opened old browser saves.

## What I tried
- Editor against game, sample by sample (x, z, height, width), on eleven odd layouts: 3D segments with Length 0, negative and typed as text; flat segments of Length 0; circular decks with radius 0 and 1, slope and bank ±89, a deck right after a half loop (upside down); gradual slope changes with a blend longer than the segments and on a 0.5-long segment; widths 0.1 to 100, Step widths, a negative width; typed starts far away (X 100000) with heading 720 and bank 90; a 20000-long 360° curve; old `arc` / `straight` segments with radius 0, angle 720 and negative length. All matched (old arcs within 0.00001, from the editor's rounding of their length) except the first below.
- Opening the editor with a layout kept under the oldest browser key (`polyrunner-path-editor-v1`): the second below.
- Read the Next Patch of Trees / Crags boxes (typed values outside the boxes' ranges are kept; the layouts clamp counts and sizes, nothing turns NaN): already in BACKLOG (C261206).

## Found and fixed
- **A 3D segment of Length 0 (from a file) was drawn 200 long.** The game makes it 1 long (`sbSeg`: `max(1, len)`); the editor's `seg3d` used `len || 200`, so 0 fell back to the default and the map showed the rest of the path 190 units further on and 51 higher than where she runs. Fix: `seg3d` takes the length the game's way (`path-editor.html` ~325).
  Test: `tests/path_editor/segment_3d_length.py` (Length 0, -20 and "60": the editor's samples equal the game's; Length 0 fails on the old editor, 124 samples against 26).
- **An old browser save stopped the editor from starting.** If this browser only has a layout under the oldest key (v1, before layers and extra paths), `load()` brought it in after setting up layers and other paths, so the first draw threw ("Cannot read properties of undefined (reading 'map')"): blank layout text, nothing drawn, no stamp count. Fix: set up layers and other paths after the old save may have come in (`load()`, ~246).
  Test: `tests/path_editor/old_save.py` (opens, path and stamps there, old toxic size read, kept under today's key on the first layer, reopens identical; 6 of 7 checks fail on the old editor).

## For Ricky
Nothing new tonight.

## Setup
- The test harness hardcodes `/home/claude/poly-runner`; this clone is at `/home/user/Poly-Runner`, so I symlinked it again, and installed Python Playwright 1.63.0 to match the browser (nothing in the repo changed).
- The first fetch of `main` was refused as non-fast-forward (a stale shallow ref); fetched it again and merged it, no conflicts. All other `Nightly-*` branches merged cleanly.

## Tests
`path_editor`: 40 pass, 0 flaky, 0 failing (both new tests included). `levels --only every_way_in`: pass.
