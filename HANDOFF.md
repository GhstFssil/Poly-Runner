# Handoff

## Goal
Work through BACKLOG.md's Planned groups (sorted 2026-12-02). Path Editor tools, Rig Editor Leg Twist and Comet's Water Skim done on `next`, not published (CHANGELOG entry under v213).

## Done (on `next`, unpublished)
- Type sections: several stamps selected -> one inspector per kind (`renderGroup` -> `groupSection` / `groupChange`), every box a single stamp has (Ricky: no nudges or special cases); (mixed) where they differ (`MIXED` in dropdowns); buttons stay out. `renderInsp`'s body is `inspHTML(o, ghost)`; one field on one stamp is `applyOk`. Test `fu/pegrp1.py`.
- Drawn terrain patches: Draw + Terrain Patch -> `drawPatch`; `shape: 'drawn'`, `points` centred in the patch's frame. Game: `patchRec` gives every patch `pd` (signed distance); `level3H` and props.js's toxic-tree check use it. Test `fu/patch2.py`.
- Leg Twist: `tL` / `tR` in `KD` and `CQ_KEYS` (Jump, Slide, Faceplant, Runner's Pose, Drift adds, Comet's and Brass's poses), `__cometQ` / `toPose` / `poseDrift` turn the hip by qy after its swing (L +, R -: + toes out); mirrors swap them. Loops (`idle.`, `step.`, `runS/M/F.`) via `legTw`. Test `fu/legtw1.py` (measures the turn round the thigh's axis: exactly the stat).
- Water Skim: `skimOn` (comet.js, each step: Hover and speed >= `HOV_SKIM` 25 Zips) makes `groundH` take `sbWaterTop` (sea `SB.waterY` or a lake's `wy`) when it is above the ground and she is not under it; `groundGrad` gives it flat. Test `fu/skim1.py`.

## In progress
- Nothing.

## Decisions
- (Claude, unreviewed) A drawn patch is picked by its bounding box on the map. Leg Twist range -90..90 on the sliders, held to -180..180 when typed.

## Next steps
- Ricky asked for a % slowdown in water stat: what counts as in water, and whose stat, being settled with him.

## Gotchas
- Molly's clips are baked into her saved model by the Rig Editor (`clipFrom`); pose changes reach the game only when she is saved. Comet's and Brass's overlays use `__cometQ` live.
- `tests/peinsp.py` fails on some seeds before these changes too (`pathdraw` first: timeout; `follow` slot differs).
- Flaky: `fu/deckstamp.py`, `fu/climb1.py`, `fu/comet3.py`, `fu/comet1.py` (Fly line), `fu/cam1.py`, `fu/v3pick1.py`. Don't run two browser tests at once.
