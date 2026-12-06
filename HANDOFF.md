# Handoff
Last updated 2026-12-05 20:20 (v217 on `next`, unpublished: Copy Settings). Overwrite each time; keep under 40 lines. Change record: HISTORY.md (don't read unless asked).

## Goal
Physics Engine done (v216). Now: Ricky's physics bug reports from play.

## Done (2026-12-05)
- Physics Engine phases 2 to 7 (v216, published).
- `next`: Physics Panel Copy Settings button (`physCopy`, `physSettingsText`, test `ui/copy_settings`); CHANGELOG v217. ui area: 9 pass.
- BACKLOG: Rise field for 3D segments (Ricky's idea).

## In progress
- Ricky's bug reports (BACKLOG, 2026-12-05): Terminal Velocity in the air lets an upward push float her forever (confirmed on stock settings; the Barrier bounce); Terminal Velocity on Slopes holds a climb's loss too (endless climbs); the 2 s launch to Y 2000 on his 90° 3D segment, not reproduced.

## Decisions
- (Ricky) A character's move number is a stat; a stamp or sandbox trait is a built-in dial.
- (Claude) Copy Settings counts a stat as changed against what the character ships with (`SHIPPED`), a built-in dial against its default.
- (Claude) Engine Calls only assign; the Velocity Parts settle lazily at the next step.

## Next steps
1. Ricky: say whether to fix the two Terminal Velocity bugs as suggested in BACKLOG (movement changes: `physics_same.py --record` after).
2. Ricky: for the launch, Physics Recorder on, do the run, Export Recording, plus Copy Settings; send both.
3. Publish v217 when Ricky asks.

## Gotchas
- One browser test at a time (about 2.3 GB each). `run_area.py all` takes about 80 min.
- Rig() takes `storage={'runnerRig2': json}` to load someone's saved stats into a test browser.
- Move stats in molly.js, comet.js and lock-heading.js are declared without values (`rigRead()` runs `applyStats` first).
- `physics_same.py --record` only when a movement change is meant. `physLive()` settles the parts before reading.
- The Path Editor's `seg3d` and the game's `sb3dSeg` must stay alike (`path_editor/loop_preset.py`).
