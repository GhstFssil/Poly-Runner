# Gameplay edge cases, 2026-12-18 15:12, Nightly-gameplay-edges

Share: slice 1 (src/core: scene, pointer lock, state, spawn, input, loop; the start, the Level Intro, the clock, the camera and the main frame). Read all of it; no test or browser run (sweeps run none; the watcher does).

Found and fixed (1 of 3):
- The breath ran down during the Level Intro's countdown (loop.js called `breathTick(dt, ...)`; Molly and the clock wait for Go!, the breath did not). Now `sdt`. Test: tests/core/intro_breath.py (written, not run). Tests: core/intro_breath.py core/level_intro.py core/respawn_quiet.py

Looked at, left alone: the Spawn effect keeps fading while paused (looks only); pausing refills the breath (design). Nothing else wrong in the slice.

Left for Ricky: the open cave-slit question from earlier (already in BACKLOG, asked 2026-12-18). No new questions.

Efficiency: no change worth proposing.

Usage: weekly +0%, five-hour +3% (/12 = 0.3% of the week)
Counts: built 0, added 0, asked 0, resolved 0, own 1
