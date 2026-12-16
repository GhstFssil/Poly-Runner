# Sweep dials

The numbers the nightly sweeps work to (SWEEPS.md, Dials). Ricky sets them on the Tavern landing's Sweeps/Trends page, Dials tab (dev accounts), which saves this file on `main`. Editing it by hand works too: keep each line's form, `` - `name`: value: what it sets ``, with a whole number (`any` for an edits dial: no cap).

- `backlog`: 8: BACKLOG.md items a backlog night builds, at most
- `efficiency`: 0: efficiency improvements each sweep proposes a night, at most
- `questions`: 1: questions for Ricky each sweep writes a night, about (a guide, not a limit)
- `edits:bugs`: 2: fixes the bugs sweep makes a night, at most
- `edits:perf`: 2: changes the performance sweep makes a night, at most
- `edits:gameplay-edges`: any: fixes the gameplay edges sweep makes a night, at most
- `edits:path-editor-edges`: any: changes the Editor edges & etc. sweep makes a night, at most
- `edits:tests`: 3: tests the test sweep changes a night, at most
