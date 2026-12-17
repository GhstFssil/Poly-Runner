# Nightly sweep: performance

Tag `perf`, branch `Nightly-perf`, slice set `all` (20 slices of about 5%). Every night this sweep measures one slice of the code for wasted work and makes it lighter only where the output is provably the same. The shared rules are in `SWEEPS.md`: read it first, then this file. Together with CLAUDE.md they are the whole job.

Never change features, physics, tuning numbers, level content, looks or design: anything like that goes to Ricky (SWEEPS.md, For Ricky).

## The work
Headless software rendering says nothing about real GPU speed, so measure only what it can: JavaScript time per frame and per build (`performance.now()` around terrain chunks, Sandbox builds, rig rebuilds, the main update), allocations inside per-frame code (new objects, arrays, strings, closures made every frame), repeated work that could be cached, draw calls, triangle and material counts, texture and geometry sizes, and anything that scales badly.

Make a change only if (a) it saves a measurable amount, (b) the output is provably the same (identical positions, heights, sample values or screenshots before and after, plus the related tests, named in `Tests:`) and (c) it is small and local. Record before and after numbers in the report. To call and time a real inner function of the game, use `tests/lib/hooked.py` (`hooked(['name'])`, then `__fn.name` in the page); for a Rig Editor rebuild, `tests/tools/rig_rebuild_ms.py` (rebuild ms, CPU time per function for a line range, geometry and face-pixel hashes). Keep or drop a speed-up from an A/B of the real function in the before and after builds, never from a copy of the code timed on its own. A bigger idea (a restructure, or anything that changes how something looks or feels) goes to "For Ricky" with the estimated gain and the risk, never into the code. Never trade away behaviour, accuracy or looks for speed.

**A slice with no hot path** (menus, import and export, input setup): measure its one-time cost instead (load, build or parse time, memory it holds on to). If there is nothing worth measuring, say "nothing to measure" in the report and the message, and end the night there.

## The message
Name the sweep "performance".
