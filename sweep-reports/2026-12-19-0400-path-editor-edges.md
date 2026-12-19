# Editor edge cases & etc., 2026-12-19 04:00, Nightly-path-editor-edges

Share: slice 3, path-editor.html 936-1282 (the inspector: every stamp's boxes, how a typed value is applied, the JSON the editor writes). Read only; no test of any kind was run (SWEEPS.md, Testing rules).

Found and fixed (1):
- A drawn patch's Width / Length box took any typed number (`parseFloat`, only "at least 1"), so 99999999 stretched the outline far past the box's 4 to 20000 range, while every other patch held it. It now uses `boxNum` like the rest. Test written, not run: `tests/path_editor/drawn_patch_limits.py`. Side effect: an empty or 0 box on a drawn patch now gives 4 (as on other patches) instead of changing nothing.

Looked at, nothing wrong: typed Y (empty, Infinity), join-cycle check, group edits with mixed values, next-stamp panel, the JSON writer for every type.

Left for Ricky: nothing. No efficiency proposal worth making.
Setup: all four shared branches merged cleanly. No open entries of this sweep to act on.

Usage: weekly +0%, five-hour +3% (/12 = 0.3% of the week)
Counts: built 0, added 0, asked 0, resolved 0, own 1
