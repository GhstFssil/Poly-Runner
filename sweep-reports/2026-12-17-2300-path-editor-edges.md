# Editor edge cases & etc., 2026-12-17 23:00, slice 1 (path-editor.html 1-599)

Setup: on Nightly-path-editor-edges, main and the other Nightly branches merged. Share: the path build, 3D segments, strips, hit tests, Layer-Split Overlap. Read all of it. No tests are run by sweeps (watcher runs them).

Found and fixed: Layer-Split Overlap always took an undo step, even when nothing overlapped or the pile was already on separate layers, so Undo then seemed to do nothing. It now keeps the step only when it moves a stamp or makes a layer. Test written, not run: tests/path_editor/split_undo.py (Tests: path_editor/split_undo.py).

Looked at, left alone: at(s) returns NaN for a NaN distance (callers seem to give numbers; not proven). Nothing for Ricky.

Efficiency 80: the biggest waste was reading the whole slice in long lines.
Usage: on credits
Counts: built 0, added 0, asked 0, resolved 0, own 1
