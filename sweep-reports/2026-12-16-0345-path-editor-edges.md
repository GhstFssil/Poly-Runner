# Editor edge cases & etc., 2026-12-16 03:45, slice 8 (src/data/)

All shared branches merged cleanly. First pass over this slice.

## Your own entries first
- (C261215) Delete the two old build tools: done. `tools/mk_electron.py` and `tools/package.py` removed (`build_release.py` does their job), the font install lines taken out of `tests/setup.sh`, and `tests/core/repo_paths.py` updated. Nothing else in the code names them (SWEEP-PATH-EDITOR-EDGES.md still does; asked below). Tests: `core/repo_paths.py` pass, `levels --only every_way_in` pass, `tools/rebuild.py` clean.
- (C261215) Bake the models again: answered no, ticked.

## Slice 8
Read and checked: the changelog, four level files, three model settings files, `user-def.json`, the three model files (structure), `bake_models.py`.
- Every file in `src/data/` is named in `src/manifest.json`, and every JSON parses. The level files are one line each (0 newlines), not empty.
- Levels: no duplicate stamp ids, no stamp on a missing layer, no nulls.
- Opened each level in the Path Editor and saved it back, twice. Sunset Hill came back identical. Grass Canyon (30) and Oceana Crags (13) rewrite the old `heading` as `rot`, which the game reads the same way (`sandbox.js` load). Oceana Crags also drops `trapped` (ignored on purpose: pits are gone). Test Track loses its `track` section list, rounds two distances to 0.1 and gains defaults; it is not meant to be edited. The second save always matched the first. No page errors.
- Changelog: 70 entries, no blank or repeated line, newest v218.13 as the page label says.
- `user-def.json` is still used (the base layer under Molly's settings; it alone holds 8 run and hair values).
- Models: headers and lengths right, the same 13 animations each, no unused data blocks. Each stores about 47 KB of blocks twice (about 190 KB of the 6.3 MB game file once encoded). That comes from the export step; not worth asking about.

Nothing to fix.

## For Ricky (BACKLOG.md)
- Efficiency: the sweep file still names the deleted `mk_electron.py`.
- Missing test: the shipped levels open and save in the Path Editor with nothing lost.

## Limits and next
2 of 3 edits unused. Next: slice 1; slices 1 to 3 are all under 1.4 times the average.

## Time and efficiency
3 min, efficiency 70. Biggest waste: printing every key of the settings files while comparing them, and one check script cut short by a bad edit and re-run.

Usage: weekly +1%, five-hour +5% (/12 = 0.5% of the week)
Counts: built 1, added 1, asked 1, resolved 0, own 0
