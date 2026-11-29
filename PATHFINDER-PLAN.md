# Pathfinder: plan (on the backburner)
Status: sketched 2026-11-29, not started. Ricky decides when it starts. Nothing here changes the game until then.

## Goal
A Dev Mode tool that plays a level as fast as the character's stats and abilities allow: the true fastest run, or within a few seconds of it.
1. **Ranks:** find a level's real limit, so its rank times come from that and not from guessing or long practice.
2. **Shortcuts:** find unintended shortcuts (off the path, skipped Checkpoints, exploits) so Ricky can close them.

It can never prove a run is the fastest; it reports the fastest it found. Its credibility comes from beating Ricky's own best runs by a clear margin.

## The rule it lives by
The Pathfinder only presses the controls a player has (W/S, steer, jump, Sidestep, drift, abilities) through the same physics. It never moves her directly. No physics changes for its sake (CLAUDE.md): Phase 1 must leave her movement **identical**, which is checked against ghost runs recorded beforehand.

## What makes it hard (found 2026-11-29, v206)
- Her movement lives inline in `frame()` in `src/core/loop.js` (~420 lines) on shared globals (`speed`, `heading`, `vy`, `grounded`, `ballOn`, `wallOn`, timers, power, hearts). A search must copy her state and run thousands of futures faster than real time, which it can't do today.
- The step is variable (`dt` = frame time, capped at 0.05 s), so the same inputs don't give the same run twice.
- The choices are continuous (steering, timing) and momentum carries over. Speed can pass top speed (Dodecadash, Runner's Pose, slopes, Wind, platform momentum), and doors make the order of Plates, targets and minions matter.
- Good news: the `Math.random` calls found are visual only (streaks, bits, confetti, camera shake). Mob AI still has to be checked for determinism.
- `tests/run.py` refers to an `__autorun` helper in `tests/run_inpage.js`, which no longer exists. It is a seed for Phase 0 if it can be recovered from git history.

## Phases (area named first, one area at a time)
**Phase 0: ghost runs (core). About 1 session.**
Record a run's inputs per fixed tick and replay them. This is useful on its own (ghosts, bug repros), it is the validator for every later phase, and Ricky's best runs become the baseline the Pathfinder has to beat.

**Phase 1: deterministic physics step (core, characters). About 2-4 sessions; the risky one.**
- Pull her movement out of `frame()` into `simStep(state, input)`. `state` is one plain object holding everything that affects her movement (position, heading, speed, vy, grounded, Barrier, wall, drift, Runner's Pose, Dodecadash, power, hearts, mob/door/Plate/target state, clock). `input` is one tick's controls.
- The game calls it at a fixed rate (1/120 s, say) with an accumulator, and keeps drawing and the camera outside it.
- Done when the ghosts recorded in Phase 0 replay frame for frame the same, within tolerance, and every existing test passes.
- `groundH`, `collide`, `sbNear` and the rest have to work with no rendering, so the sim can run in a Web Worker or headless.

**Phase 2: the search (new area: tools, or a new `src/dev/`). About 3-6 sessions.**
- *Actions:* short macro actions held for a few ticks (steer offset in steps, W, brake, jump, drift, Sidestep, ability start/release), not raw keys.
- *Coarse route:* sample reachable spots across the whole layout, not just the path, link them with short sims, and run A* on time cost. Off-path corridors that win are shortcut candidates.
- *Fine search:* beam search / A* over sim states along the best few corridors. Merge near-duplicate states (position, speed and heading buckets). The heuristic is distance left ÷ the fastest speed she can reach (counting Dodecadash, not just top speed), so it never overestimates.
- *Polish:* nudge the best run's timings (random perturbation or CMA-ES) to squeeze out the last seconds.
- *Objectives:* the Goal, plus any door-linked Plates, targets and minions, kept as bits in the state.
- *Run time:* minutes to hours per level, run offline. Fine for a dev tool.

**Phase 3: Dev Mode panel (ui). About 1-2 sessions.**
Run it, or load its result, then show the best time and play it as a ghost. Draw the route in the world and highlight where it leaves the path or skips a Checkpoint. Suggest rank times from the best time (Ricky sets the margins).

## Scope and order
Molly first. Comet later: Hover and Fly make the search 3D and much bigger.

## Decisions for Ricky when it starts
- Where the search runs: a Web Worker in the game, or an offline tool (headless browser on the built game, so the physics is never duplicated). Recommended: the offline tool.
- Rank margins over the Pathfinder's time (for example S = best + N s).
