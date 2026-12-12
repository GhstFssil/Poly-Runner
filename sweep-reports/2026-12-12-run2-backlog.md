# Nightly backlog sweep, 2026-12-12 run 2 (branch Nightly-backlog)

Run 2 of 2026-12-12 (Ricky's exception to one run a night). Run 1's backlog session was stopped at 01:29 (exit 143) and left no report of its own; its commits on the branch are filed under 2026-12-11-backlog-2.

## Setup
- Merged into Nightly-backlog: origin/main, Nightly-bugs, Nightly-gameplay-edges, Nightly-path-editor-edges, Nightly-tests (Nightly-perf was already in). No conflicts.

## The pass
Ricky answered all 13 questions in "Nightly Sweep Questions" on 2026-12-12. Moved as decisions to the top of "## Planned" (answered 2026-12-12), built top to bottom; four built tonight:
1. **Efficiency, test output to a log file** (SWEEPS.md, Testing rules): a new bullet in the test budget: runs write to a log file and are read with `tail` afterward, never piped into `tail`; a whole-area run is never under a time limit shorter than the area (split it instead). Docs only, no tests.
2. **Efficiency, one shared set-up for the core physics tests**: `tests/lib/phys.py` (`Phys`: start a level with Invulnerable on, `still`, `put`, `place`, `run`, `cfg`, `NOKEYS`). Twelve core tests use it now (fading_drive, friction_fades_on_slopes, overspeed_drag, uphill_floor, velocity_parts_wind, gravity_ramp, terminal_velocity, velocity_parts, dodecadash, jump_buffer, patches_as_forces, physics_same); `__setHd` / `__put` / `__yaw` / `__st` appear in one place for them. All 12 pass (physics_same matches its recorded run exactly). mud_grip and stick place her their own way and were left alone. ARCHITECTURE.md's tests line names `phys.py`.
3. **A minion touch that does no damage does nothing** (mobs, src/mobs/mobs.js touch rules): when Pyrarmor or Damage 0 rounds the touch to nothing, no hurt flash and no hit cooldown (as lasers and falls already do); it still pushes her out. New test tests/mobs/zero_touch.py (Damage 0: 3 hearts, no flash; Damage 1: one heart, a flash). Passed with pyrarmor_laser and stomp_and_damage_tiers.
4. **health.js comment without landing numbers** (ui): the top comment no longer gives the hard-landing heights (Ricky: a stat that can change). Comment only, no tests. The C261208 "hard landing tiers" Missing test entry lost its numbers too.

Not built tonight (at the top of "## Planned", in order): toxic ground clamp at 0; run_area.py names the failing test's file and line; Dash Line laid again only when she moves or turns (moving ground looked up only near the line); a tests/lib hooked-copy helper for timing; Escape acts as each screen's Back; hearts wrap after 4; stamp X and Z held to ±99999; SWEEPS.md writes `--only name,name`.
Deleted: the tests sweep's "skip the second whole-area run" question (Ricky: already done).

No answered-by-recommendation items (no open question had been asked twice). Suggestions: every entry was a Missing test / No test, none moved.

## Tests
mobs: zero_touch (failed first on the test's own set-up: three touches at Damage 1 used up her hearts and she came back full; it now stops at the first hit), pyrarmor_laser, stomp_and_damage_tiers pass. core: the 12 above pass (physics_same failed once on a name clash with its own `T` results, renamed `PH`).

## For Ricky
One new question: Efficiency, a shared hurt-flash counter in tests/lib (see BACKLOG).

## Time and efficiency
10 min, efficiency 82. Biggest waste: two test runs lost to test set-up mistakes (the respawn after three hits, the `T` name clash) and a debug script.
