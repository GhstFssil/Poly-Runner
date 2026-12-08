# Nightly 2026-12-08-path-editor-edges: Path Editor edge cases, slice 5 of 5

## Share
Slice 5: `path-editor.html` lines 1603-1848 (the end of the map's pointer handlers, the wheel and keyboard shortcuts, copy / paste / delete / duplicate for a selection (`snapshotSel`, `pasteSnap`, `copySel`, `pasteClip`, `dupSel`), presets, layers, the ground under the layout (`terEnsure`, `terPaint`, `drawTerrain`), the 3D View's live send (`liveSoon`), `mapImage`, `fitView`) and `src/ui/path-editor-host.js` (the game's side: the 3D View, carrying with G, picking, `sbShowY`, `yInfo`, `groundY`, `openPE` and its hooks). Also read `ensureLayers`, `lyrOf`, `pathLayerOf`, `objPick` and the layout text's layer fields (`afterEdit`, load). First pass over this slice.

## What I tried
Standalone editor (`pe_ready`):
- Copy and paste with nothing selected, nothing copied; Ctrl+A, copy, paste of 303 stamps (300 trees and a chain of three joined ledges) and undo; Ctrl+D of everything and undo. Joined chains keep their joins (pasted as a new chain), nothing NaN or null, undo restores the layout exactly.
- Presets: a name with quotes, `<b>` and `&` (shown as typed, escaped), a blank rename, stamping 303 stamps from a preset, deleting the preset that is armed (the tool goes back to Select, the next click stamps nothing), undo.
- Layers: adding three, pasting onto the new top layer, hiding it then Ctrl+A, a blank rename, deleting every layer but one, undo all the way back.

Inside the game (`openPE`): the 3D View on Grass Canyon, a stamp picked, G to carry, then Play in Sandbox while carrying.

## Found and fixed
- **Adding a layer moved every stamp from a saved file onto the new layer.** A file leaves out the layer of anything on the first layer, and "no layer" meant "whatever layer is first now". Add Layer puts the new layer first, so after any reload (or Load From Box, Open File, Import) every such stamp and path jumped onto the new, supposedly empty layer: its count showed all of them, hiding it hid the whole level, and the old layer showed 0. Moving a layer up or down did the same. Stamps made in the same session were not affected, so it depended on whether the editor had been reloaded. Fix: on load (every edit, in `ensureLayers`) a stamp or path with no layer, or one naming a layer that is gone, is put on the first layer by id. The saved file is unchanged for a plain load and save (the first layer is still left out). Test: `tests/path_editor/layer_order.py`.
- **A blank layer or preset name showed an empty box.** The name taken is "Layer" / "Preset", but the box stayed empty (the layers panel is not redrawn while you are in it). The box now shows the name taken (same as the Width box fix of last night). Test: `tests/path_editor/layer_order.py` (4 of 10 checks fail on v216, all pass now).
- **Play in Sandbox from the 3D View left the 3D View's bits in play.** The camera readout ("X 0 Y 19 Z 30 facing -Z") stayed over the top left of the game during play, the selection rings and beams stayed in the world, and a stamp being carried (G) stayed carried, with its see-through copy left in the scene. Closing the editor or switching the 3D View off cleaned these up; Play did its own shorter clean-up that missed them (`peHost.__play`). Fix: Play now ends the carry, hides the rings and the readout too. Test: `tests/path_editor/view3d_play.py` (3 of 7 checks fail on v216, all pass now). Screenshots: `2026-12-08-path-editor-edges/play_from_3d_before.png`, `play_from_3d_after.png`.

## For Ricky (in BACKLOG.md)
- A new stamp placed while the active layer (★) is hidden or locked goes onto that layer and vanishes at once (or can't be selected); so does a paste or preset whose own layer is gone. Show the layer, switch the active layer, or warn? (`stampTool` and `pasteSnap`, path-editor.html ~447 and ~1673)

## Tests
`path_editor` on the merged branch with the fixes: 37 pass, 0 flaky, 0 failing (including the two new ones). `levels --only every_way_in`: pass. Both new tests fail on v216.

## Setup oddities
- `origin/main` had moved during the night (the bugs, perf and gameplay-edges sweeps' notes); the first fetch was refused as non-fast-forward, so I fetched it again and merged it. Merged `Nightly-backlog`, `Nightly-bugs`, `Nightly-gameplay-edges` and `Nightly-perf` (no conflicts); `Nightly-tests` was already in.
- Python Playwright installed again (`playwright==1.63.0`). The `/home/claude/poly-runner` hardcoding is gone (tests find the repo themselves now).
- Next three nights (slices 1, 2, 3) are all near the average share: none oversized.
