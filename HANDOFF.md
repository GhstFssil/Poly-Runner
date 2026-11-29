# Handoff (2026-11-28, night)

## Goal
Work through the 2026-11-28 backlog groups, one area per session.

## Done
- Published v203 (2026-11-28): Camera and spawn, Comet, Menus, Wind, Dash Line.
- Dash Line (ui/dash-line.js): dots turned to the ground normal (the gentler one-sided slope, so gap edges don't stand a dot up); where a bank rises into a wall the line moves onto the wall face (same steps as sbWallMove, gated by WALL_STEEP like sbWallEnter). Test `fu/dl2.py`.
- Wind (sandbox.js + path-editor.html), all four items:
  - Streaks: pool 160, born in any wind piece within 100 units of her (`B.windP`, re-listed every 0.25 s), at any height in the box; full bright to 70, gone at 140; longer when far.
  - Up/Down -180..180 in game and Path Editor (no clamp at ±90; the math tips over naturally). Path Editor arrow points back past ±90.
  - Tilt With the Ground: saved `tiltWithGround: true` (Path Editor `o.wtg` 'flat'/'ground'); each piece caches the ground slope along its blow direction (`e.gs`), added to Up/Down in `sbWindAt`.
  - New test `tests/fu/wind2.py`; `fu/wind1.py` and the Path Editor tests pass.

## In progress
- Nothing.

## Decisions
- Ricky: Tilt With the Ground is measured along the blow direction; off by default.
- Ricky: Rig Editor stretch = drag single corners to reshape freely.
- Ricky: Draw for every strip with length and bend: adds Platform and Wind (`STRIPS` minus `DRAWABLE`).

## Next steps
1. Remaining groups: Rig Editor, Path Editor.

## Gotchas
- Entering any sandbox goes through Character Select: tests click `#pcLast` after `#dtBlank`/`#dtSandbox`.
- three.js r128 AnimationMixer writes a bone only when the mixed value changed: never add onto bones without restoring the clip pose (cqBase in comet.js).
- A `//` comment mid-line swallows the rest: `chk.py` catches it; put comments at line ends.
- `pefuzz.py` reports 1 err here: a blocked font load (net::ERR_FAILED), not a bug.
- Headless the game clock runs slow: wait on a state, not a fixed time. `lh1.py` "(Faceplant over)" can flake.
- Shallow clone: `git -c push.negotiate=true push`; fetch main and next with `--depth=50` before merging.
- Tests leave `shots/` behind; don't commit it.
