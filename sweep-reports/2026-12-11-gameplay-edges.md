# Nightly gameplay edge cases: 2026-12-11

**Share:** slice 8 of set `gameplay` (57 KB): `src/characters/comet.js` 104-195 (Comet's Hover / Fly / throw poses and stars, the aim marker, and `setBall`, Molly's Barrier on and off), `src/characters/brass.js` (Punch, Pyrarmor, Wall Climb, Brass's poses), `src/mobs/mobs.js` (minions, Big Minions, Roost Gazers and their lasers, knockback, Wind, touch rules).

**Setup:** branch `Nightly-gameplay-edges` from origin; merged `main`, `Nightly-backlog`, `Nightly-bugs`, `Nightly-perf` cleanly (`Nightly-path-editor-edges`, `Nightly-tests` already in). The container had no Python Playwright: installed `playwright==1.63.0` with pip (no browser download). Next three slices (9, 10, 11) are all near the average share.

## What was driven headless
- **Molly's Barrier with a non-default Collision Box Width** (Rig Editor stat set to 2, so her radius is 1): Barrier on, a stat change while in it, Barrier off. Found the fault below.
- **Brass punches a Roost Gazer to death** (idle Gazer 6 units up, Brass put at its height, a 2 s charged punch): it dies, its height drops back to the ground under it, so its pieces fall to the ground rather than resting in mid-air. No errors.
- **Brass holding a punch charge through pause** (Q held, Escape): the charge and the wind-up are cleared; letting go in the menu does nothing. Fine.
- **Read for limits:** Hover tiers with equal speeds (guarded), throw / punch timings at 0 (guarded by 0.01), punch charge max 0 (`Math.max(1, …)` for the lunge), Gazer laser with a long time step (sub-stepped by 0.5 units), Gazer firing at a point on its own eye (`|| 1`), knockback against walls (stopped), `mnCfg` clamps.

## Found and fixed
- **Leaving the Barrier set Molly's collision width to a fixed 0.5**, not her stats' width (Collision Box Width times her Overall scale), until something else re-applied her stats; and **a stat change while in the Barrier** (Rig Editor) shrank the Barrier's collision width from 1.6 to her stats' width. Cause: `setBall` wrote `PLAYER_RADIUS = on ? 1.6 : 0.5` itself, while `applyStats` knew nothing of the Barrier. Fix: `setBall` calls `applyStats()`, and `applyStats` sets 1.6 while the Barrier is on (the same pattern as Hover and Pyrarmor). With the default stats nothing changes (her width is 0.5 already).
  Test: `tests/characters/barrier_width.py` (passes now; fails on v217.1: "stat change in the Barrier keeps 1.6" got 1, "out of the Barrier" got 0.5).
- **Flaky test `characters/star_throw.py`** (failed once, passed on both re-runs): its first sample after letting go of E was taken before the game drew a frame, so the aim marker was still showing. One fix attempt: wait one drawn frame after the key-up before sampling. Passed 4 runs in a row.

Areas run after the fix: `characters` (14, star_throw flaky before its fix), `core` (36 pass), `levels --only every_way_in` (pass).

## For Ricky (also in BACKLOG.md on main)
- The Barrier's collision width is a fixed 1.6, while its look follows the Rig Editor's Barrier radius (1.76 by default). Should its collision follow the radius you set?

## Limits
None hit.
