# Nightly sweep: Editor edge cases & etc.

Tag `path-editor-edges`, branch `Nightly-path-editor-edges` (the names stay from when it was the Path Editor sweep alone), 8 slices: 1 to 5 are slice set `path_editor` (`path-editor.html` and the game's side of it, `src/ui/path-editor-host.js`); 6 to 8 are the "etc." slices below, the folders no other sweep reads. The whole round takes eight nights, so try different edges each time round: the reports of the last pass over the same slice say which. Every night this sweep drives one slice to its edges and reads it for economy, and fixes only what is clearly broken or provably wasteful. The shared rules are in `SWEEPS.md`: read it first, then this file. Together with CLAUDE.md they are the whole job.

Never change features, physics, tuning numbers, level content, character models, looks or design: anything like that goes to Ricky (SWEEPS.md, For Ricky).

## Slices
`python3 tools/reslice.py --set path_editor` prints rows 1 to 5. Rows 6 to 8 are fixed:
- 6. `desktop/` (the Electron app; not `package-lock.json`) and `site/index.html` (the downloads page).
- 7. `tools/` (build, embed, package, release, Electron, model baking, dependency check, reslice) and `.github/workflows/` (until B5 retires them: read only, never change).
- 8. `src/data/` (character models and settings, the changelog, level files).
"Next slice" in the state file goes 1 to 8; after 8 comes 1.

## The work: slices 1 to 5 (the Path Editor)
Find out what the slice does (tools, stamps, the inspector, the piece list, presets, layers, the 3D View, saving and opening), then drive it, in the standalone editor (`pe_ready`) and inside the game (`openPE`), and check both what it looks like and what it produces.

**Edges to try** (pick the ones that fit the slice):
- Limits: an empty layout, a single stamp, hundreds of stamps, stamps at the ends of a path and far outside it, the smallest and largest value every inspector box allows, typed values that are out of range, not numbers or empty.
- Editing: undo and redo at both ends and across a save, copy and paste of nothing or of everything, several stamps selected with mixed values, presets and layers at their limits (hidden, empty, every stamp on one), drawing very short and very long strokes, rotating and stretching to zero.
- Round trips: save, open, export and import, a loop through the game (Play in Sandbox, back to the editor): the layout must come back identical. Old layout files must still open.
- The 3D View: entering and leaving it, picking, carrying (G) and dropping at the edges of the world, the camera readout.

**Look for, on screen**: boxes out of their grid slot or overflowing sideways, labels cut off, a selection drawn in the wrong place, ghost or shadow stamps left behind, the map and the 3D View disagreeing.

**Look for, in behaviour**: the editor and the game disagreeing about the same layout, anything that differs after a save and reload or a round trip, values that turn NaN or leave their range, a selection or tool stuck on, errors in the console.

Fix only a clear fault with one obvious cause, locally, with a test that shows it (`tests/path_editor/<feature>.py`; for something visual, before and after screenshots in `sweep-reports/<night>/`). If the fix would change how the editor is designed or how a stamp plays, do not change it: it goes to "For Ricky" with the steps. Never hand-edit between `<!--PE-BEGIN-->` and `<!--PE-END-->`: edit `path-editor.html`, then `python3 tools/mk_pe_embed.py`.

## The work: slices 6 to 8 (etc.)
Read all of the slice, run what can be run headless, and look for bugs, edges and economy alike:
- **Edges**: missing or empty inputs, paths with spaces, a second run over the output of the first (it must give the same result), a file the tool expects that isn't there, a version or label that disagrees with the game's.
- **Desktop (6)**: no window can open headless, so read `main.js`, `preload.js`, `backup.js`, `update.js` against what `tests/ui` and `tests/path_editor/desktop_backups.py` cover; run `node --check` on each; check what `build-and-install.sh` and `tools/build_release.py` assume about each other. The downloads page: every link and file name matches what `tools/build_release.py` makes.
- **Tools (7)**: run each tool that only writes files into a copy of the repo in /tmp (`git worktree add /tmp/etc HEAD`): `tools/build.py` and `tools/mk_pe_embed.py` must give byte-identical output twice running; `tools/check_deps.py` and `tools/reslice.py` must run clean. Never run anything that publishes, pushes, tags or installs.
- **Data (8)**: every file in `src/data/` is used (named in `src/manifest.json`, the build or the code: grep); JSON parses; the level files (`grass-canyon`, `oceana-crags`, `sunset-hill`, `test-track`, `user-def`) are one line each, so `wc -l` shows 0 (a file with no characters is a real problem); model files are the size the game needs (`tools/bake_models.py` notes say how they are made). Never edit a model, a settings file or a level: findings go to Ricky.
- **Economy**: wasted work (a step done twice, a file read twice, a build step whose output nothing uses), a stale file nothing names, code or wording that would say the same more simply, two docs (or a doc and a comment) that point back and forth for the same thing. Fix only what is small, local and provably the same output (byte-identical builds, the same test results); anything else, and every stale file, doc or data change, goes to Ricky with a Rec.

A fix in slices 6 to 8 is tested like any other (SWEEPS.md, Testing rules: `desktop/` -> `ui`; `tools/` -> the whole build and `levels --only every_way_in`, plus the byte-identical check; `src/data/` is never changed).

## The message
Name the sweep "Editor edge cases & etc.", and say which slice (a Path Editor part, or which etc. folders).
