# Nightly 2026-12-13 07:30, path-editor-edges: Editor edge cases & etc., slice 5 of 8

## Share
Slice 5: `path-editor.html` 1648-1894 (the map's last pointer handlers, the wheel and keyboard shortcuts, copy / paste / delete / duplicate, presets, layers, the ground under the layout, the 3D View's live send, `mapImage`, `fitView`) and `src/ui/path-editor-host.js` (the 3D View: carrying with G, picking, the camera readout, `sbShowY`, `yInfo`, `groundY`, `openPE`). Also read the hosted block `tools/mk_pe_embed.py` adds (`carryShot`, `carryDrop`, `pickAt`, `pickId`) and `levelMapImage` in `src/ui/screens.js` (the only user of `mapImage`). Second pass: the first (2026-12-08) covered copy/paste, presets, layers and Play mid-carry, so tonight went to the 3D View's keys and carrying at the edges.

## What I tried
- 3D View (Grass Canyon): holding G down so the key repeats; flying 360,000 units out and carrying a stamp there; dropping it.
- Standalone: renaming a layer to blank, to the same name, and undoing.
- Read: `mapImage` with a selection (not reachable: the level maps use their own fresh editor), `yInfo` / `groundY` sharing one build (the keys match: both use the compact layout text), carrying more than 60 stamps (only 60 rings show, all move).

## Found and fixed
- **Holding G a moment too long dropped the stamp at once, and moved it.** The first press picks the stamp up; the key's repeat (after about half a second) counted as "G drops", so the stamp landed on the crosshair line straight away, usually somewhere else, as one edit. The repeats are now ignored while carrying (`path-editor-host.js`, the 3D View's key handler). Test: `tests/path_editor/carry_key_hold.py` (passes; before the fix a scratch probe of the same steps showed the carry ending on the first repeat and the layout changed).

## Not changed
- A carried stamp can be dropped 360,000 units out (no limit on where a stamp stands); the editor has no limit elsewhere either, so this looks intended. Not asked.
- The layer-rename probe gave muddled undo results, but only with synthetic change events that cannot happen with real typing; nothing found.

## Tests
`carry_key_hold`: pass. `view3d_play`: pass. `view3d`: fails ("Q goes up", "E goes down") alone twice and also on v218.1, so not from tonight's change: for the tests sweep (its key holds are timed, 400 ms, and the 3D View flies on wall time).

## For Ricky
Nothing tonight.

## Time and efficiency
23 min, efficiency 62. Biggest waste: a wait loop that used `pgrep -f` matched itself and sat 5 minutes (SWEEPS.md already warns of this); also a 3-test run cut off by the 240 s limit, so one test ran twice, and three runs of an inconclusive rename probe. Improvements: none new (the comma-list `--only` and one-test-per-command notes are already open in BACKLOG.md).

## Setup
Merged `main`, `Nightly-backlog`, `Nightly-bugs`, `Nightly-gameplay-edges` (no conflicts); the others were already in. Next three nights are slices 6, 7, 8 (the fixed etc. folders, not sized by reslice).

Counts: built 0, added 0, asked 0, resolved 0, own 2
