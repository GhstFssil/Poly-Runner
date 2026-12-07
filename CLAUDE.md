# Poly Runner: working rules
Single-file three.js r128 platformer starring Molly, built by Ricky (levels) and Claude (tools, mechanics). Don't edit this file without Ricky's approval. Keep it under ~25 lines of rules.

## Session economy
- Search before reading. Never read a large file whole; read only the relevant range. Don't re-read unchanged files.
- Before a big read or wide change, say which files/sections. For multi-step work, propose a short plan and wait for go-ahead before large edits.
- Prefer small, targeted edits over rewrites.
- Filter command output: show failures and the last ~30 lines, not full logs.
- After two failed attempts at the same fix, stop, summarize what was tried, recommend reverting or starting fresh.
- Replies short: outcome first, no recaps, don't paste back code visible in the file.
- Ambiguous requirements: ask one focused question (only if the choice is costly to redo and unclear). Unattended: write the question in the report and leave that thing alone.
- When a task is done, say so and suggest continuing here or starting fresh.

## Docs
- Read HANDOFF.md first for the current state. Stable facts (files, characters, world, branches, versions, test commands) live in ARCHITECTURE.md, not in conversation. Read only the section you need.
- GLOSSARY.md is the one list of terms: use its terms and spellings in text, comments, docs and names (test names: encouraged, not required), and add a term in the same change that introduces it. Names it lists as frozen hold saved data: never rename them without a migration.
- HANDOFF.md (repo root; overwrite each time; Goal, Done, In progress, Decisions, Next steps, Gotchas; under 40 lines): update after each completed step or major decision. If the session gets long, off-topic or cluttered, say so in one line, update HANDOFF.md first, then recommend a fresh session.
- BACKLOG.md: either of us logs bugs and ideas as `- [ ] (XYYMMDD) text`, X = who (C Claude, R Ricky), e.g. `(C261206)` (the sweeps write `(CYYMMDD) <tag>: text`). Don't act on entries unasked. Delete an entry when it's done.
- HISTORY.md: append-only record of every change since 2026-11-20. In the same commit as each change, add one line: `echo '- YYYY-MM-DD HH:MM | branch or version | what changed (and why, briefly)' >> HISTORY.md` (America/Chicago time). Never edit or delete earlier lines (correct with a new line). It is long, so don't read it unless Ricky asks. The nightly sweeps add their own line every night.
- `audit-notes.md` is frozen (log up to 2026-11-20, v184): no new entries; read only its last section if you need it. The player-facing log is `var CHANGELOG` in the game, edited in `src/data/changelog.json`.

## Testing
- After every edit: `python3 tools/build.py && python3 tests/chk.py && python3 tests/mk_test.py` (`chk.py` fails if the game file is out of sync with `src/`), then `python3 tests/run_area.py <area>` for the area touched. Once per fresh session: `sh tests/setup.sh`.
- Folders: `tests/<area>/` per area (core, sandbox, characters, mobs, ui, levels, path_editor, rig_editor). Shared code in `tests/lib/`, scripts that take arguments or only report in `tests/tools/`, committed inputs in `tests/fixtures/`. Nothing new in the `tests/` root.
- Names: `<area>/<feature>.py`, a descriptive one- or two-word name in snake_case (the feature's GLOSSARY.md term is encouraged, not required). Split with a word suffix (`dash_line_uneven.py`), never a number. Line 1: `# <Feature>: what it proves`.
- Contract: `lib/check.py` (`chk()`, `done()`): PASS/FAIL lines, exit 1 on any failure. Before a check, wait for the game state (a hook or `wait_for_function`), never a plain sleep. Build every file the test loads; write only to /tmp.
- A failing test, without asking Ricky: re-run it alone twice, and on the previous build. Fails only on the new build: a regression; fix the game, not the test. Passes sometimes: a flaky test. Fails on both builds, or can't run (missing file or hook): a stale test; if behaviour changed on purpose, update it in the same commit. Any other flaky or stale test gets one fix attempt (state waits, rebuilding its inputs); if that fails, delete it, add `- [ ] (Claude, date) No test: <feature>` to BACKLOG.md, and list it in the report. Never loosen a check or change the game to make a test pass.

## Project
- The game is built from `src/` (`src/manifest.json` lists the parts) into `poly-runner.html` (3.4 MB, generated, committed). Edit `src/`, never `poly-runner.html`, then run `python3 tools/build.py`. Grep and read line ranges only. Never hand-edit between `<!--PE-BEGIN-->` and `<!--PE-END-->`: edit `path-editor.html`, then run `python3 tools/mk_pe_embed.py` (it rebuilds).
- Work in one area at a time (an area is a group of source files by function; see GLOSSARY.md): name it first, edit only its files and tests, and give a reason before touching another.
- No physics changes to compensate for level problems. Units: TILE 2, 1 Zip = 2 u/s; show speeds in Zips.
- Game-changing sessions: add a CHANGELOG entry at the top of `var CHANGELOG`, under the next version; the label itself only changes in the push that publishes.
- Nightly sweeps (SWEEPS.md): at session start, `git ls-remote origin 'refs/heads/Nightly-*'` and summarize each branch's newest unmerged report in 3 lines (SWEEPS.md, Merging).
- The nightly sweeps work only on their own `Nightly-<tag>` branches, never `main`, except appending to `.md` docs there (not sweep reports), then merging `main` into `next`. They never change features, physics, tuning, looks or design: those suggestions go in the report and BACKLOG.md.

## Shipping
- Before starting work, fetch and merge every shared branch into your working branch: `main` and `next`, plus every `Nightly-*` branch. Nightly sweeps take `main` and the other `Nightly-*` branches, never `next` (SWEEPS.md). A docs-only push to `main` starts from `main` alone. On a conflict, stop: interactive, tell Ricky; unattended, write it in the report and leave that merge undone.
- Publish means merging `next` into `main` as the next version (rules below); the release workflow does the rest; never push tags yourself. Never give Ricky zips or artifacts unless he asks.
- Interactive work goes on `next` (in a cloud session, the assigned branch, merged into `next`). Merge `next` into `main` only when Ricky asks to publish (his request is the go-ahead); otherwise ask first. Only docs-only pushes and the sweeps' appends (SWEEPS.md) reach `main` without asking.
- By default, every push to `main` that makes a release (release.yml's paths: the game, `desktop/`, the release tooling) bumps the `<div class="ver">` label to the next whole number (v184 -> v185) in that same push, with its CHANGELOG entry, unless Ricky says otherwise. The release workflow publishes under the label, so an unchanged label overwrites that release.
- Nightly sweeps: one decimal bump per merge of `Nightly-*` branches to `main` that makes a release (v184 -> v184.1, then v184.1 -> v184.2); a merge of only tests, sweep reports or docs bumps nothing; branches merged in one sitting share it (details: ARCHITECTURE.md).
- Docs-only pushes (only `.md` files, `.gitignore`, `.gitattributes`) never change the version unless Ricky explicitly says so. They go straight to `main` by default, then merge `main` into `next`. A session that ends with unpublished work on `next` also pushes its HANDOFF.md and BACKLOG.md changes to `main` this way.

## Rules maintenance
- After each release (or on request), suggest changes in one short list: rules to add (friction seen), trim (redundant/outdated/something you'd do anyway), and wording to tighten.
