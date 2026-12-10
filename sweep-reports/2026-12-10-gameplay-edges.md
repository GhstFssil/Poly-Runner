# Nightly gameplay edge cases: 2026-12-10

**Share:** slice 7 of set `gameplay` (56 KB): `src/characters/molly.js` (Movement Details tables, the Barrier's build, Molly's model loading and saving, character switching), `molly-update.js` (her animation mix), `molly-moves.js` (Strafe, Sidestep), `lock-heading.js`, `strafe-streaks.js`, `comet.js` 1-103 (Star Throw, Hover, Fly).

**Setup:** branch `Nightly-gameplay-edges` taken from origin; merged `main`, `Nightly-backlog`, `Nightly-bugs`, `Nightly-perf` cleanly (`Nightly-path-editor-edges`, `Nightly-tests` already in). The container had no Python Playwright: installed `playwright==1.63.0` with pip to match the pre-installed Chromium (no browser download).

## What was driven headless
- **Strafe (Q/E) and Sidestep (mouse buttons)** against a tree, the face of a 5-unit ledge, and off the side of a platform 15 units up (layout: one straight path, a tree, a ledge, a platform). Strafe stops 1.5 units from the trunk and 2.5 / 2.75 units from the ledge faces (the 0.25-unit sub-steps); repeated presses stay put. Sidestep held 3 s stops at the same places. Off the platform she steps out, falls 15 units, lands with all three hearts. No sinking, no NaN, no errors.
- **Comet: switching character mid-throw.** Charging a star (E held), switching to Molly, letting go, and back to Comet leaves her in the wind-up pose with a star in her hand until the next throw (the throw's phase is not cleared while another character is played). **Not changed:** the only way to switch in play is Character Select, which is a menu; a frame there resets the wind-up first, so a player cannot reach this. Only the test hook `__setChar` can. A star mid-swing when switching is simply dropped.
- **Comet: Power running out in Fly at 50+ Zips.** Hover ends in the air, she goes into the Faceplant (leaving Hover faster than 40 Zips, as designed), lands, skids to a stop, the Faceplant ends, hearts untouched.
- **After a Faceplant with W still held**, she stays still: the Faceplant clears the held keys, and only a fresh keydown (or the keyboard's auto-repeat) sets W again. With auto-repeat (a real keyboard, W the last key pressed) she runs on; if another key was pressed after W, auto-repeat has moved to that key and she waits for W to be pressed again. Left for Ricky (below).
- **Read for limits:** Comet's Rig Editor ranges (star speed and range at least 5, so no star hangs forever), Hover tiers with equal thresholds (no divide by zero), star charge max 0 (goes at once), throw timings at 0 (guarded by 0.01), Molly's Jump clip time on a walk-off (no launch speed: held at the apex frame, no NaN), `mollyHold` (never past the clip end).

## Found and fixed
Nothing clearly broken; no code changed, no test added.

## For Ricky (also in BACKLOG.md on main)
- After a Faceplant, a W (or A/S/D) still held does not count until it is pressed again (or the keyboard auto-repeats it). Should a key held through the skid carry on when she gets up? `src/core/loop.js` "helpless while she skids" clears `keys`; `src/core/input.js` ignores those keys while `fpOn`.

## Limits
None hit.
