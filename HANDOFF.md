# Handoff
Last updated 2026-12-19 09:39 (version 218.21 published with the Publish button).

## Goal
Physics Engine done (v216). Now: Ricky's physics bug reports from play.

## Done
- v218.8 (published 2026-12-13 10:10 with the Publish button): `next` and four `Nightly-*` branches merged. Latest publish (Publish button): 2026-12-19 09:39, version 218.21 (next, Nightly-backlog, Nightly-bugs, Nightly-gameplay-edges, Nightly-path-editor-edges, Nightly-tests).
- v218.5 (published 2026-12-12 with the Publish button): `next` and five `Nightly-*` branches merged. v218.1 (published 2026-12-11): the six `Nightly-*` branches merged. 2026-12-14 (Ricky): every sweep but the backlog tags its BACKLOG.md entries and completes its own and assigned ones first (SWEEPS.md, Your own entries first). 2026-12-16 (Ricky): when the backlog sweep has no unassigned or own entry to build, it takes the other sweeps' tasks before turning to tests (SWEEP-BACKLOG.md).
- Plans (docs, Ricky asked, 2026-12-11): SURFACE-UNITE-PLAN.md (every path a slab on Surface Run, the height map terrain only; fixes the 3D-wall pillar) and PROGRESSION-PLAN.md (one character per level, locks, best rank, high score, bonus goals, Dev Mode switches). Their phases, the auto-slab and their questions (with Recs) are in BACKLOG Planned; nothing is built.
- Sweeps write missing tests (Ricky asked, 2026-12-09; suggestions were piling up, 32 of 60 were missing tests): the tests sweep writes them for its area, at most 3 tests added/edited/deleted a night (SWEEP-TESTS.md); the backlog sweep may spend 2 of its 4 items on `Missing test:` / `No test:` entries (SWEEP-BACKLOG.md). Watch whether the suggestions count drops.
- v218 (published 2026-12-08, Tavern server A6): Tavern Account sign-in on the main and pause menus (`src/ui/tavern-account.js`, vendored supabase-js as inert text), pointed at the Tavern project (BSH's Supabase project, publishable key); `tests/ui/tavern_account.py` checks the shipped setting and blank/mocked copies.
- Backlog sweep (SWEEP-BACKLOG.md, Ricky asked): up to four items a night (was two), ten questions (was five); split only past two areas or ~400 `src/` lines (was one, ~200). An item that grows mid-build runs to the end (Ricky: fine).
- v217.1 (published 2026-12-08): all six `Nightly-*` branches merged (target push-out, Path Editor fixes, Ground Chunks, faster lookups, tests). Full suite: 160 pass, 3 flaky (doors, pyrarmor, barrier_damage_tiers). `ui/update_button` fixed for decimal labels.
- Physics Engine phases 2 to 7 (v216, published).
- v217 (published): Physics Panel Copy Settings (`physCopy`, `physSettingsText`, test `ui/copy_settings`); in the air gravity cancels an upward push before Terminal Velocity holds her fall (`physAir`; `core/terminal_velocity` updated). ui 9 pass; core 32 pass, `gravity_ramp` flaky once (ran beside a crashed browser), passes alone twice. BACKLOG: Rise field for 3D segments (Ricky's idea).
- 2026-12-06/07 docs (Ricky approved, docs benchmark): BACKLOG uses `(XYYMMDD)`; CLAUDE.md trimmed (testing details to ARCHITECTURE.md), publish wording shared with the other repos; test names need not be GLOSSARY terms.

## In progress
- Ricky's bug reports (BACKLOG): the "launch" to Y 2000 is a teleport: a height-map segment above a 3D wall makes a solid pillar, and leaving the wall lifts her to its top (workaround: Slab Thickness).

## Decisions
- Ricky (2026-12-13): items that need a session are parked until Friday 2026-12-18 (Tavern-Manager's BACKLOG.md, Parked).
- Ricky (2026-12-11): a backlog night with nothing left to build becomes a test sweep night (`SWEEP-TESTS.md`). Every question for Ricky in BACKLOG.md gives `Rec: <answer> (NN%)`; the backlog sweep notes each date it asks one, and after two asks a Rec of 80%+ is taken as the answer and built. The Path Editor sweep is now "Editor edge cases & etc." (same tag and branch): 3 more slices for `desktop/` and `site/`, `tools/`, `src/data/`. Test sweeps read for economy (combine tests, stale files, simpler wording). Ricky (2026-12-11): every sweep reports its run time and a 1-100 efficiency score and proposes one or two efficiency changes as BACKLOG questions; sweeps ask nothing in the session: questions go to BACKLOG.md "## Nightly Sweep Questions", answered on the Tavern landing's Nightly Sweep Questions page (SWEEPS.md, Time and efficiency; Answers from Ricky). Ricky (2026-12-11): branch sweeps' HISTORY.md lines give their minutes and efficiency too; the docs benchmark scores every sweep's efficiency (minutes, own score, what it did) in DOCS-SCORECARD.md, Sweep efficiency, with each sweep's average and trend.
- (Ricky) A character's move number is a stat; a stamp or sandbox trait is a built-in dial.
- (Claude) Copy Settings counts a stat as changed against what the character ships with (`SHIPPED`), a built-in dial against its default.
- (Claude) Engine Calls only assign; the Velocity Parts settle lazily at the next step.
- (Ricky, 2026-12-08) PROJECT-TASKS.md and the task lock removed in all four repos: scheduled sessions can't get the repos attached, so chained phase sessions don't work.

## Next steps
1. Ricky: answer the One Surface and Progression questions in BACKLOG (One Surface Q1 decides the auto-slab for the pillar).

## Gotchas
- One browser test at a time (about 2.3 GB each). `run_area.py all` takes about 80 min.
- Physics Recorder exports (`frames`: t, y, speed, the parts, keys, x, z) find jumps fast: look for a frame-to-frame y change.
- Rig() takes `storage={'runnerRig2': json}` to load someone's saved stats into a test browser.
- Move stats in molly.js, comet.js and lock-heading.js are declared without values (`rigRead()` runs `applyStats` first).
- `physics_same.py --record` only when a movement change is meant. `physLive()` settles the parts before reading.
- The Path Editor's `seg3d` and the game's `sb3dSeg` must stay alike (`path_editor/loop_preset.py`).
