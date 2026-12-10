# Nightly sweep: the backlog

Tag `backlog`, branch `Nightly-backlog`, share: up to four BACKLOG.md items built a night. Every night this sweep works down BACKLOG.md, builds what it can without a decision from Ricky, removes what is already done, and turns the rest into questions. The shared rules are in `SWEEPS.md`: read it first, then this file. Together with CLAUDE.md they are the whole job. This file is Ricky asking the sweep to act on BACKLOG.md entries (CLAUDE.md, Docs), and it may change features, only as an item asks.

## State
`sweep-reports/STATE-backlog.md` holds only "Tests added by nights" (nothing to start with).

## The work
Read BACKLOG.md as it is on `main` (after step 1 the branch has the same copy). Go through the items in this order: entries marked `answered` (see "Ricky's answers"), then "## Unsorted", then "## Planned", each top to bottom. Skip "## Backburner" (parked by Ricky), items marked **Decision** that have no answer, any `## Task:` section, the "Built on Nightly-backlog" section, and the rest of "## Nightly sweep suggestions" except its `Missing test:` and `No test:` entries (below). An entry that lists several separate points counts as one item per point.

**Missing tests.** Up to two of the night's four items may be `Missing test:` or `No test:` entries from "## Nightly sweep suggestions", oldest first, taken after the answered entries and before "## Unsorted". Write only the test (step 4, without the `src/` part); it must pass 3 runs out of 3 on the current game. A test that fails because the game doesn't do what the entry describes is a possible bug: don't commit it, and replace the entry with one question in "## Nightly sweep suggestions". One that can't be made to pass reliably goes back unchanged, with a note in the report.

For each item, in order:
1. **Already done** (the game already does it): remove it from BACKLOG.md and say what you checked in the report.
2. **Needs a decision** (it is unclear or too vague to build, two readings are possible, or it would change physics, tuning numbers, level content, character models, or how something looks or feels beyond what the item says): don't build it. Add it to "## Nightly sweep suggestions" (SWEEPS.md, For Ricky) with one question per entry, remove the original, and go on to the next item.
3. **Too big for one night** (it would touch more than two areas (GLOSSARY.md), or more than about 400 changed lines in `src/`): split it. Rewrite the entry in BACKLOG.md as smaller entries in the same place, keeping its `(who, date)` and adding `split <night>`, each a part that works and ships on its own, in build order. Then take the first part as this item. A part that is still too big is split again.
4. **Build it** (SWEEPS.md, Testing rules; CLAUDE.md, Project and Testing): name the area, edit only its `src/` files and tests, build, and run the checks and `tests/run_area.py <area>`. Add a test for the new behaviour, GLOSSARY.md terms it introduces, and the ARCHITECTURE.md lines it changes, on the branch. No CHANGELOG entry or version label (both come when Ricky merges). Commit it with its own HISTORY.md line. Then park it in BACKLOG.md on `main` under "## Built on Nightly-backlog (not yet published)" (create it just above "## Nightly sweep suggestions"), as `- [x] (CYYMMDD) backlog: the item; tests/<area>/<file>.py`. That entry is deleted when the work reaches `main` (SWEEPS.md, Merging).
5. After two failed attempts at the same build, undo it and move the item to "## Nightly sweep suggestions" with what went wrong.

Stop when four items are built, or every item has been looked at. A part taken from a split counts as one item. An answered entry is built like any other item.

## BACKLOG.md on `main`
All of tonight's BACKLOG.md changes go in the "For Ricky" commit (SWEEPS.md): removals of done items, splits, moves to suggestions, and entries in "Built on Nightly-backlog". The branch never edits BACKLOG.md.

## The message
Name the sweep "backlog". After the shared part (SWEEPS.md), end with ten open questions from "## Nightly sweep suggestions" (all of them if fewer), numbered, oldest first, each with the item it unblocks, and ask Ricky to answer by number in this session. These questions are the one exception to "never ask": the run is over. If there are no open questions, say so.

## Ricky's answers
Only answers given in the night's own session, after the message. Update each entry in BACKLOG.md on `main` directly: rewrite it as the item his answer makes it (the question replaced by the decision, in plain words), keep its `(who, date)`, add `answered YYYY-MM-DD`, and move it to the top of "## Planned". If the answer means there is nothing to build ("intended", "no"), delete the entry. Commit with one HISTORY.md line, the same way as "For Ricky" (worktree, push `main`, merge into `next`). Build nothing in that reply unless he asks. Reply with one line saying what was updated.
