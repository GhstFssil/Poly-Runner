# Nightly 2026-12-10-path-editor-edges: Path Editor edge cases, slice 2 of 5

## Share
Slice 2: `path-editor.html` lines 479-842: where strips start and run (`place2`, `base`, `shapeAt`, `stripPts`, `chainPts`), stamp shapes and picking (`halves`, `hit`, `pickAll`, box-select), Layer-Split Overlap, the map drawing (`draw`, `drawStrip`, `windDraw`, `drawGhostPaths`, `drawObj`) and the piece list (`segVals`, `fields`). Also read the load code that feeds them (`path-editor.html` ~1413-1452) and the game's copy of `base` / `shapeAt` (`src/sandbox/sandbox.js` ~200-225).

The last pass over this slice (2026-12-05) tried zero and negative lengths, piles of stamps, every type selected together, rotated selections, locked/hidden layers and Layer-Split timing on many stamps. Tonight tried different edges:
- a joined chain of 76 ledges built with "Add Next Piece (joined)": export, reload, map at every zoom;
- strips at the limits of Bend (±720) with Length 1 and 5000, a Seg Chain 5000 long at spacing 1 (5001 segs), on a layout with no path and with one;
- every stamp tool used on a layout with no path, then Ctrl+A, export and reload;
- layout files whose stamps leave out their position (no Across on the path; no X and/or Z when free), for 13 stamp types.

## Found and fixed
- **A stamp in a layout file with no Across (on the path) or no X / Z (free) opened at NaN**: invisible and unclickable on the map, empty boxes in the inspector, and saved with `null` in its position; reopening that save put it at 0, so a save and reload did not come back identical. One cause: Load From Box copied the missing number as "nothing" (`path-editor.html` ~1413). Fix: a missing Across, X or Z is read as 0, which is what a reopened save already did. Test: `tests/path_editor/missing_position.py` (fails 8 of 11 checks on the old build, passes on the new). This also gives the entries in the BACKLOG item "(C261207) objects with no type ... save with x and z null" a position of 0 instead of null; whether to drop them is still Ricky's question.

## Tests
`path_editor` on the merged branch with the fix: 45 pass (the new `missing_position` included), 0 flaky, 0 failing; `levels --only every_way_in` passes. Every test in the state file is in the `path_editor` area and ran with it.

## For Ricky (in BACKLOG.md)
- A chain of more than 60 joined pieces ("Add Next Piece (joined)") goes wrong past 61 pieces: piece 62 onward are laid out from the 60th piece back's own spot instead of the chain, so the tail lands about 200 units out of place, stacked on itself (both the editor and the game stop looking back after 60 joints, a guard against loops). Raise the limit, or warn when a chain passes 60? (`base` in `path-editor.html` ~484, and `src/sandbox/sandbox.js` ~201)
- A joined Seg Chain whose Chain Length is shorter than its Spacing has no segs at all (the first one is skipped because the joint already sits there): it is invisible on the map, can't be clicked or box-selected, and the game builds nothing; only Ctrl+A finds it. Keep at least one seg, or draw an empty chain as an outline? (`chainPts`, `path-editor.html` ~499; the game ~276)
- Layer-Split Overlap froze the editor for about 14 s on only 8 selected stamps, because two of them were 5000-long strips (each strip's outline is rebuilt for every point tested). Worth speeding up, or fine as a rare action? (`footIn` / `footPts` / `overlaps`, `path-editor.html` ~544-557)

## Setup oddities
- Merged `main`, `Nightly-backlog`, `Nightly-bugs` and `Nightly-gameplay-edges` into the branch (no conflicts); `Nightly-perf` and `Nightly-tests` were already in.
- Python Playwright was missing; installed `playwright==1.63.0`.
