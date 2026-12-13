# Nightly 2026-12-12 run 2: Editor edge cases & etc., slice 4 of 8 (Path Editor)

## Share
Slice 4: `path-editor.html` lines 1202-1643, "events": the inspector's button, change and text handlers (group Copy / Duplicate / Delete / Split, a stamp's Split, Reroll, Add Next Piece, Space This Group Evenly), `afterEdit` and the layout text it writes, `segEdit` and the piece list's handlers, Add Path, the Width / Time Limit / rank boxes, Preview motion, Duplicate, the tools row, Copy / Save File / Open File / Restore Backup, Load From Box, Reset, Draw, Stretch and the map's pointer handlers. Second pass (first: 2026-12-07, which tried broken files on Load From Box, Delete Path, Draw strokes and Stretch limits).

## What I looked at
Tonight's edges: the inspector's own buttons and text box (first pass didn't drive them), undo across a typed text, and odd values in a loaded file. In the standalone editor: Space This Group Evenly with a group holding a platform set not to move; tip text typed then undone, alone and with another edit before it; the Tip tool's next-stamp panel typed into while a placed tip is still selected; Load From Box with Width 500, Width "abc", a stamp's X and Rotation given as text.

## Found and fixed
- **Space This Group Evenly counted a platform that doesn't move.** A platform that was set to Move: None keeps its group number, and the button spread the phases over it too: three movers on a 6 s period got 0, 1.5, 4.5 instead of 0, 2, 4 (the game never sees the still one in the group: the layout leaves its group out). Fix: only moving platforms of the group are spaced (one condition, `data-oact=space`). Test: `tests/path_editor/group_spacing.py` (fails on the old editor, passes now).
- **Typing a tip's text made no undo step of its own.** The undo step was taken when the box lost focus, after the text was already in, so the first Undo did nothing and the second took back the text and the edit before it together. Fix: the step is taken before the first key each time the box is typed into, and the box's change adds no second one (`txUndo`, the inspector's `input` and `change` handlers).
- **Typing in the next-stamp panel's Text box rewrote the selected tip.** With a tip selected, picking the Tip tool and typing in the panel's text changed the placed tip's text (the panel's "A tip!" plus what was typed) instead of only the next tip's. Fix: in the next-stamp panel the text is set when the box changes, like every other box there (the `input` handler skips it).
- Test for both: `tests/path_editor/tip_text_undo.py` (3 of 11 checks fail on the old editor, all pass now).

## Tests
`path_editor --only tip_text_undo,group_spacing,tip_linger,next_stamp_panel` (the code changed: the inspector's text handlers and the space button), 4 pass, 0 failing; `several_stamps,type_sections` passed after the first fix (the second fix only touched the text handler those two don't drive).

## For Ricky (in BACKLOG.md)
- Load From Box (and the game) take a layout file's Width as written: 500 gives a 500-wide path, "abc" a broken one; a stamp's X typed as text in the file is saved back as null. Rec: hold Width to 2-40 on load and read a number given as text as 0, as the boxes do (55%); path-editor.html `$('load').onclick` ~1442, src/sandbox/sandbox.js ~135.

## Notes
- The type section for several tips has no Text box (its label sits outside `.fields`), so the inspector's group-text branch (`input` handler, `gs`) is never reached. Left as it is.
- Setup: merged `main`, `Nightly-backlog`, `Nightly-bugs`, `Nightly-gameplay-edges` (no conflicts); `Nightly-perf` and `Nightly-tests` were already in.
- Next three nights: slices 5, 6 (`desktop/`, `site/`), 7 (`tools/`): rows 1-5 are all near 20% of the set; none oversized.

## Time and efficiency
10 min, efficiency 72. Biggest waste: the first test run of the new tip test clicked a Text box that doesn't exist for several tips, and the test runner re-ran it twice at 30 s each; then a `pkill -f` stopped its own command.
- Improvement proposed: run a newly written test alone until it works before putting it in a `run_area.py` command (which re-runs a failure twice).
