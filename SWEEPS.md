# Nightly sweeps: shared rules

Six sweeps each take a small, fixed share of the work every night, unattended, and stay on their own branch. Each scheduled session reads this file and its own sweep file, as cloned from `main`, before switching branches (a branch may carry older copies: ignore them). It reads no other sweep file, except where its sweep file says so (a backlog night with nothing to build reads `SWEEP-TESTS.md`).

| Sweep | Tag | Branch | Its file | Each night |
|---|---|---|---|---|
| Bugs in the code | `bugs` | `Nightly-bugs` | `SWEEP-BUGS.md` | one slice of set `all` (20) |
| Performance | `perf` | `Nightly-perf` | `SWEEP-PERF.md` | one slice of set `all` (20) |
| Gameplay edge cases | `gameplay-edges` | `Nightly-gameplay-edges` | `SWEEP-GAMEPLAY-EDGES.md` | one slice of set `gameplay` (15) |
| Editor edge cases & etc. | `path-editor-edges` | `Nightly-path-editor-edges` | `SWEEP-PATH-EDITOR-EDGES.md` | one of 8 slices: set `path_editor` (5), then `desktop/` and `site/`, `tools/`, `src/data/` |
| The test suite | `tests` | `Nightly-tests` | `SWEEP-TESTS.md` | one part of a test area (18), at most the `edits:tests` dial of tests changed |
| The backlog | `backlog` | `Nightly-backlog` | `SWEEP-BACKLOG.md` | up to the `backlog` dial of BACKLOG.md items built; nothing to build: a test sweep night too |

## Dials
`SWEEP-DIALS.md` holds the night's numbers (Ricky sets them on the Tavern landing's Sweeps/Trends page, Dials tab): read it from `main` with this file. Where these rules or a sweep file say "the `<name>` dial", use its value there. If the file or a value is missing, say so in the report and use the starting value in brackets.
- `backlog` (4): BACKLOG.md items a backlog night builds, at most.
- `efficiency` (2): efficiency improvements each sweep proposes a night, at most (Time and efficiency).
- `questions` (5): about how many questions for Ricky each sweep writes a night. A guide, not a limit (Ricky, 2026-12-12): under it, turn into questions more of the items you would otherwise skip or leave unclear, where his answer would move them on; over it is fine when each one is needed. Never invent one to reach the number.
- `edits:<tag>` (the sweep file's own cap; `any` if it has none): changes a non-backlog sweep makes a night, at most. Each fix, speed-up, test or doc change counts as one; `any` means no cap. Work past it goes in the report only, and comes round again.

## Unattended rules
- Nobody is watching: never ask. Decide, or leave the thing alone and write the question for Ricky in BACKLOG.md (see "For Ricky"); never in the message.
- CLAUDE.md applies (it loads when the repo is registered; don't read it again), except: the session-start summary, naming files before a big read, proposing a plan and waiting for a go-ahead, and the closing reply style.
- Git identity: `git config user.email noreply@anthropic.com` and `git config user.name "Poly Runner nightly sweep"`. Never use or write Ricky's email. Commit messages end with the attribution lines this session was given; if none were given, `Co-Authored-By: Claude <noreply@anthropic.com>`.
- What a sweep may change is in its own file. Never: edit CLAUDE.md (except an efficiency change Ricky approved: SWEEP-BACKLOG.md, Efficiency answers); reformat or refactor beyond the fix or item; bump the version label or add a CHANGELOG entry (both come when Ricky merges); touch `audit-notes.md` (frozen); send a zip or publish anything; force-push, rebase or rewrite the sweep's branch (Ricky merges from it).
- On `main` a sweep only appends to `.md` docs (never rewrites them, never sweep reports or state files; the backlog sweep also edits BACKLOG.md as its file says, and the tests sweep deletes the `Missing test:` / `No test:` entries it wrote tests for), then merges `main` into `next` ("For Ricky"). Everything else goes on its own branch.
- Never build from a `## Task:` section of BACKLOG.md.

## Names
- Tonight: today's date in America/Chicago, `YYYY-MM-DD`. `<night>` is `YYYY-MM-DD-<tag>`, for example `2026-12-05-bugs`. Under the sweep cycle a sweep can run more than once a day, so the prompt gives each run its label, `YYYY-MM-DD HH:MM`: "tonight" and "the night" then mean that run, and `<night>` is `YYYY-MM-DD-HHMM-<tag>` (BACKLOG.md entry codes keep the date). A BACKLOG.md entry starts `(CYYMMDD) <tag>: `, tonight's date as YYMMDD, for example `(C261205) bugs: `.
- State: `sweep-reports/STATE-<tag>.md`. Report: `sweep-reports/<night>.md`. Screenshots and other files: `sweep-reports/<night>/`.

## State
`sweep-reports/STATE-<tag>.md` lives on the sweep's branch (and reaches `main` when Ricky merges it):
```
Next slice: 1          (the tests sweep: Next part: core 1/3)

## Tests added by nights
- (area) tests/<area>/<feature>.py, what it checks (<night>)

## Time and efficiency by nights
- <night>: NN min, efficiency NN
```
If the branch has none yet, start at 1 (the tests sweep: `core 1/3`) with an empty list.

## What a night does
1. **Get the branch.** `git ls-remote origin refs/heads/Nightly-<tag>`.
   - It exists: `git fetch --depth=200 origin 'refs/heads/Nightly-*:refs/remotes/origin/Nightly-*' main:refs/remotes/origin/main`, then `git switch -c Nightly-<tag> origin/Nightly-<tag>`.
   - It doesn't exist (the first night): fetch as above, then `git switch -c Nightly-<tag> origin/main`.
   - Set the git identity (above), then take in the shared branches (CLAUDE.md, Shipping): `origin/main`, then every other `origin/Nightly-*`, never `next`. For each one, if `git merge-base --is-ancestor <it> HEAD` fails, `git merge --no-ff -m "Merge <it> into Nightly-<tag>" <it>` (message ends with the attribution lines). If git says the histories are unrelated or finds no merge base, fetch both again with `--depth=1000` and retry once. If a merge conflicts, `git merge --abort`, carry on without that one, and say so at the top of the report and the message. Never resolve a conflict.
   Then `sh tests/setup.sh`.
2. **Take tonight's share.** Read the state file. Code sweeps: `python3 tools/reslice.py --set <set>` (it prints the table and writes nothing) and take the row numbered "Next slice" (Editor edge cases & etc.: rows 6 to 8 are in its own file). If a row in the next three nights (after the last comes 1) is over 1.4 times the set's average share, mention it in the message. The tests sweep takes "Next part" (SWEEP-TESTS.md, Parts). The backlog sweep's share is in its own file (its state file has no "Next slice" to move on).
3. **Read it.** Read all of the slice's code. A slice is a starting point, not a fence: if it leans on code elsewhere (a helper, a shared value), read that too.
4. **Do the work** in the sweep's own file, with the testing rules below.
5. **Close the night.** In the state file, move "Next slice" on by one (after the last comes 1; the tests sweep: the next part) and add any test you wrote. Write the report and tonight's HISTORY.md line (below). Commit, then push: `git -c push.negotiate=true push -u origin Nightly-<tag>`. Then "For Ricky", then the message.
6. **If a usage limit stops you**, write the step you reached in the report, still move the state file on (so the next night starts on the next share, and the report says this one was cut short), and push whatever is safe.

## Your own entries first
Every sweep but the backlog sweep (Ricky, 2026-12-14); the test sweep night a backlog night turns into counts as a `tests` sweep. This is Ricky asking the sweep to act on these BACKLOG.md entries.
- **Tag everything.** Every question and entry you add to a BACKLOG.md names your sweep type (your tag) right after the date code: `- [ ] (CYYMMDD) <tag>: ...`. A split or rewritten entry keeps its tag.
- **Search first.** Before looking for or doing any work of your own (tonight's share included), search BACKLOG.md on `main` (in every repo you write to) for the entries you added or that are assigned to you; Ricky or a session assigns one with the same tag, e.g. `(R261214) <tag>: ...`: `git show origin/main:BACKLOG.md | grep -nE '\([CR][0-9]{6}[^)]*\) <tag>:'`.
- **Complete them**, oldest first, then go on to the night's own work: every one that needs no decision, and every question with an answer under it (the answer is what to do). Leave open questions, entries parked or marked `Needs a session`, ticked `[x]` entries, those under a parked, future or Watch section or dated later than tonight, and any that needs a file your sweep file or "Unattended rules" keep you from changing (add `  - Left for backlog (YYYY-MM-DD): why` under it, and say so in the report; the backlog sweep takes it). An answer of no: tick the entry, add `; declined YYYY-MM-DD` and leave it, unless your sweep file says otherwise.
- **Limits.** Each one completed counts toward your `edits:<tag>` dial, under the same testing rules as your other changes.
- **Closing them** (in the commit on `main` that carries your BACKLOG.md changes): already done: remove it and say what you checked. Built on your branch: move it to "## Built on Nightly-backlog (not yet published)" (create it just above "## Nightly Sweep Questions") as `- [x] (CYYMMDD) <tag>: the item; on Nightly-<tag>`, deleted when that branch reaches `main`. Made straight on `main` (a no-branch sweep): remove it.

## Testing rules
- **Test budget** (Ricky, 2026-12-12). Testing is most of a night's usage, so a sweep runs only as much as proves its change. This overrides CLAUDE.md's Testing and every other rule here that asks for more. The tests sweep is exempt: its own file decides.
  - Only the tests that cover the change: the test files (or test names) that exercise the code you changed, plus any test you wrote. No whole areas, no whole suite, no runs "to be safe". A slow test runs only when the change touches what it checks.
  - One run per change: re-run a test only after changing the code or the test. Several fixes in one night: test them together once where you can.
  - A failing test that doesn't cover your change: don't re-run it, don't run it on the previous build, don't debug it. Note it in the report for the tests sweep. Before checking any failure, read tonight's earlier sweep messages (`/srv/sweeps/logs/<tonight>-*.md`): a failure one of them already found on the previous build isn't checked again.
  - A failing test that covers your change: re-run it alone once; only if it fails again, run it on the previous build (below).
  - No long waits: every test command runs under `timeout 240`, with the tool's own timeout raised to 250 seconds (so it stays in the foreground and needs no background wait loop); split a longer run into pieces (a single test that can't be split gets its own command). A wait over 5 minutes drops the session's cache, and its whole context is paid for again.
  - Waiting on a test run in the background: wait on its output file, or on its process ID (`$!`, then `while kill -0 <pid>; do sleep 5; done`), never on `pgrep -f`: a `pgrep -f` pattern also matches the wait loop's own command, so the loop never ends and keeps the session open.
  - No code changed (only `.md` files, or nothing): no tests.
  - Output to a log file: a test run writes its output to a file (`python3 -u tests/run_area.py <area> --only <names> > /tmp/<area>.log 2>&1`, then `tail` the file), never through a pipe into `tail` (a run that is cut off then shows nothing). A whole-area run (the tests sweep) is never under a time limit shorter than the area: split it instead.
- After every edit: `python3 tools/rebuild.py` (the Path Editor embed, the build, `chk.py` and the test copy; prints only failures; without it the tests run on the old game). Then only the tests that cover the change (`python3 tests/run_area.py <area> --only name,name`, comma-separated), and `python3 tests/run_area.py levels --only every_way_in` only after a change to level code or `tools/`.
- Which test areas go with which code: core and characters (Molly, Comet, Brass, stats) -> `core`, `characters`; level1, level2, sandbox -> `sandbox`, `levels`; the Path Editor (`path-editor.html`, `path-editor-host.js`) -> `path_editor` (`fuzz.py` runs last: several minutes); the Rig Editor -> `rig_editor`; mobs -> `mobs`; ui and `desktop/` -> `ui`; `tools/` -> the whole build plus `levels --only every_way_in`; `src/data/` is never changed by a sweep. Plus any test in the state file's "Tests added by nights" that covers the changed code.
- A failing test follows CLAUDE.md's Testing rules, cut down by the test budget above. The previous build is the newest release tag older than the branch's label (`git ls-remote --tags origin 'v*'`); the clone is shallow, so fetch it first: `git fetch --depth=1 origin tag <tag>`, then `run_area.py <area> --prev <tag> --only <names>`.
- A new test follows CLAUDE.md's Testing rules (folder, name, line 1, `lib/check.py`, waits, /tmp). One browser test at a time. Run it alone (`python3 tests/<area>/<name>.py`) until it works before putting it in a `run_area.py` command, which re-runs a failure twice.
- Commit only when all of those pass. If a fix makes anything worse, undo it. After two failed attempts at the same fix, undo it and write it up in the report.

## HISTORY.md
Every night, one line, appended (never read, edit or delete earlier lines): `echo '- YYYY-MM-DD HH:MM | Nightly-<tag> | <tag>: slice N (or area, or items); what you fixed, or "nothing found"; report sweep-reports/<night>.md; NN min, efficiency NN' >> HISTORY.md` (America/Chicago time). Commit it with the report on the branch, and add the same line (with its minutes and efficiency) in the "For Ricky" commit on `main`.

## For Ricky
Anything that might be a bug but might be intended, or needs a decision (design, tuning, bigger ideas), is not changed. Write each one in the report, and append it to BACKLOG.md on `main`, under "## Nightly Sweep Questions" (create it just above "## Nightly sweep suggestions" if missing), as one line: `- [ ] (CYYMMDD) <tag>: the question, in plain words; Rec: <answer> (NN%); where in the code`. That section is what the Tavern landing's Nightly Sweep Questions page (dev accounts only) shows, one card per open entry with a field for Ricky's answer ("Answers from Ricky"): keep each entry to its one line (plus any answer lines under it). A missing test is not a question: append it under "## Nightly sweep suggestions" as `- [ ] (CYYMMDD) <tag>: Missing test: <feature>, what it would check; where in the code`. Every question, wherever a sweep writes it (BACKLOG.md, the report), gives the answer you recommend and how sure you are of it, 0 to 100%: `Rec: <answer> (NN%)`. A backlog session also notes on the entry each night it was open (`; asked YYYY-MM-DD`; SWEEP-BACKLOG.md, Asked questions). Don't repeat an item that is already there, or one already a task under "## Planned" or "## Built on Nightly-backlog". If another doc on `main` needs a note, append it the same way, in the same commit. Then merge `main` into `next`. Do it in a separate worktree so the branch is untouched:
```
git fetch --depth=200 origin main:refs/remotes/origin/main next:refs/remotes/origin/next
git worktree add --detach /tmp/pr-main origin/main
(append to /tmp/pr-main/BACKLOG.md, those two sections only (the backlog sweep: as its file says), any other .md note, and one HISTORY.md line with `>>`)
git -C /tmp/pr-main commit -am "Nightly <night>: notes for Ricky"      (message ends with the attribution lines)
git -C /tmp/pr-main -c push.negotiate=true push origin HEAD:main
M=$(git -C /tmp/pr-main rev-parse HEAD)
git -C /tmp/pr-main checkout --detach origin/next
git -C /tmp/pr-main merge --no-ff -m "Merge main into next (nightly <night>)" $M      (message ends with the attribution lines)
git -C /tmp/pr-main -c push.negotiate=true push origin HEAD:next
```
If nothing needs appending, skip the BACKLOG part but still push the HISTORY line. If the push to `main` is refused because `main` moved (another sweep may have just pushed), fetch again, redo the append on the new `main` and retry once; if it still fails, say so in the message (the items are in the report either way). If the merge into `next` conflicts or fails, `git -C /tmp/pr-main merge --abort`, leave `next` alone and say so in the message; never resolve a conflict on `next`.

## Answers from Ricky
Ricky answers on the Tavern landing's Nightly Sweep Questions page (dev accounts only), which writes `  - A (Ricky, YYYY-MM-DD): the answer` under the question in BACKLOG.md on `main`; a plain "yes" takes the Rec. The sweep whose type the entry carries acts on the answer (Your own entries first; the backlog sweep: SWEEP-BACKLOG.md). An answered `docs:` entry (the docs benchmark's) whose change touches only `.md` files is not the backlog sweep's: the docs benchmark applies it on its next run (Tavern-Manager's SWEEP-DOCS.md, Ricky's answers); the backlog sweep builds the other answered `docs:` entries. An answered question no sweep can carry out (it changes another repo, the server or its installed files, or the nightly run's prompt, Tavern-Manager's `tools/server/nightly`) gets one line under its answer, `  - Needs a session (YYYY-MM-DD): why, in a few words`, and stays where it is: the Nightly Sweep Questions page marks it and counts it at the top, and Ricky does it in a session he starts. Sweeps leave an entry with that line alone (Ricky, 2026-12-13). No session asks for them. The backlog sweep turns each answered question into an open task and moves it from the questions section to the task list (SWEEP-BACKLOG.md, Ricky's answers).

## Time and efficiency
- **Start.** Right after reading this file and the sweep file, run `echo "${SWEEP_START:-$(date +%s)}" > /tmp/sweep-start-<tag>` (the nightly run sets `SWEEP_START` as it starts the session). A backlog night that becomes a test sweep night keeps the backlog's file and start.
- **How long.** `echo $(( ($(date +%s) - $(cat /tmp/sweep-start-<tag>)) / 60 ))` minutes: worked out when the report is written (the report, the state file and the HISTORY.md lines give it) and again just before the message (the message gives that one).
- **Efficiency score**, 1 to 100: how much of the night's work (reads, commands, test runs, waits) went into its result. Points off for a file or range read twice, a read larger than it needed, a command or test re-run with nothing changed, a failed attempt, a long wait, and a step these docs asked for that gave nothing tonight. 90 or more: almost nothing wasted. Give it with one line on the biggest waste. The state file keeps one line a night under "## Time and efficiency by nights": `- <night>: NN min, efficiency NN`.
- **Improvements**, up to the `efficiency` dial a night (Dials): the changes that would most cut that waste on later nights, in the sweep file or this one, CLAUDE.md, another doc, or the files the sweep checks (a slow test, a file too long to search). Each is a question in BACKLOG.md on `main` ("For Ricky"): `- [ ] (CYYMMDD) <tag>: Efficiency: the change, short; Q: make it?; Rec: yes (NN%); the file and section`. Never one already in "## Nightly Sweep Questions" (open or declined), "## Planned" or "## Built on Nightly-backlog". None worth making: say so in the report.

## The report and the message
- The report (`sweep-reports/<night>.md`): the share and what it covers, what you looked at, what you found and fixed with its test, numbers and screenshots where they apply, what you left for Ricky, any limit you hit, and any setup oddity (a merge of `main` that was skipped, a clone that was already there).
- The message: your final message, and the same text through SendUserMessage if this session has it. Plain language for Ricky, no code or jargon, about 15 lines at most: which sweep, the date and branch, tonight's share (and what part of the game it covers), what you found, what you fixed (one line each), what you left for him and why (and that it is in BACKLOG), anything you could not finish, and any oversized share coming in the next three nights, then how long the night took, its efficiency score with the biggest waste, and the improvements it proposed ("Time and efficiency"). It asks Ricky nothing. If you found nothing, say so plainly.
- **Usage** (Ricky, 2026-12-15): the report and the message each give both readings of what this session has used so far, on the line before Counts: the weekly limit's rise, and the five-hour window's rise with that divided by 12 (its share of the week). Print the line with this, using this run's own `.log` in `/srv/sweeps/logs/` (reading it and the script is allowed), and copy it exactly:
  ```
  python3 -B - /srv/sweeps/logs/<this run's log>.log <<'EOF'
  import importlib.util, math, sys
  s = importlib.util.spec_from_file_location('s', '/srv/www/tavern-manager/tools/sweep-stats.py'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
  w, f = m.week_readings(sys.argv[1]), m.week_readings(sys.argv[1], 'five_hour')
  c = getattr(m, 'run_credits', None) and m.run_credits(sys.argv[1])
  if c: print("Usage: on credits; the cost is added at the top of this run's log message when it ends")
  elif w and f: print('Usage: weekly +%d%%, five-hour +%d%% (/12 = %.1f%% of the week)' % (m.rise(w), m.rise(f), math.ceil(m.rise(f) * 10 / m.FIVE_HOUR_PER_WEEK - 1e-9) / 10))
  else: print('Usage: no reading in the session')
  EOF
  ```
- **Counts** (Ricky, 2026-12-12; the docs benchmark reads them for the Trends page): the report and the message each end with one line, exactly `Counts: built N, added N, asked N, resolved N, own N` (0 where none). built: BACKLOG.md items built tonight (a part of a split counts as one). added: new BACKLOG.md entries that are not questions (a split adds its parts minus the entry it replaced). asked: new questions for Ricky in BACKLOG.md. resolved: entries closed with neither a build nor Ricky's answer: already done, a duplicate or out of date (the report says why), or a question the sweep settled itself and never added (a Rec taken as the answer after two asks is built, so it counts under built). own: changes made on the sweep's own that were never a BACKLOG.md entry (a test added or fixed, a speed-up, a doc fix), one per change the report lists.

## Merging (Ricky, or a session he asks)
- A branch collects nights. Interactive sessions merge every `Nightly-*` branch into their working branch at the start (and so into `next`, shipping with the next whole version); Ricky may also merge them straight to `main` (one decimal). The sweep carries on on the same branch, taking in `main` and the other `Nightly-*` branches at the start of each night.
- What a branch holds that `next` doesn't (new since the last interactive session): `git log --oneline origin/next..origin/Nightly-<tag>`; its unmerged reports: `git diff --name-only --diff-filter=A origin/next...origin/Nightly-<tag> -- sweep-reports/`.
- The version: one decimal per merge to `main` (ARCHITECTURE.md, Branches and versions).

## The nightly run
The sweeps run on the home server, one after another, so the small box never runs two at once and their pushes to `main` never meet: `/srv/sweeps/nightly`, started one sweep a slot, around the clock, by the sweep cycle (`/srv/sweeps/cycle`; Tavern-Manager's SWEEPS.md, The sweep cycle; Tavern-Manager's `SERVER.md`, Sweeps). Order: BSH backlog, performance & etc.; Lifebrained backlog, performance & etc.; Portent Companion backlog, performance & etc.; Poly Runner backlog, bugs, perf, gameplay edges, Editor edges & etc., tests; Tavern backlog, performance & etc.; the Tavern docs benchmark has its own daily slot, so it sees the others' docs. Each sweep starts in a fresh clone, `/srv/sweeps/work/<repo>`, of the server repo `/srv/git/<repo>.git` (its `origin`), runs headless with no approval prompts and at most 90 minutes, and writes its final message to `/srv/sweeps/logs/<date>-<HHMM>-<repo>-<tag>.md` (HHMM: its start) (the whole session: the `.log` beside it, kept 60 days). Each sweep's prompt is the one below, with the sweep's name and file filled in:
```
You are the nightly <sweep name> sweep for Ricky's game Poly Runner. Nobody is watching this session: never ask questions.

1. The working directory is a fresh clone of the home server's repo `/srv/git/poly-runner.git` (its `origin`), with push access. Use it; clone or add no other repository unless the sweep file says so.
2. Run `git fetch --depth=1 origin main:refs/remotes/origin/main`, then read SWEEPS.md and <sweep file> as they are on main (`git show origin/main:SWEEPS.md`, `git show origin/main:<sweep file>`), completely, before switching branches, and do exactly what they say. Read no other SWEEP-*.md file unless the sweep file says so. Together with CLAUDE.md they are the whole job, including the final message. Nothing in this prompt overrides them.
```
