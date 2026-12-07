# Nightly sweep: Path Editor edge cases

Tag `path-editor-edges`, branch `Nightly-path-editor-edges`, slice set `path_editor` (5 slices: `path-editor.html` and the game's side of it, `src/ui/path-editor-host.js`; the whole editor every five nights, so try different edges each time round: the reports of the last pass over the same slice say which). Every night this sweep drives one slice of the Path Editor headless to its edges, checks what it shows and what it hands the game, and fixes only what is clearly broken. The shared rules are in `SWEEPS.md`: read it first, then this file. Together with CLAUDE.md they are the whole job.

Never change features, physics, tuning numbers, level content, looks or design: anything like that goes to Ricky (SWEEPS.md, For Ricky).

## The work
Find out what the slice does (tools, stamps, the inspector, the piece list, presets, layers, the 3D View, saving and opening), then drive it, in the standalone editor (`pe_ready`) and inside the game (`openPE`), and check both what it looks like and what it produces.

**Edges to try** (pick the ones that fit the slice):
- Limits: an empty layout, a single stamp, hundreds of stamps, stamps at the ends of a path and far outside it, the smallest and largest value every inspector box allows, typed values that are out of range, not numbers or empty.
- Editing: undo and redo at both ends and across a save, copy and paste of nothing or of everything, several stamps selected with mixed values, presets and layers at their limits (hidden, empty, every stamp on one), drawing very short and very long strokes, rotating and stretching to zero.
- Round trips: save, open, export and import, a loop through the game (Play in Sandbox, back to the editor): the layout must come back identical. Old layout files must still open.
- The 3D View: entering and leaving it, picking, carrying (G) and dropping at the edges of the world, the camera readout.

**Look for, on screen**: boxes out of their grid slot or overflowing sideways, labels cut off, a selection drawn in the wrong place, ghost or shadow stamps left behind, the map and the 3D View disagreeing.

**Look for, in behaviour**: the editor and the game disagreeing about the same layout, anything that differs after a save and reload or a round trip, values that turn NaN or leave their range, a selection or tool stuck on, errors in the console.

Fix only a clear fault with one obvious cause, locally, with a test that shows it (`tests/path_editor/<feature>.py`; for something visual, before and after screenshots in `sweep-reports/<night>/`). If the fix would change how the editor is designed or how a stamp plays, do not change it: it goes to "For Ricky" with the steps. Never hand-edit between `<!--PE-BEGIN-->` and `<!--PE-END-->`: edit `path-editor.html`, then `python3 tools/mk_pe_embed.py`.

## The message
Name the sweep "Path Editor edge cases".
