# Handoff

## Goal
v206 released (2026-11-29). Nothing in progress.

## Done (v206)
- UTF-8: `<meta charset="utf-8">` added to `src/ui/page-head.html` and `path-editor.html`. Newer Chromium/Electron (Ubuntu 26) read the undeclared pages as Windows-1252, which garbled every emoji and symbol.
- Comet, Star Throw charge: no hard stop. She coasts with her momentum, W gives no drive, Sidestep works, and friction rises to at least the slope's pull so a slope can't start her or speed her up (`chg` in `src/core/loop.js`). Test: `tests/fu/comet3.py`.
- Platform momentum (`B.carry` in `sbTick`, `src/sandbox/sandbox.js`): leaving a moving platform in the air adds its velocity to hers, as a vector sum like Wind, plus its vertical speed into vy. It only applies after she has stood on the platform. Doors excluded. Test: `tests/fu/platmom1.py`.
- Mob hearts round to the nearest half (least 0.5), both in the game (`src/mobs/mobs.js`) and on the Mobs page. A Rig Editor clamp rule's 4th field is now a rounding step (1: whole numbers, .5: halves). Mob damage is still whole hearts. Test: `tests/fu/mnhalf.py`.

## Decisions
- Star Throw: no drive while charging (Ricky), Sidestep allowed (Ricky).
- Platform momentum is steerable in the air like any other momentum.

- Pathfinder: planned and put on the backburner (Ricky, 2026-11-29). Plan in `PATHFINDER-PLAN.md`, entry in BACKLOG.md.

## Next steps
- None queued. Open question: should mob damage to Molly also go in halves?

## Gotchas
- Read `tests/chk.py` output in full. Its swallowed-code check caught a `//` comment placed mid-line that had disabled `c.dmg` rounding (fixed before release).
- `__hd()` only reads her heading. Set it with `__st({heading})`.
- Testing a slope from a standstill: face her downhill. Facing straight uphill the fall line has nothing to turn her by, so she stays put.
- Sandbox `roll` builds up along a piece. For a steady grade, use `dy`.
