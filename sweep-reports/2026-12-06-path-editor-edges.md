# Nightly 2026-12-06-path-editor-edges: Path Editor edge cases, slice 3 of 5

## Share
Slice 3: `path-editor.html` lines 839-1171: the piece list's open/shut handlers, the inspector (`numB`, `num`, `layerSelect`, `renderGroup`), type sections (`groupSection`, `groupChange`, `ctlVals`), the true Y field (`yRow`, `yRefresh`), the inspector's look (`SLOT`, `SHORTL`, `tidyInsp`), `renderInsp`, `inspHTML` for every stamp type, `applyOk` and the inspector's change handlers. First pass over this slice.

## What I tried
In the standalone editor (`pe_ready`):
- Type sections with ledges of three kinds selected together (on the path, free, joined to another), in both orders, setting Start, Across, Rotation and Height.
- The next-stamp panel for every stamp tool: X, Z, Heading and Y typed as text, empty, 1e9, -1e9, 1e308, 1e400, NaN, ±99999, then Place at X, Z (51 stamps): no NaN, null or Infinity in the export, no page errors.
Not re-tried (covered by existing tests): odd values in every single-stamp inspector box (`inspector_fuzz.py`), the Y field (`y_field.py`), mixed values across types (`several_stamps.py`).

## Found and fixed
- **Type sections set a box on stamps that don't have it.** With a ledge on the path and a free ledge selected together, the ledge section shows the first one's boxes; typing a Start wrote it onto the free ledge too, which dropped its X and Z, jumped onto the path and was saved with `u: null`. The same went the other way (Rotation onto a path ledge) and for hidden boxes (tree sizes onto Random trees, a door's cycle times when it isn't cycling). Cause: `groupChange` applied the box to every selected stamp of that type. Fix: only to those whose own inspector has that box (what GLOSSARY.md already says type sections show). Test: `tests/path_editor/type_sections.py` (fails on the old build: the free ledge gets `s: 120, u: 3` and loses its place; passes now).

## Tests
`path_editor` on the merged branch with the fix: 32 pass, 0 flaky, 0 failing (including the new one). `levels --only every_way_in`: pass.

## For Ricky (in BACKLOG.md)
- Typed values outside a box's range are kept as typed (the min/max only limit the arrows): a ledge Length of -50 or a cycle of 0 seconds goes into the layout. Clamp typed values to the box's range? (`applyOk`, path-editor.html ~1144)

## Setup oddities
- Merged `Nightly-bugs`, `Nightly-gameplay-edges` and `main` into the branch (no conflicts); `Nightly-perf` and `Nightly-tests` were already in. The first `git fetch` of `main` was refused as non-fast-forward (the shallow ref was stale), so the first ancestry check passed wrongly; fetched again with `+` and merged it.
- The harness still hardcodes `/home/claude/poly-runner` (already in BACKLOG.md); symlinked it again. Python Playwright installed again (`playwright==1.63.0`).
- Next three nights (slices 4, 5, 1) are all near the average share: none oversized.
