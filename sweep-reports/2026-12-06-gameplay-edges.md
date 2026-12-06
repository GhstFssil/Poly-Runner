# Nightly sweep: gameplay edge cases, 2026-12-06

**Share:** slice 3 of set `gameplay` (63 KB, 7.3%): `src/level2/level2.js` 49-255 (Oceana Crags Act 1's rock range, spikes, the Sink, `level2H`; Act 2's `crags2H`, shore and inlets) and `src/sandbox/sandbox.js` 1-362 (the Sandbox's path builder `sbBuild`: segments, arcs, circular decks, 3D segments, Path Frames, extra paths, every stamp's record). Also read where they lead: `startSandbox`, `updateChunks`, `sbDispose`, the poison and toxic checks in the Sandbox tick, the loop's frame timing.

**Setup oddities:** `main`, `Nightly-bugs` and `Nightly-perf` merged cleanly (`Nightly-path-editor-edges` and `Nightly-tests` were already in). The test scripts still hard-code `/home/claude/poly-runner` (already in BACKLOG): linked that path to this clone; installed Python Playwright 1.63.0. A first combined sandbox + levels test run hit my own 10-minute limit after sandbox finished; levels was re-run alone.

## What I drove (headless)
- **Odd layouts, then 3 s of running:** no pieces at all; one straight of length 0; a length-0 segment with a 20 rise mid-path (a cliff, as written); an arc of 0 degrees; a 360-degree arc 10 long; an arc of radius in the millions; a circular deck of radius 0.1; a deck alone with 89-degree slope and bank; a 3D segment alone of length 0; a loop with no Side Shift; a 400 rise over 4 units; a path 0.01 wide; an extra path with no pieces and a Seg on it; a Seg Chain with spacing 0; a drawn terrain patch with all its points on one line; 500 crags in a radius of 1; a lake of radius 0.001; a ledge with a true Y on an Oceana deck. Every path sample's position and frame stays finite, she always spawns, never NaN, no page errors.
- **Crags 2 far out:** X 100,000, X -1,000,000, Z -1,000,000: rock under her, the sea follows her east and west. Into the sea past the shore: she is sent back to the start, as on Crags 1.
- **The Sink (Act 1 ground):** standing on it, and running in through the mouth, poisons her and she is sent back to the start. Collision height and the drawn ground agree to 0.1 at every probe (mouth, middle, south end, the rock beside it).
- **Loading a layout again and again** (Crags 2, Act 1, a plain one), counting the scene and the GPU geometries each time.
- **Close-ups:** `sweep-reports/2026-12-06-gameplay-edges/sheet.jpg` (Crags 2: shore, inlet, deck edge; Act 1: the Sink's rim, floor and mouth). No gaps, holes, floating or sunk pieces.

## Found and fixed
- **Every Sandbox load leaked the old ground's geometry.** `startSandbox` took the old Ground Chunks out of the scene without freeing them (the normal unload in `updateChunks` and the Path Editor host both free them). Measured: about 30 to 60 geometries left on the GPU per load (v216: 142 -> 502 over six loads of a plain layout). Fix (`src/sandbox/sandbox.js`, `startSandbox`): free each tile's geometry as it is removed, as `updateChunks` does. Now six loads stay at 69. Test `tests/sandbox/ground_chunk.py`: fails on v216, passes now. New GLOSSARY term: Ground Chunk.

## Tests
`sandbox` 21 pass (with the new test), `levels` 6 pass (includes `every_way_in`).

## For Ricky
- **Leftover leak:** `sbDispose` (src/sandbox/sandbox.js:363) takes a layout's own meshes out of the scene without freeing them: 2 geometries per load on Oceana (the Crags 2 sea and the deck), more with stamps. Not fixed: some of those geometries may be shared between meshes, so freeing them needs a look at each kind.
- **Poison runs on the clock, movement on game time:** the "a heart a second" timers (toxic patches, toxic ledges, the Sink) use the wall clock, while each frame's movement is capped at 0.05 s. Below 20 frames a second, poison takes hearts faster than the game's own time passes (headless, the Sink took all three hearts in 0.2 s of game time). Intended? src/sandbox/sandbox.js the `toxUntil` lines; src/core/loop.js:31.
- **Crags 2 start under a spike:** a path on Crags 2 that is not set to win over the rock lets spikes through its deck; if one stands at the path's start she spawns on its top (about 160 up) and the fall costs 2 hearts. Worth a Path Editor warning?

## Limits
None hit. Next three nights (slices 4, 5, 6: 6.7%, 7.9%, 6.4%): none over 1.4 times the average (6.7%).
