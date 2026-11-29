# Handoff (2026-11-29, morning)

## Goal
Fix two wind bugs Ricky found in a level (on `next`, for v204).

## Done
- Wind with a true Y (`yAbs`): it used to always sit on the ground (`sbWindAt` and the streaks used only `sbFoot`). Now `sbWindLift(W)` lifts every piece by `o.T - ground at the strip start`, so the bottom keeps the ground's shape, like a ledge.
- Path Editor: Up/Down Measured From (`wtg`) was missing from the inspector's text-value list, so it was read as a number (0) and snapped back to Flat, and `tiltWithGround` was never saved. Added `wtg` to that list.
- CHANGELOG v204 entry (label still v203 until publish). New test `tests/fu/wind3.py`; wind1/wind2, peobj, pesave, ends1 pass.

## In progress
- Nothing.

## Decisions
- Raised wind follows the ground lifted (ledge rule), not flat at its Y. Chosen by Claude since Ricky didn't pick; flat would be a one-line change in `sbWindLift`.
- Ricky: Tilt With the Ground is measured along the blow direction; off by default.

## Next steps
1. Ricky to check the wind in his level; publish v204 when asked.
2. Remaining groups: Rig Editor, Path Editor.

## Gotchas
- Entering any sandbox goes through Character Select: tests click `#pcLast` after `#dtBlank`/`#dtSandbox`.
- A `//` comment mid-line swallows the rest: `chk.py` catches it; put comments at line ends.
- `pefuzz.py` reports 1 err here: a blocked font load (net::ERR_FAILED), not a bug.
- Headless the game clock runs slow: wait on a state, not a fixed time.
- Shallow clone: `git -c push.negotiate=true push`; fetch main and next with `--depth=50` before merging.
- Tests leave `shots/` behind; don't commit it.
