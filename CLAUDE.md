# Poly Runner: working rules
Single-file three.js r128 platformer starring Molly, built by Ricky (levels) and Claude (tools, mechanics). Don't edit this file without Ricky's approval. Keep it to 25 +/- 3 rules (22 to 28).

## Session economy
- Search before reading. Never read a large file whole; read only the relevant range. Don't re-read unchanged files.
- Before a big read or wide change, say which files/sections. For multi-step work, propose a short plan and wait for go-ahead before large edits.
- Prefer small, targeted edits over rewrites.
- Filter command output: show failures and the last ~30 lines, not full logs.
- After two failed attempts at the same fix, stop, summarize what was tried, recommend reverting or starting fresh.
- Replies short: outcome first, no recaps, don't paste back code visible in the file.
- Ambiguous requirements: ask one focused question (only if the choice is costly to redo and unclear). Unattended: write the question in the report and leave that thing alone.
- Before saying you can do something (a tool, schedule, permission or environment feature), check that it actually works here; if you can't check, say so.
- When a task is done, say so and suggest continuing here or starting fresh.

## Docs
- Read HANDOFF.md first for the current state. Stable facts (files, characters, world, branches, versions, test commands) live in ARCHITECTURE.md, not in conversation. Read only the section you need.
- GLOSSARY.md is the one list of terms: use its terms and spellings in text, comments, docs and names (test names: encouraged, not required), and add a term in the same change that introduces it. Names it lists as frozen hold saved data: never rename them without a migration.
- HANDOFF.md (repo root; overwrite each time; Goal, Done, In progress, Decisions, Next steps, Gotchas; under 40 lines): update after each completed step or major decision. Don't count BACKLOG.md entries in it (they go stale). Its "Last updated" line gives the Chicago date and time; a docs-only session updates it too. If the session gets long, off-topic or cluttered, say so in one line, update HANDOFF.md first, then recommend a fresh session.
- BACKLOG.md: either of us logs bugs and ideas as `- [ ] (XYYMMDD) text`, X = who (C Claude, R Ricky), e.g. `(C261206)` (the sweeps write `(CYYMMDD) <tag>: text`). Don't act on entries unasked. A question or decision for Ricky logged there gives a recommended answer and a confidence, `Rec: <answer> (NN%)`, in the entry and in the session. Delete an entry when it's done.
- HISTORY.md: append-only record of every change since 2026-11-20. In the same commit as each change, add one line: `echo '- YYYY-MM-DD HH:MM | branch or version | what changed (and why, briefly)' >> HISTORY.md` (America/Chicago time). Never edit or delete earlier lines (correct with a new line). It is long, so don't read it unless Ricky asks. The nightly sweeps add their own line every night. Older log: `audit-notes.md` (frozen at v184, 2026-11-20; read only its last section); the player-facing log is `var CHANGELOG`, edited in `src/data/changelog.json`.

## Testing
- After every edit: `python3 tools/build.py && python3 tests/chk.py && python3 tests/mk_test.py` (`chk.py` fails if the game file is out of sync with `src/`), then `python3 tests/run_area.py <area>` for the area touched. Once per fresh session: `sh tests/setup.sh`.
- Test layout, names (descriptive, one or two words, snake_case; GLOSSARY.md terms encouraged) and the check contract (`lib/check.py`) are in ARCHITECTURE.md, Run and test. Before a check, wait for the game state, never a plain sleep; write only to /tmp.
- A failing test, without asking Ricky: re-run it alone twice, and on the previous build. Fails only on the new build: a regression; fix the game, not the test. Passes sometimes: a flaky test. Fails on both builds, or can't run (missing file or hook): a stale test; if behaviour changed on purpose, update it in the same commit. Any other flaky or stale test gets one fix attempt (state waits, rebuilding its inputs); if that fails, delete it, add `- [ ] (CYYMMDD) No test: <feature>` to BACKLOG.md, and list it in the report. Never loosen a check or change the game to make a test pass.

## Project
- The game is built from `src/` (`src/manifest.json` lists the parts) into `poly-runner.html` (generated, committed). Edit `src/`, never `poly-runner.html`, then run `python3 tools/build.py`. Grep and read line ranges only. Never hand-edit between `<!--PE-BEGIN-->` and `<!--PE-END-->`: edit `path-editor.html`, then run `python3 tools/mk_pe_embed.py` (it rebuilds).
- Work in one area at a time (an area is a group of source files by function; see GLOSSARY.md): name it first, edit only its files and tests, and give a reason before touching another.
- No physics changes to compensate for level problems. Units: TILE 2, 1 Zip = 2 u/s; show speeds in Zips.
- Game-changing sessions: add a CHANGELOG entry at the top of `var CHANGELOG`, under the next version; the label itself only changes in the push that publishes.
- Nightly sweeps (SWEEPS.md): at session start, `git ls-remote origin 'refs/heads/Nightly-*'` and summarize each branch's newest unmerged report in 3 lines (SWEEPS.md, Merging). The sweeps work only on their own `Nightly-<tag>` branches, never `main` except the `.md` edits SWEEPS.md allows (not sweep reports), then merging `main` into `next`. What each sweep may change is in its own `SWEEP-*.md` file.

## Shipping
- Before starting work, fetch and merge every shared branch into your working branch: `main` and `next`, plus every `Nightly-*` branch. Nightly sweeps take `main` and the other `Nightly-*` branches, never `next` (SWEEPS.md). A docs-only push to `main` starts from `main` alone. On a conflict, stop: interactive, tell Ricky; unattended, write it in the report and leave that merge undone. Before each commit, check that no other session is working in this repo (Ricky, 2026-12-12): uncommitted working-copy changes you didn't make, new commits on your branch on `origin` since you started, or another nightly sweep running (`flock -n /srv/sweeps/.lock true` fails; the newest `.log` in `/srv/sweeps/logs` names its repo). If so: interactive, tell Ricky what you saw and wait for his go-ahead; unattended, say so in the report.
- Interactive work goes on `next` (in a cloud session, the assigned branch, merged into `next`). Publish only when Ricky says so or uses the Docs page's Publish button (on the Tavern landing; it merges, bumps and pushes by these rules itself) (his request is the go-ahead; otherwise ask first): merge `main` into `next`, bump the label if the push makes a release, then merge `next` into `main` (`--no-ff`, ARCHITECTURE.md, Branches and versions). The server's release hook does the rest; never push tags yourself. Only docs-only pushes and the sweeps' appends (SWEEPS.md) reach `main` without asking. Never give Ricky zips or artifacts unless he asks. Publishing runs no tests (Ricky, 2026-12-11): the session that changes files runs the relevant tests then; merging `next` or a nightly branch into `main` only merges, bumps and pushes.
- By default, every push to `main` that makes a release (the release hook's paths: the game, `desktop/`, the release tooling) bumps the `<div class="ver">` label to the next whole number (v184 -> v185) in that same push, with its CHANGELOG entry, unless Ricky says otherwise. The release hook publishes under the label, so an unchanged label rebuilds that release's files. Nightly-* merges bump one decimal instead and delete the BACKLOG.md entries parked under "Built on Nightly-backlog" (ARCHITECTURE.md, Branches and versions).
- Docs-only pushes (only `.md` files, `.gitignore`, `.gitattributes`) never change the version unless Ricky explicitly says so. They go straight to `main` by default, then merge `main` into `next`. A session that ends with unpublished work on `next` also pushes its HANDOFF.md and BACKLOG.md changes to `main` this way.

## Rules maintenance
- After each release (or on request), suggest changes in one short list: rules to add (friction seen), trim (redundant/outdated/something you'd do anyway), and wording to tighten.
