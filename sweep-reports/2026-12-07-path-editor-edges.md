# Nightly 2026-12-07-path-editor-edges: Path Editor edge cases, slice 4 of 5

## Share
Slice 4: `path-editor.html` lines 1172-1625, "events": the inspector's group and single-stamp buttons (Copy, Duplicate, Delete, Split, Reroll, Add Next Piece, Space This Group Evenly), `afterEdit` and the layout text it writes, `segEdit` and the piece list's change and click handlers (Delete Path, + Segment, + Loop, + Corkscrew, + Circular deck, up/down, flip), the Width / Time Limit / rank boxes, Preview motion, Duplicate, the tools row, Copy / Save File / Open File / Restore Backup, Load From Box, Reset, Draw (`drawFit`, `drawCommit`, `drawPatch`, `drawPath`), Stretch (`stHandles`, `stPick`, `stApply`) and the map's pointer handlers. Also read `removeAt`, `snap` and `undo`. First pass over this slice.

## What I tried
In the standalone editor (`pe_ready`), checking the message, page errors, NaN/null in the export, and undo:
- Load From Box with broken files: `null`, `[]`, `pieces` as an object, a string, empty, `[{}]`, `[null]`; `objects` as an object, `[null]`, `[{}]`, `[5]`; `extraPaths: [null]`, a path with `pieces: null`; `layers: []`, `[null]`; then a mouse move, + Segment and two undos after each.
- Deleting every segment of the main path; Delete Path on the middle of three paths with a stamp on path 3 and a ledge joined to a ledge on path 2.
- Duplicate of a strip near the end of path 1 with a second path present.
- The Width, Time Limit and rank boxes: empty, negative, 1e9, 1e400.
- Draw with Ledge, Platform, Seg Chain, Gap, Mud, Wind, Terrain Patch and Draw Path: a 1-pixel and a 4-pixel stroke, a straight line, a 60-point zigzag, a full circle, a spiral, a back-and-forth, a stroke far off the map. All fine: no errors, no piece under length 1 or with a huge length or angle.
- Stretch: a path joint and a path end dragged onto their start and behind it, a path start dragged 5000 units away; strips on the path and free, end dragged onto and behind the start, start dragged past the end. Undo after each restores the layout exactly.

## Found and fixed
- **A file that failed part way through Load From Box broke the editor.** Some broken files (`pieces` as an object, a null segment) are only found to be broken after the layout has been replaced: the editor said "That is not a path file." but kept the broken layout, so the next edit threw an error, and with `pieces` as an object the broken layout was even saved, so the editor stayed broken after a reload. Open File and Restore Backup ("…so nothing changed") had the same fault. Every refused file also left an empty undo step. Fix: when loading fails, the layout as it was comes back (the box keeps the text to fix), and the empty undo step is dropped (`$('load').onclick`). Test: `tests/path_editor/load_refused.py` (9 of 20 checks fail on the old editor, all pass now).
- **Delete Path left joined pieces with no place.** A ledge joined to a ledge on the deleted path kept pointing at a stamp that was gone (no position in the saved layout). Deleting the stamp alone frees its joined pieces where they stand; Delete Path now removes its stamps the same way (`removeAt`). Test: `tests/path_editor/path_panel.py`.
- **The Width box showed what was typed, not what was used.** Typing -5 or 1e9 set the width to 2 or 40, but the box went on showing -5 or 1e9 until something redrew the piece list. Now it shows the width taken. Test: `tests/path_editor/path_panel.py` (4 of 9 checks fail on the old editor, both fixes pass now).
- **Stretch made pieces far longer than allowed.** Dragging a path end round behind its start made a near-full circle up to 93,568 units long (the Length box allows 20,000; a typed end point that far is refused), and a free strip's end or start dragged behind the other end made one 157,662 long (the strip Length box allows 5,000). A drop exactly behind the start would have made the length astronomically large (dividing by sin π) and hung the editor laying samples. The existing guard (`|bend| > 2π`) could never trigger. Fix: Stretch refuses a move that would go past the Length box's maximum, as it already refuses one under 1 (`stApply`). Test: `tests/path_editor/stretch_limits.py` (6 of 8 checks fail on the old editor, all pass now).

## Decision made (tell me if you want it the other way)
- Delete Path frees a piece joined to one of its stamps where it stands, like deleting that stamp alone. Deleting the joined pieces along with the path would also be reasonable.

## For Ricky (in BACKLOG.md)
- A layout file with an entry in `objects` that has no type, or isn't a stamp at all (`{}`, `5`), loads with "Loaded." and saves with empty positions. Drop such entries on load? (`$('load').onclick`, path-editor.html ~1405)

## Tests
`path_editor` on the merged branch with the fixes: 35 pass, 0 flaky, 0 failing (including the three new ones). `levels --only every_way_in`: pass.

## Setup oddities
- Merged `main`, `Nightly-backlog`, `Nightly-bugs` and `Nightly-gameplay-edges` into the branch (no conflicts); `Nightly-perf` and `Nightly-tests` were already in.
- The harness still hardcodes `/home/claude/poly-runner` (already in BACKLOG.md); symlinked it again. Python Playwright installed again (`playwright==1.63.0`).
- Next three nights (slices 5, 1, 2) are all near the average share: none oversized.
