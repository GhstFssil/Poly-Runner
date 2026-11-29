# Handoff (2026-11-28, night)

## Goal
Plan the 20 backlog items Ricky added on 2026-11-28, grouped by game files (BACKLOG.md now has the groups).

## Done
- BACKLOG.md regrouped: Rig Editor, Menus, Camera and spawn, Comet, Wind, Dash Line, Path Editor.
- Wind bug found (no code change): Ricky's sandbox winds hold `upAngle` -135; game clamps to -90 (straight down = no effect, no visible streaks); Path Editor loads it unclamped.

## In progress
- Camera and spawn, and Comet (star-charge lock, no Runner's Pose) done on `next` (v203 CHANGELOG entry; label still v202 until publish). Comet spin fixed: the r128 mixer skips writing a bone whose clip value is unchanged, so additive pose changes (cqAdd) piled up in steady flight; cqBase/cqDone in comet.js restore the clip pose first.

## Decisions
- Ricky: Rig Editor stretch = drag single corners to reshape freely.
- Ricky: star charge locks Comet's speed at 0, turning to aim still allowed.
- Ricky: Draw for every strip with length and bend: adds Platform and Wind (`STRIPS` minus `DRAWABLE`).
- Proposed order: Camera and spawn, Comet, Menus, Wind, Dash Line, Rig Editor, Path Editor; one area per session.

## Next steps
1. Wind: Up/Down range -180..180 (Ricky: -135 = -45 the opposite way), visibility fixes, then a Tilt With the Ground option.
2. Menus done (pickThen(go, back) for sandboxes; tests click #pcLast after #dtBlank). Next group: Wind (sandbox.js + path-editor.html): Up/Down -180..180, visibility, then Tilt With the Ground.

## Gotchas
- Entering any sandbox now goes through Character Select: tests must click `#pcLast` (or a `.pickChar`) after `#dtBlank`/`#dtSandbox`. The Path Editor's own Play still starts directly.
- three.js r128 AnimationMixer writes a bone only when the mixed value changed since last frame: never add onto bones (`*=`, `+=`) without restoring the clip pose (see cqBase in comet.js).
- Headless the game clock runs slow: wait on a state (e.g. `__rp()[1]`), not a fixed time.
- `lh1.py` "(Faceplant over)" can flake under load (2.5 s skid wait); rerun before chasing it.
- Shallow clone: `git -c push.negotiate=true push`; to merge main into next, fetch both with `--depth=50` first (else "unrelated histories").
- Headless tests need `--use-angle=swiftshader --enable-unsafe-swiftshader`.
- Tests leave `shots/` behind; don't commit it.
