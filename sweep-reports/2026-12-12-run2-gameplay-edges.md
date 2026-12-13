# Gameplay edge cases, 2026-12-12 run 2

**Share:** slice 10 of set `gameplay`: `src/ui/tavern-account.js`, `src/ui/screens.js` (Character Select, Dev Mode, Physics Readout / Recorder / Panel, level maps, the Level Cleared count), `src/characters/rig-editor-panel.html` (the Rig Editor's layout and controls), `src/characters/rig-editor-start.html` 1-119 (part table and default moves). Also read `setPage` in `rig-editor.html` (it writes this slice's heading) and `dialSet` in `src/physics/dials.js`.

**Setup:** all merges clean (main, Nightly-backlog, Nightly-bugs, Nightly-perf; path-editor-edges and tests already in).

## Driven headless
- Level maps (all three): draw, no errors. Oceana Crags' map has a few labels piled on each other near the start (`sweep-reports/2026-12-12-run2-gameplay-edges/oceana_map.png`); that is level content and the Path Editor's renderer, not this slice.
- Physics Panel number box: empty, `-50`, `99999`, `1e400`: empty keeps the value, the rest clamp to the range (0..80); slider follows. Copy Settings text right.
- Physics Recorder: on/off at once leaves 0 frames; Export with no frames does nothing; 2 s of running logs 44 frames at a 0.05 s step, no NaN.
- Level Cleared count with 0.5, 1.5, 2.5 and 3 hearts, Enter, Escape and Space held: hearts, half hearts, multipliers and grades right.
- Rig Editor page switching with a pose the next page hides (Barrier, Runner's Pose, Sidestep): already handled.

## Found and fixed
1. **Escape (or Enter) in the "Level Cleared!" headline of a second clear skipped the whole score count and opened the pause menu.** The previous clear's "count finished" flag was never reset, so the key handler took the headline for a finished count. Fix: `levelClear` resets `scoreDone` (src/ui/screens.js). Test: `tests/ui/clear_escape.py` (fails before the fix, passes after); `clear_half_heart` still passes.
2. **Rig Editor heading lost its Title Case after a page switch** ("Molly: Rig Editor" on opening, "Comet: rig editor" after any page button; GLOSSARY.md, Labels). Fix in `setPage` (src/characters/rig-editor.html). `tests/rig_editor/pages.py` now checks the exact heading on Comet and back on Molly; passes.
3. **The Save and Export note said Save to Game rebuilds "(Molly or Comet)"**; Brass's page saves the same way. Text now "(Molly, Comet or Brass)" (rig-editor-panel.html). No test (text only).

## For Ricky
- The Physics Recorder's Export button reads "(0 frames)" the whole time it records and only shows the count once it is turned off. Rec: refresh the count about once a second while recording (55%); src/ui/screens.js, physRecTick / setPhysRec.

## Tests run
rig_editor `pages`; ui `clear_escape` (once before the fix, once after), `clear_half_heart`. All pass after the fixes.

## Time and efficiency
14 min, efficiency 72. Biggest waste: a probe run repeated with nothing changed (its output had been filtered too hard), and a background wait loop on the wrong word that had to be killed (test commands longer than the tool's 2-minute limit go to the background).
Improvement proposed: SWEEPS.md, Testing rules: say that every test command is run with the tool's own timeout raised to 250 seconds, so it stays in the foreground and needs no wait loop.
