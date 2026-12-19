# Nightly 2026-12-18-1600-path-editor-edges: Path Editor edge cases, slice 2 of 5

Slice 2: `path-editor.html` 601-944: map drawing (`draw`, `drawStrip`, `windDraw`, `drawGhostPaths`, `drawObj`), the piece list, the start of the inspector (group sections). Merged main and the three Nightly branches (no conflicts).

## Looked at
Read all of it. Checked the grid loops against the zoom limits (0.05 to 6, and `mapImage` skips the grid), ghost paths on hidden layers, the piece-list fields and their ranges, group sections with mixed values. No clear fault found. Under tonight's rules no test or browser check was run, so nothing was driven.

## Built
- Backlog item (C261216, mine): Missing test for the shipped level files. Wrote `tests/path_editor/level_files.py` (each level file opens and saves back with every value, heading read as rot, trapped dropped; a second open is identical). **Written, not run**: the test watcher will run it; if it fails on a rule I guessed (a key the editor renames or rounds), the failure list shows which.

## For Ricky
Nothing new.

Usage: weekly +0%, five-hour +2% (/12 = 0.2% of the week)
Counts: built 1, added 0, asked 0, resolved 0, own 0
