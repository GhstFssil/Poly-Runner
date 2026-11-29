# Handoff (2026-11-28, night)

## Goal
Plan the 20 backlog items Ricky added on 2026-11-28, grouped by game files (BACKLOG.md now has the groups).

## Done
- BACKLOG.md regrouped: Rig Editor, Menus, Camera and spawn, Comet, Wind, Dash Line, Path Editor.
- Wind bug found (no code change): Ricky's sandbox winds hold `upAngle` -135; game clamps to -90 (straight down = no effect, no visible streaks); Path Editor loads it unclamped.

## In progress
- Nothing. No game code changed.

## Decisions
- Ricky: Rig Editor stretch = drag single corners to reshape freely.
- Ricky: star charge locks Comet's speed at 0, turning to aim still allowed.
- Ricky: Draw for every strip with length and bend: adds Platform and Wind (`STRIPS` minus `DRAWABLE`).
- Proposed order: Camera and spawn, Comet, Menus, Wind, Dash Line, Rig Editor, Path Editor; one area per session.

## Next steps
1. Ricky to answer: what wind Up/Down -135 should mean (honour past ±90?), and what "wind follows ground height" means (it already rises with the ground; tilt is from flat).
2. Then start Camera and spawn + Comet on `next`.

## Gotchas
- Shallow clone: `git -c push.negotiate=true push`; to merge main into next, fetch both with `--depth=50` first (else "unrelated histories").
- Headless tests need `--use-angle=swiftshader --enable-unsafe-swiftshader`.
- Tests leave `shots/` behind; don't commit it.
