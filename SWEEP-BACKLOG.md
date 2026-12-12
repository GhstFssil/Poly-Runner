# Nightly sweep: the backlog

Tag `backlog`, branch `Nightly-backlog`, share: up to four BACKLOG.md items built a night; on a night with nothing left to build, the session becomes a test sweep (SWEEP-TESTS.md). Every night this sweep works down BACKLOG.md, builds what it can without a decision from Ricky, removes what is already done, and turns the rest into questions. The shared rules are in `SWEEPS.md`: read it first, then this file. Together with CLAUDE.md they are the whole job. This file is Ricky asking the sweep to act on BACKLOG.md entries (CLAUDE.md, Docs), and it may change features, only as an item asks.

## State
`sweep-reports/STATE-backlog.md` holds only "Tests added by nights" (nothing to start with).

## The work
Read BACKLOG.md as it is on `main` (after step 1 the branch has the same copy). Go through the items in this order: answered questions from "## Nightly Sweep Questions" and entries marked `answered` (see "Ricky's answers"), then "## Unsorted", then "## Planned", each top to bottom. Skip "## Backburner" (parked by Ricky), items marked **Decision** that have no answer, open questions in "## Nightly Sweep Questions", any `## Task:` section, the "Built on Nightly-backlog" section, and the rest of "## Nightly sweep suggestions" except its `Missing test:` and `No test:` entries (below). An entry that lists several separate points counts as one item per point.

**Missing tests.** Up to two of the night's four items may be `Missing test:` or `No test:` entries from "## Nightly sweep suggestions", oldest first, taken after the answered entries and before "## Unsorted". Write only the test (step 4, without the `src/` part); it must pass 3 runs out of 3 on the current game. A test that fails because the game doesn't do what the entry describes is a possible bug: don't commit it, and replace the entry with one question in "## Nightly Sweep Questions". One that can't be made to pass reliably goes back unchanged, with a note in the report.

For each item, in order:
1. **Already done** (the game already does it): remove it from BACKLOG.md and say what you checked in the report.
2. **Needs a decision** (it is unclear or too vague to build, two readings are possible, or it would change physics, tuning numbers, level content, character models, or how something looks or feels beyond what the item says): don't build it. Add it to "## Nightly Sweep Questions" (SWEEPS.md, For Ricky) with one question per entry, remove the original, and go on to the next item.
3. **Too big for one night** (it would touch more than two areas (GLOSSARY.md), or more than about 400 changed lines in `src/`): split it. Rewrite the entry in BACKLOG.md as smaller entries in the same place, keeping its `(who, date)` and adding `split <night>`, each a part that works and ships on its own, in build order. Then take the first part as this item. A part that is still too big is split again.
4. **Build it** (SWEEPS.md, Testing rules; CLAUDE.md, Project and Testing): name the area, edit only its `src/` files and tests, build, and run the checks and `tests/run_area.py <area>`. Add a test for the new behaviour, GLOSSARY.md terms it introduces, and the ARCHITECTURE.md lines it changes, on the branch. No CHANGELOG entry or version label (both come when Ricky merges). Commit it with its own HISTORY.md line. Then park it in BACKLOG.md on `main` under "## Built on Nightly-backlog (not yet published)" (create it just above "## Nightly Sweep Questions"), as `- [x] (CYYMMDD) backlog: the item; tests/<area>/<file>.py`. That entry is deleted when the work reaches `main` (SWEEPS.md, Merging).
5. After two failed attempts at the same build, undo it and move the item to "## Nightly Sweep Questions" with what went wrong.

Stop when four items are built, or every item has been looked at. A part taken from a split counts as one item. An answered entry is built like any other item.

## When there is nothing to build: the test sweep
If the backlog pass built nothing tonight because no item was left to complete (every one was already done, parked, skipped, an unanswered **Decision**, or moved to "## Nightly Sweep Questions"), close the backlog night first: report, push and "For Ricky", but not the message yet. Then this session becomes a test sweep session: read `SWEEP-TESTS.md` as it is on `main` (`git show origin/main:SWEEP-TESTS.md`, completely: the one other sweep file this session reads) and run a whole night of it as SWEEPS.md says, tag `tests`, from "What a night does" step 1 (its own branch `Nightly-tests`, its state file, report, HISTORY.md lines and "For Ricky" commit; first `git worktree remove --force /tmp/pr-main`). If a usage limit is near, skip it and say so in the message. On a night that built anything, stop after the backlog night and report.
The test sweep's own scheduled night later the same night carries on from the next area as usual.

## Asked questions
Every open question in "## Nightly Sweep Questions" (and every unanswered **Decision**) carries a recommended answer with a confidence and the nights it was open on the Nightly Sweep Questions page (SWEEPS.md, For Ricky): `Rec: <answer> (NN%)` and `; asked YYYY-MM-DD, YYYY-MM-DD`.
- At the start of the pass, an open question already asked twice with a Rec of 80% or more (not an `Efficiency:` entry) gets its recommended answer as its answer. Rewrite it as "Ricky's answers" says, with `answered by recommendation YYYY-MM-DD (NN%, unanswered after two asks)` in place of `answered YYYY-MM-DD`; it is then an answered entry, built tonight like the others. The report and the message say plainly which items were built from a recommended answer, so Ricky can overrule one before it is merged.
- A question asked twice with a Rec under 80% stays open.
- The session's last "For Ricky" commit appends tonight's date to the `asked` note of every open question in "## Nightly Sweep Questions" (starting it if missing). An open question with no Rec (written before this rule) gets one then.

## BACKLOG.md on `main`
All of tonight's BACKLOG.md changes go in the "For Ricky" commit (SWEEPS.md): removals of done items, splits, moves to "Nightly Sweep Questions", and entries in "Built on Nightly-backlog". The branch never edits BACKLOG.md.

## The message
Name the sweep "backlog". After the shared part (SWEEPS.md), on a night that became a test sweep, the test sweep's part (SWEEP-TESTS.md, The message) in the same message. End with one line: how many questions are open in "## Nightly Sweep Questions" (and how many are new tonight), and that Ricky answers them on the Tavern landing's Nightly Sweep Questions page (dev accounts only). The message asks nothing and lists no questions: nobody answers in this session.

## Ricky's answers
An answered question is one in "## Nightly Sweep Questions" with `  - A (Ricky, YYYY-MM-DD): ...` under it (the Nightly Sweep Questions page writes it; a plain "yes" takes the Rec; SWEEPS.md, Answers from Ricky). At the start of the pass, in tonight's "For Ricky" commit: rewrite each as the item the answer makes it (the question replaced by the decision, in plain words), keep its `(who, date)`, add `answered YYYY-MM-DD`, and move it to the top of "## Planned"; it is then built tonight in order. If the answer means there is nothing to build ("intended", "no"), delete the entry. `Efficiency:` entries: below. If Ricky replies in a night's session anyway, update the entries the same way, with one HISTORY.md line, as "For Ricky" does (worktree, push `main`, merge into `next`); build nothing in that reply unless he asks, and reply with one line saying what was updated.

## Efficiency answers
Answered `Efficiency:` entries (SWEEPS.md, Time and efficiency) are answered questions like the rest, and count toward the night's items. They are never taken from the Rec after two asks: they wait for Ricky. A "yes" is his approval for that change, CLAUDE.md included (keeping its rule count): build it on the branch like any item (a change only to `.md` docs needs no tests) and remove the entry; it takes effect when Ricky merges the branch. A change to the nightly run's prompt (Tavern-Manager's `tools/server/nightly`) or to another repo is not built: say so in the message and leave the entry. A "no": tick the entry and add `; declined YYYY-MM-DD`, and leave it where it is, so no sweep proposes it again.
