# Nightly sweep: the test suite

Tag `tests`, branch `Nightly-tests`, one part of a test area per night (Parts, below): 18 parts, about a dozen tests or fewer each. Every night this sweep checks one part's tests for flaky, stale and unclear ones, makes slow ones faster with the same checks, and writes tests for features in that area with no test (at most the `edits:tests` dial of tests changed a night, below). It changes only tests, never the game. The shared rules are in `SWEEPS.md`: read it first, then this file (its "Take tonight's share" step: the state file's "Next part" in place of a slice). Together with CLAUDE.md they are the whole job.

Never change features, physics, tuning numbers, level content, looks or design: anything like that goes to Ricky (SWEEPS.md, For Ricky).

**Nightly cap: the `edits:tests` dial (SWEEPS.md, Dials).** Each test added, edited (a fix, an update, a rename, a speed-up) or deleted counts as one, up to the cap a night across steps 2 to 5, in this order: stale updates and flaky fixes, then missing tests, then unclear and slow ones. Work past the cap goes in the report only (not BACKLOG.md); the part comes round again in 18 nights. A regression is never touched, so it never counts.

## Parts
The order, 18 nights, then core 1/3 again: core 1/3, 2/3, 3/3; sandbox 1/3, 2/3, 3/3; characters 1/2, 2/2; mobs 1/1; ui 1/1; levels 1/1; path_editor 1/4 to 4/4; rig_editor 1/3 to 3/3. Part k/N of an area is the k-th of N even runs of its `tests/<area>/*.py` files sorted by name (new tests shift the edges a little; that's fine). Its names, comma-separated for `--only`:
```
ls tests/<area>/*.py | sort | awk -v k=<k> -v n=<N> '{f[NR]=$0} END{for(i=1;i<=NR;i++) if(int((i-1)*n/NR)+1==k){sub(/.*\//,"",f[i]); sub(/\.py$/,"",f[i]); printf "%s%s", (c++?",":""), f[i]} print ""}'
```
The state file holds `Next part: <area> k/N` (for example `Next part: sandbox 1/3`); an older `Next area: <area>` means that area's 1/N. Closing the night moves it to the next part in the order.

## The work
1. **Run the part.** `python3 tests/run_area.py <area> --only <the part's names>` (one test at a time, failures re-run twice). Keep its times for the report.
2. **Failing, flaky and stale tests**, by CLAUDE.md's Testing rules: run a failing one on the previous version's tag (`--prev <tag> --only <names>`).
   - Fails only on the current build: a regression. Leave the game and the test alone; it goes first in the report, the message and "For Ricky".
   - Flaky, or stale with no change of behaviour: one fix attempt (wait for the game state, rebuild its inputs). If that fails, delete it, add `- [ ] (CYYMMDD) tests: No test: <feature>` (the night's date) under "Nightly sweep suggestions" in BACKLOG.md ("For Ricky"), and list it in the report.
   - Stale because behaviour changed on purpose (HISTORY.md or the CHANGELOG says so; search them for the feature, don't read them whole): update the test to the new behaviour.
3. **Unclear tests** (a part that comes round again: reread only the tests added or changed since its last night, `git log --since` on its folder, and skip the rest): line 1 missing or not saying what it proves, a name that isn't a descriptive one- or two-word name (a GLOSSARY.md term is encouraged, not required), checks without a readable message, unexplained numbers, a plain sleep, writing outside /tmp, a print-only script outside `tests/tools/`. Fix them (`git mv` for a rename, and fix anything that names the old file: state files, docs, `run_area.py`'s lists).
4. **Slow tests** (the slowest few in the part, and any over 2 minutes): look for fixed waits, repeated page loads or builds that could be shared, more game time than the check needs. Speed one up only if every check still runs with the same values and thresholds; record before and after times (3 runs each). Never loosen, drop or merge away a check.
5. **Missing tests**: BACKLOG's `No test:` and `Missing test:` lines for this area, oldest first. Only on an area's last part (k = N), also list the area's features (its source files' section comments, the GLOSSARY.md terms for them) that no test in `tests/<area>/` covers. Write tests for as many as the night's cap leaves room for, BACKLOG.md entries for this area first (oldest first), each passing 3 runs out of 3; when one is written, delete its BACKLOG.md entry in the "For Ricky" commit. A missing test that would need a change to the game, or that can't pass 3 out of 3 in one attempt, is not written. The rest go to "For Ricky" as `Missing test: <feature>, what it would check`, skipping any already in BACKLOG.md.

After any change, run each test you changed 3 times (a combine: the new test; a deletion: nothing). Don't run the part or the area again: commit when those pass.

## Economy
Read the area for economy as much as for failures: each test's run time, and the tokens a night spends reading it, are a cost. Economy changes come after the slow ones in the nightly cap.
- **Combine**: two tests that check the same code and usually run together (the same area, the same setup) become one when that saves time (one boot, page load or build instead of two) and keeps every check, with the same values and thresholds. Record before and after times (3 runs each). A combine counts as one test changed.
- **Stale**: a test, fixture or helper nothing runs or names (grep the tests, the runner, the docs and the state files) is deleted (one test changed); one you are not sure of goes in the report.
- **Wording**: a check message, comment or first line that would say the same in fewer, plainer words gets them. Never change what a check checks.
- **Docs**: two docs that point back and forth for the same thing, or a doc line that would be simpler with the same result, are not edited here (docs other than the tests' own README belong to `main`): write each as a question for Ricky with a Rec (combine into which file, or the simpler text).

## The message
Name the sweep "the test suite", and give the area and part, the pass / flaky / failing counts before and after, and the total time before and after (and what economy saved).
