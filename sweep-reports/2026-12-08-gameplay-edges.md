# Nightly gameplay edge cases, 2026-12-08

Branch `Nightly-gameplay-edges`. Slice 5 of set `gameplay`: `src/sandbox/sandbox.js` 894-1555 (floating slab meshes and the ground cut, ramps and boost zones, path colours, wind (push, true Y, cycling, streaks), movers and doors in `sbTick`, checkpoint and goal crossing, pressure plates and targets, mud, the sandbox mesh builder, `sbPlaceMobs`, tips, toxic ground, cave hold-in, spawners).

## Setup
- Merged `origin/main`, `Nightly-backlog`, `Nightly-bugs` into the branch (perf, path-editor-edges and tests already in). No conflicts.
- Python Playwright was missing again; installed `playwright==1.63.0` with pip for the session (no repo change).
- Tonight's bugs sweep covered much of the same code (its slice 5) and fixed the target push-out direction; I focused on transitions and limits it did not drive.

## What I drove (headless)
- **Breaking a target, then loading a layout again** (the Path Editor's Play, or any `startSandbox`) within the halves' three seconds.
- **27 edge runs** (running at 20 u/s holding W, the Barrier at 60 u/s, and extra 0.5 s ticks for a dropped frame), each on a fresh layout: plates of radius 0.01 and size 0 (clamped to 0.5), a 500 x 500 halo plate with Only While Standing; targets of size 0.01 with hitbox 0.001, size 200 with hitbox 100, side travel 500 at period 0 and up travel -50 at period 0.0001 tilted and spun 90 with phase -1e9, height -20 on a post; wind of strength and top speed 1e6 blowing straight up, wind 0.01 tall at up angle -180 cycling with On and Off 0, cycling 0.01/0.01 with phase 1e12, and a wind of length, width and height 0. No NaN, no page errors.

## Found and fixed
- **Broken target halves stayed in the next layout.** A broken target's two halves are moved onto the scene itself so they can fall (`sbTargetBreak`), so `sbDispose` (which removes only the layout's own meshes) left them behind: loading a layout within three seconds of a break left both halves frozen in mid-air, visible, in the new layout, for good (later, invisible but never freed). Now `sbDispose` also removes the halves. Screenshots (a fresh layout with no target, 3.5 s after the reload): `sweep-reports/2026-12-08-gameplay-edges/before.jpg`, `after.jpg`. Test: `tests/sandbox/target_halves.py` (failed before: 2 halves left; passes after: 0).

## For Ricky (unchanged, in BACKLOG)
- Plates are only checked where she is each frame, not along her path: at Barrier speed (60 u/s) she ran straight over a smallest plate (radius 0.5) without pressing it, while larger ones pressed. Should small plates catch her at speed (`sbTrigTick`)?
- Wind strength and top speed have no upper limit in a layout: at 1e6 she was flung to Y 78,000-100,000 in two seconds (no NaN). Cap them, or leave it to the editor? (`sbBuild`, wind parse, about line 229.)

## Checked and explained (not bugs)
- A target with hitbox 100 placed over the start pushes her out and holds her at the start: she spawns inside it. Layout problem, not a game fault.
- A cycling wind with On and Off both 0 never blows (its period is held at 0.1 s with 0 s on). Reasonable.

## Tests
- New: `tests/sandbox/target_halves.py`.
- Runs: sandbox 24 pass (with the new test), levels 6 pass (every_way_in included), 0 flaky, 0 failing.
