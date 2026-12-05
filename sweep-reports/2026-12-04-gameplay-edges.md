# Nightly sweep: gameplay edge cases, 2026-12-04

**Share:** slice 1 of set `gameplay` (63 KB, 7.9%): `src/core/start.html`, `scene.js`, `pointer-lock.js`, `state.js`, `spawn.js`, `input.js`, `loop.js`: the renderer, the state, spawning and respawning, keys and mouse, and the main frame loop (clock, movement, collisions, camera).

**Setup oddities:** first night (no `Nightly-gameplay-edges` branch yet: made from `main`). `tests/setup.sh`, `tests/chk.py`, `tests/mk_test.py`, `tools/mk_pe_embed.py` and `tools/mk_electron.py` hard-code `/home/claude/poly-runner`; this clone was at `/home/user/Poly-Runner`, so I linked the old path to it. The Python Playwright package was missing; installed `playwright==1.63.0` (matches the pre-installed browser).

## What I drove (Level 1, headless, through a scratch copy of the test build with an eval hook)
- The five-minute clock running out from the start: she goes back to the start with 5:00, 3 hearts, no errors.
- The clock running out after a checkpoint: see "For Ricky" 1.
- A 1.5 s main-thread stall while running at ~60 Zips: the time step is clamped (0.05 s), she moves on normally, no tunnelling, no NaN.
- Huge mouse moves (1e6 to 1e9 px): pitch stays clamped (-1.3..1.2), the camera stays finite; yaw just grows (harmless, steering wraps it).
- Mouse-wheel zoom past both ends: clamped at 4 and 20.
- Respawn during: the spawn effect (twice in 0.1 s: materials restored afterwards), a Dodecadash charge, Free Look, a Drift at speed: each state is cleared (Free Look off, drift lets go, no lean left over, hearts full).
- Pause with W held, release while paused, resume: no stuck key; the clock stands still while paused.
- Focus loss while charging a punch or star: pointer lock drops, the game pauses and the charge is cancelled (`brass.js` 57), so nothing stays held.
- Camera at its limits (pitch lowest and highest, zoom 4 and 20): `sweep-reports/2026-12-04-gameplay-edges/camera_edges.jpg`. Nothing broken: from below, the ground is not drawn (the camera is allowed under it, as the code says).
- `every_way_in` passes; no page errors in any run.

## Found and fixed
Nothing clearly broken; no code changed, so no test added.

## For Ricky (also in BACKLOG.md)
1. **Checkpoint clock trap.** Reaching a checkpoint with little time left stores that clock reading (`sandbox.js` 1534, `cpTime[cg.n] = timeLeft`), and every respawn there restores it (`spawn.js` 60). If time then runs out, "time's up" sends her back to the same checkpoint with the same few seconds, again and again (seen: checkpoint 1 stored at 0.4 s, she respawned every 0.4 s, clock stuck at 0:01). The only way out is the menu. Should time running out from a checkpoint go back to the start, or give a minimum time?
2. **Respawn messages never show.** `spawnAt` gets a message ("Time's up. Back to checkpoint 2!", "Out of breath. Back to the start!") but never uses it, and nothing shows the toast any more (`spawn.js` 57, `loop.js` 22, `spawn.js` 79). Intended (messages dropped) or lost? If dropped, the unused argument could go.

## Limits
None hit.
