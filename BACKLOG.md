# Backlog
Open work only, in focused groups. Ricky decides priority and version numbers (see CLAUDE.md). Either of us adds items. Delete an item when it's done (HISTORY.md records the change; add a CHANGELOG entry too if players see it). Items marked **Decision** need Ricky's answer first.
Format for new entries: `- [ ] (who, YYYY-MM-DD) short description; where/how to reproduce`. The sweeps tag theirs with the night, `(YYYY-MM-DD-<tag>)` (older ones `(nightly/<name>)`). Older entries below have no who or date.

## Unsorted
New items go here until they are sorted into a group below.
- [ ] (Claude, 2026-12-03) No tests now (flaky/broken/stale ones deleted): Camera Zoom and Free Look, Wind push and streaks, Brass's Wall Climb, Comet's Fly apex, Hover tiers and Star Throw charging, deck stamps, Roost Gazer line of sight, Path Editor next-stamp panel and layers, stamp Ends, steep-ground comparisons.
- [ ] (Claude, 2026-12-04) No test: See-Through (the old script only took a screenshot; deleted in the test reorganisation)
- [ ] (Claude, 2026-12-04) Flaky on v214 and v214.1 (pass then fail on re-run): `path_editor/view3d_camera_readout` ("it stands where it was carried", -0.9) and `path_editor/view3d_picking` (Shift+click add/remove). Not caused by the sweep merge.
- [ ] (Claude, 2026-12-04) No test: Plates and targets in the game (pressing, targets solid and breaking to the Barrier at speed, linked doors). The old test failed on v213 too: she never got past the first door to the target; deleted after one fix attempt.
- [ ] (Claude, 2026-12-04) Path Editor: the Shape box (`follow`) sits in a different grid slot in the next-stamp panel than in a placed stamp's inspector (ledge, wind, Seg Chain, ...), on v213 too.
- [ ] (Claude, 2026-12-04) No test: inspector layout (labels of at most two words, each box in its fixed grid slot, the same slot in the next-stamp panel and when placed, no sideways overflow, a typed value lands on the stamp). `path_editor/inspector_smoke.py` was deleted (Ricky) while it failed on the Shape box bug above.
- [ ] (Claude, 2026-12-04) Rig Editor: Save to Game from Barrier mode is turned away ("This build could not be loaded into the game"; console: GLTFLoader loadNode TypeError), on v213 too; from any other mode it saves. No test for that mode until fixed (`rig_editor/save_to_game.py` skips it).
- [ ] (Claude, 2026-12-04) `mobs/stomp_and_damage_tiers.py` keeps its plain sleeps: "Barrier, minion, feet 0.45 below the top of its head: no stomp" reads her vy 0.12 s after the drop, and the Barrier's side push-back (vy about 6 to 8) decays through 0 right there, so any state wait or game-time wait reads either side of it. Needs a sharper "no stomp" (e.g. not dead, and her vy below the stomp's bounce) — Ricky's call.
- [ ] (Ricky, 2026-12-5) Gravity ramp should be a physics engine dial, not a stat.
- [ ] (Ricky, 2026-12-5) Separate mud ramp grip speed and uphill floor stats - the former goes in engine dials.
- [ ] (Ricky, 2026-12-5) Organize character stats better.

## Planned
Sorted 2026-12-02. Groups are in the suggested order, top to bottom; Ricky sets the real priority. **Q:** marks a question for Ricky before that item starts.

### 1. Movement
- [ ] A collision on the lower half of the body that would normally cause damage causes a faceplant instead. The character continues moving over the surface that caused the collision. Only applies to objects connected to a surface that could be faceplanted across. Ricky (2026-12-03): ledge lips, and slopes too steep to run on that curve down into gentler ground (e.g. 80° into 20°).
- [ ] (Ricky, 2026-11-29) Paths should accept any slope value up to 360 degrees. 180 would be fully upside down. (Large, in stages: Slope Angle is capped at ±85° and Bank at ±90°, and the ground is a height map; wall paths' tilted-plane handling would grow into a stick-to-the-path system.) Ricky (2026-12-03): Slope Angle and Bank together. No stick speed upside down: passing vertical she keeps her speed as a stick budget that drains at gravity's rate (straight up at 80 Zips -> sticks as long as gravity takes to stop an 80 Zips climb in the air), then falls off.

- [ ] (Claude, 2026-12-05) Surface Run: a wall whose low edge is under the ground (a bank past 80° on a path at ground level) can catch her again from the ground at its foot and take nearly all her speed (seen with an 85° wall at ground level; raised walls are fine).
- [ ] (Claude, 2026-12-05) Surface Run: mobs are not on 3D segments (they treat a wall's face as a wall); hearts, checkpoints and wind on 3D segments are not placed along the surface yet (Segs are).

### 2. Game flow
- [ ] Level start animations: When a level begins, the camera starts low, facing the character, and sweeps around to its normal spot. As the camera sweeps, a "3", "2", "1", "Go!" splashes in the center of the screen. Two animations in the rig editor to start. One is like a boxer jumping back and forth, and the other is runner's pose; for the runner's pose one, the character starts running at 50 zips on "Go!". **Q:** which plays: per character, per level, or the player's pick?
- [ ] Level progression, levels locked to one character; best rank, high score, and bonus goal tracking. (of course, dev mode can circumvent the locks) (Largest item, mostly decisions first.) **Q:** what sets a rank, what a score counts, what a bonus goal is.

## Backburner
Parked by Ricky. Not part of backlog reviews: skip this section and never bring these up unless Ricky does first.
- [ ] (Ricky, 2026-11-29) Pathfinder (Dev Mode): plays a level at its true fastest (or within a few seconds) to set rank times and find unintended shortcuts. Backburner; plan in PATHFINDER-PLAN.md.
- [ ] (Ricky, 2026-11-30) Test suite clean-up: run every test, find the flaky and stale ones, and fix or remove each.

## Nightly sweep suggestions
- [ ] (Claude, 2026-12-05) Physics Curves finding: mud on the path doesn't slow anyone holding W at top speed (Test Track, every character). Intended?
- [ ] (Claude, 2026-12-05) Physics Curves finding: Comet's Hover is held to 80 Zips going downhill and coasts to 0 on every ramp; coasting into a tailwind she stops in it. Intended?

Questions and suggestions the sweep may not act on (possible bugs that might be intended, features, physics, tuning, looks, design) are appended below by the sweeps themselves, one line each, tagged with the night (`YYYY-MM-DD-<tag>`); details are in that night's report in `sweep-reports/`. Ricky promotes or deletes them.
- [ ] (2026-12-04-bugs) Collision cooldown: the code waits a full second between hits that cost speed (bumpUntil = now + 1000), but the comments in src/core/state.js (bumpUntil) and src/core/loop.js (glance-off block) say a quarter second. Which is intended? If one second, only the comments need updating.
- [ ] (2026-12-04-perf) The test scripts only work from a clone at /home/claude/poly-runner: tests/setup.sh, tests/chk.py, tests/mk_test.py, tools/mk_pe_embed.py (also tools/mk_electron.py, tools/package.py) hard-code that path, and a cloud session clones to /home/user/Poly-Runner (the sweep used a symlink). Could they find the repo from their own location? The Python playwright package was also missing there (playwright==1.63.0 matches the preinstalled Chromium).
- [ ] (2026-12-04-perf) core/sidestep.py is flaky: "left button: walks to her left, not forward" failed once (0.83 forward, limit 0.5) and passed on both re-runs; tests/core/sidestep.py.
- [ ] (2026-12-04-gameplay-edges) Checkpoint clock trap: a checkpoint reached with little time left keeps that clock reading, and "time's up" sends her back to the same checkpoint with the same few seconds, over and over (seen: 0.4 s, respawning every 0.4 s, clock stuck at 0:01; only the menu gets her out). Should time running out from a checkpoint send her to the start, or give a minimum time? src/sandbox/sandbox.js (cpTime[cg.n] = timeLeft), src/core/spawn.js (spawnAt, timeLeft).
- [ ] (2026-12-04-gameplay-edges) Respawn messages never show: spawnAt is handed "Time's up. Back to checkpoint 2!" / "Out of breath. Back to the start!" but never uses it, and nothing shows the toast any more. Dropped on purpose (then the unused argument could go) or lost? src/core/spawn.js (spawnAt, outOfHearts), src/core/loop.js (resetLevel).
- [ ] (2026-12-04-path-editor-edges) A path longer than 100000 units: with a second path, its tail shares distances with path 2, so a stamp snapped there lands on path 2, and the 'Path 1: length' line stops at 99996. Cap path length or widen the stride? path-editor.html STRIDE, sandbox.js pk * 100000
- [ ] (2026-12-04-path-editor-edges) Negative segment lengths in a layout file are kept, so the path runs backwards (the inspector's minimum is 0.5). Clamp on load? path-editor.html upgSeg
- [ ] (2026-12-04-tests) No test: Sidestep. core/sidestep.py was flaky on v214 and v213 (about 1 run in 3) and was deleted after one fix attempt. Cause: after the spawn her heading is still easing toward the camera yaw, so the start heading it measures against is stale; waiting for heading to match yaw before the first step should fix it. tests/core (deleted on Nightly-tests).
- [ ] (2026-12-04-tests) Missing test: Dodecadash launch speed, 20 Zips per second held, 120 at most; src/core/loop.js "Dodecadash".
- [ ] (2026-12-04-tests) Missing test: mud ramp, below 30 Zips she can't grip, turns round and slides back down; src/core/loop.js "The mud ramp".
- [ ] (2026-12-04-tests) Missing test: Jump height (JUMP_H) and a press just before landing remembered; src/core/loop.js "Jump".
- [ ] (2026-12-04-tests) Missing test: glance-off collisions, a wall hit slides her along it instead of stopping her; src/core/loop.js (~line 223).
- [ ] (2026-12-04-tests) Missing test: slopes push her along the fall line; src/core/loop.js "Slopes".
- [ ] (2026-12-04-tests) Missing test: Pitch, her frame tilts nose up rising and nose down falling; src/core/loop.js "Pitch".
- [ ] (2026-12-04-tests) Missing test: Drift crouch shows while drifting; src/core/loop.js "Drift".
- [ ] (2026-12-04-tests) Missing test: spawn effect, about a second, red glow for Molly and blue for Comet; src/core/spawn.js.
- [ ] (2026-12-05-bugs) Two comments disagree with the numbers under them: mounds say "each 300-unit cell" but MOUND_CELL is 240; the ramp says it holds 45 degrees for 350 and eases out over 150, but RMP_L2 is 575 and RMP_L3 50. Which is meant? src/level1/level1.js, MOUND_CELL and RMP_L1.
- [ ] (2026-12-05-perf) Idea: in stamped-tree layouts (Grass Canyon) every tree rebuild, each 60 units she moves, re-measures the ground under every nearby tree: a 3 to 4 ms spike in one frame. Remembering each tree's foot height per layout, as Sunset Hill's own trees already do, would cut it to about 0.3 ms; it needs the question below settled first; src/level1/trees.js updateTrees (sbFoot).
- [ ] (2026-12-05-perf) Bug or intended? A tree rebuild while Comet skims at the water's surface stands any tree that is in water on the water's surface (and, inside a cave zone within 8 units of her, on the tunnel floor) until the next rebuild, because the tree's foot is measured with her ground rules; src/level1/trees.js updateTrees, src/level1/level1.js groundH.
- [ ] (2026-12-05-path-editor-edges) Moving stamps onto a locked or hidden layer (the inspector's Layer box, "Move All to Layer", Layer-Split Overlap) leaves them selected, so Delete or a drag still acts on them; locking or hiding the layer from the layers panel drops them from the selection. Should the move drop them too? path-editor.html, the inspector's change handlers (~1100-1123)
- [ ] (2026-12-05-path-editor-edges) Layer-Split Overlap moves stamps onto the layers below the pile even when one is locked (they become unselectable); it un-hides a hidden layer but doesn't skip or unlock a locked one. Skip locked layers? path-editor.html splitOverlap (~526)
- [ ] (2026-12-05-path-editor-edges) A file with a stamp type the editor doesn't know keeps it through a save, but selecting it with others throws an error and leaves the inspector empty. Drop unknown types on load, or show the raw name? path-editor.html renderGroup (~824), also ~852 and ~938
- [ ] (2026-12-05-path-editor-edges) Layer-Split Overlap on 300 overlapping ledges freezes the editor for about 6 s (every pair compared point by point). Worth speeding up, or fine for a rare action? path-editor.html footIn / overlaps (~497-516)
- [ ] (Claude, 2026-12-05) No test: View 3D picking (tests/path_editor/view3d_picking.py deleted by the path-editor-edges sweep: Shift+click add / remove in the 3D View failed 2 of 4 runs after one fix attempt; may be a real intermittent fault)
- [ ] (2026-12-05-tests) Missing test: Walls, a path banked past 80 degrees is a tilted plane she runs on as on flat ground (and can leave); src/sandbox/sandbox.js "Walls" (~815).
- [ ] (2026-12-05-tests) Missing test: cave mouth, where a cave meets the terrain the ground over its opening is left out so she can run straight in; src/sandbox/sandbox.js ~1694.
- [ ] (2026-12-05-tests) Missing test: Height With Others Independent and Additive (Ledge, Hill, Crags) in the game, only Supersede is tested; src/sandbox/sandbox.js (heightMode).
- [ ] (2026-12-05-tests) Missing test: tile streaming, the ground's 100 x 100 tiles build nearest first around her and drop out of range without gaps or seams where she stands; src/sandbox/sandbox.js ~1703, ~1877.
- [ ] (2026-12-05-tests) Some sandbox test names use feature words that GLOSSARY.md doesn't list (Cave Shaft, Joined Tunnels, Cone Hole, circular decks, gradual slopes, stamp ends, Sloped Tunnel Floor). Add them as glossary terms, or say which existing term each test should be renamed to? tests/sandbox/.
- [ ] (Ricky, 2026-12-05) Path Editor: a Rise field for 3D segments that sets Pitch from the height wanted (as Slope Angle and Rise set each other on a height-map segment); segments that do not loop only. Today a 3D segment's Rise is unused: its height comes from Start Pitch, Pitch and Length.
