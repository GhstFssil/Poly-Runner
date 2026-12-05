# Nightly sweep: gameplay edge cases, 2026-12-05

**Share:** slice 2 of set `gameplay` (59 KB, 7.3%): `src/level1/level1.js` (the old Grass Canyon terrain that Grass Canyon's `level1` ground samples: valley, plateau, mounds, second valley, cave, doorway, mud ramp and field), `src/level1/trees.js` (stamped trees, Sunset Hill trees, trunk collision), `src/level1/props.js` (signs, toxic bubbles, Segs). Also read where the loop calls them (`src/core/loop.js`: Seg pickup sweep, respawns, the sub-stepped movement) and `landFall`, `physAir`, `addSegs`.

**Setup oddities:** all of `main`, `Nightly-bugs` and `Nightly-perf` merged cleanly (`Nightly-path-editor-edges` and `Nightly-tests` were already in). The test scripts still hard-code `/home/claude/poly-runner` (already in BACKLOG): linked that path to this clone; installed Python Playwright 1.63.0. The bugs sweep covered the same files tonight (slice 2 of `all`); its tree fix was merged in before I started.

## What I drove (headless)
- **Grass Canyon, standing at each part of the old terrain:** start, mid-valley, both wall feet, all three checkpoints, the second valley's notch, the cave mouth, the chamber and its rim, the door, the mud ramp (foot and top), the field step, the lake, the sign, the plateau Seg, the plateau's west edge. Everywhere she stands exactly on the ground (y = ground height), no NaN, no page errors. Teleports outside the world (the cave's rock, 20,000 out) send her back to the start, as they should. Close-ups: `sweep-reports/2026-12-05-gameplay-edges/sheet.jpg` (cave mouth, chamber from the tunnel, door, mud ramp, field step, valley wall foot): no gaps, holes, floating or sunk objects.
- **2,000 trees stacked on one spot:** builds within the per-colour cap, no errors; standing in the stack she is pushed out cleanly; running into it at 60 Zips costs a heart and stops her (the normal crash).
- **A tree on the spawn point:** she is pushed 1.4 out and stands normally.
- **1,000 Segs in a line, run through at 60 and 10 Zips:** all picked up; the counter stops at 999 (`SEGS_MAX`, by design). About 520 are built at a time, the rest appear as she moves on.
- **Falling onto a Seg:** fall speed is capped at 50 Zips (the Barrier's slam at 60), at most 6 units a frame against a 9-unit pickup window, so a fall cannot skip one.
- **Running at top speed into trunks:** movement is sub-stepped every 0.4 units, so no tunnelling.

## Found and fixed
- **A respawn swept up Segs.** Each frame the loop picks up every Seg on the straight line from where she was at the start of the frame to where she is at the end. When she loses all her hearts (or her breath) mid-frame she respawns inside that frame, so the "line" ran from where she died back to the spawn, and every Seg along it near the spawn was picked up at once, right after the level had reset them. Seen: 10 Segs on the path, she dies 500 units down it, respawns at the start with SEGS 10 and those Segs gone. Fix (`src/core/loop.js`, the out-of-hearts lines): after a respawn the line starts again at the spawn. Time running out was not affected (it respawns before the line is started). Test `tests/core/seg_respawn.py`: fails on v214.1 (10 Segs picked up), passes now.

## Tests
`core` (with the new test), `sandbox`, `levels` (includes `every_way_in`): all pass. The new test was flaky in its first form (it waited 20 s for a long fall under load); now it falls 300 instead of 900 and waits on her position for up to 90 s: 3 lone runs and a `run_area` run pass, and it still fails on v214.1.

## For Ricky
Nothing new tonight.

## Limits
None hit. Next three nights (slices 3, 4, 5: 8.4%, 6.6%, 8.2%): none over 1.4 times the average (6.7%).
