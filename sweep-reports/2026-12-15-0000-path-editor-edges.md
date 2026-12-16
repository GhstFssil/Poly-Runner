# Editor edge cases & etc., 2026-12-15 00:00, slice 7 (tools/ and .github/workflows/)

All shared branches merged cleanly.

## Your own entries first
Built (on this branch), tested by `tests/path_editor/file_values.py` plus path_panel, missing_position, short_chain, load_refused, old_save, inspector_clamp:
- (C261212) A layout file's Width is held to 2 to 40, and a number given as text reads as the boxes read it (not a number is 0). Editor and game. No shipped level has a width outside the range or a number as text.
- (C261212) A placed stamp's X and Z boxes stop at -99999 and 99999.
- (C261210) Joined chains are followed 1000 joints back (was 60), in the editor and the game; the same limit now guards the Starts From box and the loop check on load (they stopped at 60 and 100).
- (C261214) tests/setup.sh installs the desktop build's fonts (same versions as the release workflow); tools/mk_electron.py then runs.

Left for backlog (both rewrite SWEEPS.md): the two (C261212) efficiency items on Testing rules.
Declined by Ricky, ticked: the desktop update folder question and the downloads page wording.

## Slice 7
Read: build.py, mk_pe_embed.py, mk_electron.py, package.py, build_release.py, check_deps.py, reslice.py, bake_models.py, both workflows (read only, nothing seen to fix). Run in a copy of the repo at a path with a space:
- build.py and mk_pe_embed.py: byte-identical twice. check_deps.py and reslice.py (all, gameplay): clean.
- build_release.py: twice, 16 and 25 files, no duplicate names.
- **Fixed: bake_models.py could not run.** It imported tests/righ.py, gone since the tests moved into area folders; behind that, tools/build.py and tests/lib/build.py share a name. It now runs and gives the same three models twice running. No automated test (it was run by hand in the copy; it writes src/data).

## For Ricky
- The committed models (last baked 2026-12-01) differ from a fresh bake: only the face mesh (Molly and Brass 1182 to 1164 points, Comet 1356 to 1332; files about 2% smaller). Not checked by eye. Rec: re-bake (55%). src/data/*.glb, tools/bake_models.py.
- tools/mk_electron.py and tools/package.py look superseded by build_release.py (only tests/core/repo_paths.py names package.py; mk_electron.py is only named by package.py, repo_paths and setup.sh's font step). package.py also adds to an existing zip, so a second run can keep files that were removed. Rec: delete both, and the font step (60%).

## Limits and oddities
No limit hit. Level entry test (every_way_in) and repo_paths pass. Efficiency improvements: none proposed (dial 0). Next three nights: slices 8, 1, 2; none oversized.

9 min, efficiency 78. Biggest waste: a few searches and reads that had to be redone (a pattern grep rejected, a zip listing tool not installed).

Counts: built 4, added 0, asked 2, resolved 0, own 1
