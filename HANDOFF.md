# Handoff
Last updated 2026-12-04 (shared-branch rule). Overwrite each time; keep under 40 lines. Change record: HISTORY.md (don't read unless asked).

## Goal
Test reorganisation (plan was a claude.ai project doc): done and released in v214 (test-only). Next: the Physics Engine (PHYSICS.md).

## Done (2026-12-04)
- Steps 2-8 of the plan. 125 tests in `tests/<area>/`, all on `lib/check.py`; reports in `tests/tools/`.
- Last rig_editor scripts: `reset_all`, `stat_limits`, `stage_times`, `save_to_game`, `save_to_game_broken`, `pasted_settings`, `barrier_preview`, `screen_widths`, `key_focus`; `rw1`/`rx3` -> `tools/rig_manifold.py`, `tools/rig_rebuild_times.py`. GLOSSARY: stage times.
- Sleeps swept: `check.py` has `ready`, `pe_ready`, `ticks` (game time, `__simT`), `frames`; the `Rig` harness settles after `click`/`typed`/`slide` and has `save()`, `close_editor()`, `reopen()` (ARCHITECTURE Run and test).
- Full `run_area.py all`: 121 pass, 4 flaky; each flaky one got its fix (wait for take-off, one frame, the door's start, the 3D View's "Rebuilt") and passed twice after.
- v214: label and CHANGELOG entry (Under the hood), merged to `main`.
- Nightly sweeps redesigned (on `main`, no bump, Ricky): SWEEPS.md + five SWEEP-*.md, `Nightly-<tag>` branches, `reslice.py` sets, CLAUDE.md bullets. Ricky sets up the five Code scheduled tasks (prompt template in SWEEPS.md).
- Docs consistency pass across the four repos (Ricky approved): CLAUDE.md Shipping wording (release-only bumps, docs-only list, no tags, end-of-session docs push, cloud-session branches), Claude's 2026-12-04 BACKLOG items moved to Unsorted.
- v214.1: Ricky merged all five Nightly-* pilot nights to `main` (one decimal); `main` merged into `next`. Core tests 17/17; two Path Editor 3D View tests flaky on v214 too (BACKLOG).

## In progress
- Nothing.

## Decisions
- (Ricky) Publish when the test work is done (this session).
- (Ricky) Every session first merges the shared branches (CLAUDE.md, Shipping): interactive takes `main`, `next` and all `Nightly-*`; sweeps take `main` and each other, never `next`. Replaces sweeps merging only `main`.
- (Ricky) Sweeps: one long-lived branch each; one decimal per merge; Rig Editor in gameplay edges; the tests sweep suggests missing tests, never changes the game.
- (Claude, unreviewed) Things the game times on the wall clock are waited on as states with a wall-clock limit: toxic hurt (1 s cooldown), gazer shots, Lock Heading cooldown, tip linger, Undo's 0.6 s join, the Path Editor's 0.6 s edit delay to the 3D View, desktop backup timer, the level map.
- (Claude, unreviewed) Checks tuned to wall-clock sleeps (game time ran slower) now wait for the state they check: first hit, take-off, wind-up, contact; `water_skim` keeps her at the asked speed; `brass_page` ledge 200 high; `joined_tunnels` stops past the second joint.
- (Claude, unreviewed) `save_to_game.py` skips Barrier mode (bug on v213 too, BACKLOG).

## Next steps
1. Ricky: the BACKLOG entries from today (Save to Game from Barrier mode; `stomp_and_damage_tiers` still sleeps; its "no stomp" check needs a sharper rule).
2. After the next scheduled night of each sweep: check it took in `main` and the other sweeps cleanly and its report and `main` append went as planned.
3. The Physics Engine phase 2 plan for Ricky.

## Gotchas
- One browser test at a time (about 2.3 GB each). `run_area.py all` takes about 80 min.
- `ticks()` only counts while playing; it says WAIT NOT RUNNING if called in a menu, the Rig Editor or the 3D View (game time stands still there): wait for a state instead.
- Swiftshader runs heavy scenes (caves, toxic bubbles) at a fraction of real time: game-time waits there take several times longer on the wall clock.
- Only sleeps left: timed input (`view3d.py` key holds, `undo.py` gaps) and `mobs/stomp_and_damage_tiers.py`.
