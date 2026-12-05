# Nightly 2026-12-05-path-editor-edges: Path Editor edge cases, slice 2 of 5

## Share
Slice 2: `path-editor.html` lines 486-832: picking and box-select, Layer-Split Overlap (`footR`, `footIn`, `footPts`, `overlaps`, `splitOverlap`), the map drawing (`draw`, `drawStrip`, `windDraw`, `drawGhostPaths`, `drawObj`), the piece list (`segVals`, `fields`, `renderPieces`), and the start of the inspector (`renderGroup`). Also read the handlers that use them: the piece list's change/click handlers, the inspector's group handlers (~1122-1123) and the layers panel (~1677-1690).

## What I tried
In the standalone editor (`pe_ready`), through Load From Box, Ctrl+A, the group inspector and Layer-Split Overlap, checking the message, page errors, NaN/null in the export and undo:
- strip stamps (ledge, platform, gap, mud, wind) with length 0 and negative, on the path and free; a Seg Chain with length and spacing 0;
- 30 trees on the same spot; a drawn patch whose points are all the same; a tip with no size; a side-moving platform with travel and period 0; a layout with no segments;
- one of every stamp type selected together, at 1400 and 1000 px wide: no box out of its slot or overflowing sideways, in the group inspector or with every segment's fields open;
- every stamp type rotated 30° and selected on the map (screenshot): selection boxes sit on their stamps;
- Layer-Split Overlap onto locked and hidden layers; "Move All to Layer" and the single-stamp Layer box onto locked and hidden layers;
- an unknown stamp type in a file;
- Layer-Split Overlap timing with 300 trees (0.4 s), 600 trees (1.7 s), 300 ledges (6.3 s).
Not re-tried (covered by existing tests): odd values in segment fields (`fuzz.py`), up/down at the ends (`piece_order_undo.py`).

## Found and fixed
Nothing clearly broken with one obvious cause in the editor: no change to the game tonight.

## Tests
`path_editor` on the merged branch: 29 pass, 1 flaky, 1 failing (both already noted in BACKLOG.md by Claude on 2026-12-04).
- `view3d_camera_readout.py` failed on this build and on v214.1 ("it stands where it was carried": Z off by -0.9): a stale test. The check ran 3 frames after the drop, before the drop had settled. Fix: wait until the carry has ended, then 10 frames. Now passes 3 of 3 (the old one fails alone).
- `view3d_picking.py` flaky (Shift+click add / remove in the 3D View, passes on v214.1 once). One fix attempt (frames before the Shift+click) still failed 2 of 4 runs, so per CLAUDE.md I deleted it and added `No test: View 3D picking` to BACKLOG.md. It may be a real intermittent fault in Shift+click in the 3D View, not just the test: worth a look.
After: `view3d_camera_readout`, `path_long` pass; `levels --only every_way_in` pass.

## For Ricky (in BACKLOG.md)
- Moving stamps onto a locked or hidden layer (the Layer box, "Move All to Layer", or Layer-Split Overlap) leaves them selected: the Delete key then deletes stamps on a locked or hidden layer, and they can still be dragged. Hiding or locking a layer from the layers panel drops them from the selection. Should the move drop them too? (`path-editor.html` ~1123 and the single-stamp Layer box, `splitOverlap` ~518)
- Layer-Split Overlap puts stamps onto the layers below the pile, including a locked one (they become unselectable); it un-hides a hidden one but doesn't unlock or skip a locked one. Skip locked layers? (`splitOverlap`, `path-editor.html` ~526)
- A file with a stamp type the editor doesn't know keeps it (it round-trips), but selecting it with others throws an error and the inspector stays empty (`NAMES[k].toLowerCase()` in `renderGroup` ~824; also ~852 and ~938). Drop unknown types on load, or keep them and show the raw name?
- Layer-Split Overlap on 300 overlapping ledges freezes the editor for about 6 s (every pair tested point by point; strips rebuild their points each test). A job for the performance sweep, or fine as a rare action?

- View 3D picking has no test now (see Tests): Shift+click in the 3D View sometimes doesn't add or remove a stamp. A real fault, or the test's timing?

## Setup oddities
- Merged `main`, `Nightly-bugs` and `Nightly-gameplay-edges` into the branch (no conflicts); `Nightly-perf` and `Nightly-tests` were already in.
- The test harness hardcodes `/home/claude/poly-runner`; this clone is at `/home/user/Poly-Runner`, so I symlinked it again. Python Playwright installed again (`playwright==1.63.0`).
