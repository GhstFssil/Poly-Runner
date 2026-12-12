# Nightly gameplay edge cases: 2026-12-12

**Share:** slice 9 of set `gameplay`: the UI. `src/ui/page-head.html`, `page-body.html` (HUD and menu markup and styles), `health.js` (hearts, breath bubbles, hurt flash), `speedometer.js` (dial and Dodecadash charge bar), `dash-line.js`, `rig-editor-host.js`, `menu.js`, `menu-wiring.js` (menu screens, Settings, Saves, Update button).

**Setup:** merged `origin/main`, `Nightly-backlog`, `Nightly-bugs`, `Nightly-perf` cleanly; `Nightly-path-editor-edges` and `Nightly-tests` were already in. `SWEEP_START` was not set, so the clock started when the sweep files were read.

## What was driven, headless
A scratch copy of the test game (`/tmp/polyrun-work/t/probe.html`) with one extra hook to reach game internals; scripts in `/tmp/probe/`.
- **Speedometer:** 0, a tiny negative, 1e-9, 79.95, 80, 200 and 1,000,000 Zips: the needle and fill clamp at both ends, the readout shows the true number. A negative speed would read "-0.0", but speed is never negative in play.
- **Hearts:** Hearts stat 1, 8 and 12 (the code allows 12, the dial 8), each with a half heart: the right count, one cracked half heart, a correct label for screen readers.
- **Breath:** a 55-second frame pops one bubble per frame, never several at once, and resets cleanly.
- **Pause mid-move:** pausing during a Dodecadash charge hides the Dash Line and the charge bar and cancels the charge; on resume she stays put. Pausing with Runner's Pose ready cancels it as well (no launch on resume).
- **Menus:** Settings opened from pause stays see-through and Escape goes back to pause; Fog Distance at 30%, 100% and below its minimum clamps to 30%; a saved Fog value stored as text is ignored (the default is used).
- **Escape on every screen:** Map, Level Map, Dev Mode, Checkpoints, Controls, Settings and Levels go back. Characters, Changelog, Dev Tools, Saves, Physics and Pick a Character do nothing (question below).
- **Saves list with a broken store:** an entry saved as `null` stops the Saves screen from opening (TypeError in `fillSaves`). The Path Editor always writes whole entries, so only hand-edited storage can cause it: not changed, not logged.
- **Screenshots** of the HUD with 8 hearts (7.5 left) during a Dodecadash charge, at 1280x720 and 480x320: `2026-12-12-gameplay-edges/hud_8hearts_1280px.png`, `hud_8hearts_480px.png`. At 1280 everything is clean. At 480 wide the Health card runs off the right edge (question below). No console errors in any run apart from the null-save case.

## Found and fixed
Nothing clearly broken: no fix, no new test.

## For Ricky (also in BACKLOG.md, Nightly Sweep Questions)
- Escape does nothing on Characters, Changelog, Dev Tools, Saves, Physics and Pick a Character, though it goes back on the other menu screens. Rec: make Escape act as each screen's Back button (80%). `src/core/input.js` (Escape line), `src/ui/menu-wiring.js`.
- With 6 or more hearts in a narrow window (under about 530 px wide) the Health card runs off the right edge; see `hud_8hearts_480px.png`. Rec: let the hearts wrap to a second row after 5 (55%). `src/ui/page-head.html` (`#hp`).
- Already logged by tonight's bugs sweep, not repeated: health.js's comment thresholds (30/60/90 vs 45/90/135) and toxic ground's -0.5 hearts frame.

## Time and efficiency
13 min, efficiency 70. Biggest waste: a wait loop that watched for the screenshot script by name matched itself and stalled about 6 minutes; also two probe re-runs (game internals out of reach, a click blocked in a small window).
Improvement: tonight's perf entry (a tests/lib helper that makes a hooked copy of the game) would have saved the hand-made copy here too; no new one proposed.
