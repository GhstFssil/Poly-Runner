# Nightly sweep: bugs in the code

Tag `bugs`, branch `Nightly-bugs`, slice set `all` (20 slices of about 5%). Every night this sweep reads one slice of the code for bugs, proves each one with a test, and fixes only what is proven. The shared rules are in `SWEEPS.md`: read it first, then this file. Together with CLAUDE.md they are the whole job.

Never change features, physics, tuning numbers, level content, looks or design: anything like that goes to Ricky (SWEEPS.md, For Ricky).

## The work
Read the slice for wrong math or units, off-by-one, null or NaN paths, state that is not reset, swallowed errors, mismatches between the editor and the game, event handlers that leak, values that can leave their range, and code that disagrees with its own comment.

For each suspect, pin it down: write a small headless test (CLAUDE.md Testing: `tests/<area>/<feature>.py`) that should fail on the bug (you don't run it: SWEEPS.md, Testing rules), or show the exact input that goes wrong. Fix only a bug pinned down that way, with the smallest change, and keep the test; end the fix's commit with `Fixes-test: <the test>` (SWEEPS.md, The test watcher), which runs it before and after the fix: until both are in, the fix is unproven, and the report says so. Something that might be a bug but might be intended goes to "For Ricky", unchanged.

Every slice has code to read, so this sweep never skips one.

## The message
Name the sweep "bugs in the code".
