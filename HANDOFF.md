# Handoff (2026-11-29, v205 published)

## Goal
v205 published: Path Editor backlog items, Sunset Hill's island.

## Done
- v205 (unpublished): cursor readout shows the ground's Y. Game hook `__groundY(json, x, z)` (path-editor-host.js) reuses yInfo's build and returns `sbFoot` minus y0; editor asks 60 ms after the mouse stops, not while dragging. Test `tests/fu/gy1.py`.
- S = Select / Move; Shortcuts column (`#keys`) left of everything, sticky, capped to screen height. Keep its list in step with the keydown handler. Test `tests/fu/keys1.py`.
- Draw for Platform and Wind (`DRAWABLE`). Platforms have no Starts From, so `drawCommit` lays them end to end unjoined. Test `tests/fu/draw3.py`.
- Next-stamp panel = inspector for every kind (removed the `ghost` gates in `renderInsp`). Where-it-goes choices (Rotation, Shape, Starts From, Turn, Place at X, Z) live in `NEXT[kind]`, applied by `mkNext`; Draw skips them (`mkNoNext`). Layer there sets the active layer. Delete/Next Piece/Split/Space stay placed-only. Test `tests/fu/ghost1.py` fails if any kind's inspector gains a field the panel lacks.
- Published v204 (2026-11-29): wind true Y, Tilt With the Ground fix, Additive terrain patches.
- Wind with a true Y (`yAbs`): it used to always sit on the ground (`sbWindAt` and the streaks used only `sbFoot`). Now `sbWindLift(W)` lifts every piece by `o.T - ground at the strip start`, so the bottom keeps the ground's shape, like a ledge.
- Path Editor: Up/Down Measured From (`wtg`) was missing from the inspector's text-value list, so it was read as a number (0) and snapped back to Flat, and `tiltWithGround` was never saved. Added `wtg` to that list.
- Terrain Patch Height With Others (sandbox.js patch loop + path-editor.html inspector/save/load): Supersede (default, unsaved) or Additive (`heightMode: 'additive'`). Additive: y += lift (Y minus ground at centre, measured at build before ledge Ys) + Bumpy Grass bumps; Flat/Bumpy paint grass, Toxic sets `tAdd` (reapplied as wL2 = 3 after hills/crags/lakes), Ocean only adds the sea. Test `tests/fu/patch1.py`; sup1, ends1, toxter1, y1, peobj, pesave, y3 pass.
- CHANGELOG v204 entry (label still v203 until publish). New test `tests/fu/wind3.py`; wind1/wind2, peobj, pesave, ends1 pass.

- Sunset Hill's island (centre -4700, -4700): ring ravines ~100 wide (`shIslK`, `shRavHW`), island +100 via `shIsland` in `shBase` (floors unchanged). `__shDbg` returns the lift third. Test `tests/fu/shisl1.py`.

## In progress
- Nothing.

## Decisions
- Ricky: Additive patches for all four grounds, Open Ocean included ("just for fun"); a Y lifts the whole overlay, defaulting to the ground's own height.
- Raised wind follows the ground lifted (ledge rule), not flat at its Y. Chosen by Claude since Ricky didn't pick; flat would be a one-line change in `sbWindLift`.
- Ricky: Tilt With the Ground is measured along the blow direction; off by default.

## Next steps
1. 3D view: review done (BACKLOG, Decision); waiting on Ricky for stage 1. Then Rig Editor group.

## Gotchas
- `tests/fu/sunset1.py` skips the island's inner ravine walls (its rise lives in `shBase`, so they read as 80° there).
- After `git stash` or any rebuild, rerun `tests/mk_test.py` before testing: tests read the copy it makes, not poly-runner.html.
- Entering any sandbox goes through Character Select: tests click `#pcLast` after `#dtBlank`/`#dtSandbox`.
- A `//` comment mid-line swallows the rest: `chk.py` catches it; put comments at line ends.
- `pefuzz.py` reports 1 err here: a blocked font load (net::ERR_FAILED), not a bug.
- Headless the game clock runs slow: wait on a state, not a fixed time.
- Shallow clone: `git -c push.negotiate=true push`; fetch main and next with `--depth=50` before merging.
- Tests leave `shots/` behind; don't commit it.
