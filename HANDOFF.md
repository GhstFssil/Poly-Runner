# Handoff

## Goal
Test reorganisation (Project doc `claude/test-reorg-plan.md`), then the Physics Engine (PHYSICS.md). v213 is published; all of this is on `next`, test-only.

## Done (2026-12-04, on `next`)
- Step 2: tests moved to `tests/<area>/`, `lib/` (game, rig, rig_visual), `tools/`, `fixtures/`, with feature names; every test imports `lib/` relatively and runs from any folder. Screenshots and rebake output go to /tmp. Deleted `tools/run.py` (its `run_inpage.js` and `__autorun` are gone) and the unused rebake outputs.
- Step 3: the "read" scripts are decided: 12 deleted (probes and one-off screenshot scripts), 11 to `tools/` (seam/joint sheets, weld report, slider fuzz, settings diff, level2_drive), 5 Path Editor ones are now named tests (inspector_fuzz, door_copy_paste, idle_round_trip, storage_full, stamp_ends_round_trip), `nf1b` -> `sandbox/toxic_hurts.py`. Still to decide: `rig_editor/rl1, rw1, rx1, rx3, rx7, rx9`.
- `lib/check.py`: `chk()`, `done()`, `page_errors()`, `chk_errors()` (exit 1 on any failure or no checks). `lib/build.py`: `HTML`, `PE_URL`, `PE_FILE` (env `POLY_HTML` / `POLY_PE`).
- `tests/run_area.py <area>|all [--only a,b] [--prev v213]`: serial, two re-runs of a failure, pass/flaky/failing summary; `--prev` builds a tag's game and Path Editor in /tmp. Checked on `mobs --only no_pits`.
- Step 4 partly: ~86 of 126 tests use check.py. Report-only scripts got real checks from what each one stated. Stale steps fixed on the way: `stats_in_zips`/`reset_stats` clicked the wrong slope toggle (`/slopes/` vs "Slopes") and `stats_in_zips` never closed the editor; `strafe_distance` looked for a renamed row.

## In progress
- Step 4: these 40 still print only: levels/sunset_hill_island; mobs/stomp_and_damage_tiers; path_editor/ cursor_ground_y fuzz inspector_smoke loop_import plates_and_targets save_and_open_file several_stamps strip_rotation view3d view3d_camera_readout view3d_picking hidden_layer_shadows mud_and_toxic_round_trip y_field; rig_editor/ comet_modes drift_preview broken_build_saved leg_twist pages reset_all rx8 (+ rl1 rw1 rx1 rx3 rx7 rx9 to decide); sandbox/ circular_decks plates_and_targets stamp_ends doors gradual_slopes oceana_toxic_bubbles toxic_hurts toxic_patch_perf toxic_patch_bubbles true_y; ui/show_coordinates. List them with `grep -L 'from check import' tests/*/*.py`.
- NOT yet run since conversion: every test converted this session except `mobs/no_pits`. Run `python3 tests/run_area.py all` first and fix any check I got wrong (the new checks encode what each script printed as its expectation, or its v213 output).

## Next steps
1. `sh tests/setup.sh`, then `python3 tests/run_area.py all` (long; one browser at a time). Fix my checks where they're wrong; real failures follow the CLAUDE.md Testing rules.
2. Finish step 4 for the 40 above (run each first to see its output, then add checks), and give `tools/rig_views_sheet.py` a line-1 header.
3. Step 7 docs: ARCHITECTURE.md "Run and test" (lines ~56-60 still mention `tests/fu/` and `aud_main.html`), SWEEP-BUGS/EDGES/PERF test maps -> folders, README.md line 9, GLOSSARY: add *flaky test*, *stale test*; update the `area` row.
4. Then the Physics Engine phase 2 plan for Ricky.

## Decisions
- (Claude, unreviewed) `core/power_line_and_slam` became `core/segs_counter.py` (its slam line duplicated `slam_stats`). `core/see_through.py` deleted (screenshot only; BACKLOG entry). Barrier at 10 Zips does 0 hearts to a Big Minion: the tier test encodes that.
- Earlier ones (Physics Engine, Relative Slope Check) unchanged: see PHYSICS.md and HISTORY.

## Gotchas
- One browser test at a time: each peaks at about 2.3 GB; two get OOM-killed.
- Tests run from any folder; `run_area.py` runs them from /tmp.
- `tools/rebake_model.py` now writes to /tmp/polyrun-work/rebake/ (no tracked files touched).
