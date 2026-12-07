# Backlog
Open work only, in focused groups. Ricky decides priority and version numbers (see CLAUDE.md). Either of us adds items. Delete an item when it's done (HISTORY.md records the change; add a CHANGELOG entry too if players see it). Items marked **Decision** need Ricky's answer first.
Format: `- [ ] (XYYMMDD) short description; where/how to reproduce`, X = who (C Claude, R Ricky), e.g. `(C261206)`. The sweeps write `(CYYMMDD) <tag>: ` with the night's date.

## Unsorted
New items go here until they are sorted into a group below.
- [ ] (C261203) No tests now (flaky/broken/stale ones deleted): Brass's Wall Climb, Comet's Fly apex, Hover tiers and Star Throw charging, deck stamps, Roost Gazer line of sight, Path Editor next-stamp panel and layers, stamp Ends, steep-ground comparisons.
- [ ] (C261204) No test: See-Through (the old script only took a screenshot; deleted in the test reorganisation)
- [ ] (C261204) Flaky on v214 and v214.1 (pass then fail on re-run): `path_editor/view3d_camera_readout` ("it stands where it was carried", -0.9). Not caused by the sweep merge.
- [ ] (C261204) No test: Plates and targets in the game (pressing, targets solid and breaking to the Barrier at speed, linked doors). The old test failed on v213 too: she never got past the first door to the target; deleted after one fix attempt.
- [ ] (C261204) Path Editor: the Shape box (`follow`) sits in a different grid slot in the next-stamp panel than in a placed stamp's inspector (ledge, wind, Seg Chain, ...), on v213 too.
- [ ] (C261204) No test: inspector layout (labels of at most two words, each box in its fixed grid slot, the same slot in the next-stamp panel and when placed, no sideways overflow, a typed value lands on the stamp). `path_editor/inspector_smoke.py` was deleted (Ricky) while it failed on the Shape box bug above.
- [ ] (C261204) Rig Editor: Save to Game from Barrier mode is turned away ("This build could not be loaded into the game"; console: GLTFLoader loadNode TypeError), on v213 too; from any other mode it saves. No test for that mode until fixed (`rig_editor/save_to_game.py` skips it).
- [ ] (C261204) `mobs/stomp_and_damage_tiers.py` keeps its plain sleeps: "Barrier, minion, feet 0.45 below the top of its head: no stomp" reads her vy 0.12 s after the drop, and the Barrier's side push-back (vy about 6 to 8) decays through 0 right there, so any state wait or game-time wait reads either side of it. Needs a sharper "no stomp" (e.g. not dead, and her vy below the stomp's bounce) — Ricky's call.
- [ ] (R261205) Gravity ramp should be a physics engine dial, not a stat.
- [ ] (R261205) Separate mud ramp grip speed and uphill floor stats - the former goes in engine dials.
- [ ] (R261205) Organize character stats better.

## Planned
Sorted 2026-12-02. Groups are in the suggested order, top to bottom; Ricky sets the real priority. **Q:** marks a question for Ricky before that item starts.
- [ ] (C261204) gameplay-edges: The respawn messages ("Time's up. Back to checkpoint 2!", "Out of breath. Back to the start!") were dropped on purpose: delete every reference to them, including spawnAt's unused message argument; src/core/spawn.js (spawnAt, outOfHearts), src/core/loop.js (resetLevel). answered 2026-12-06
- [ ] (C261204) path-editor-edges: Cap a path's length at 100000 units, so its tail never shares distances with the next path; path-editor.html STRIDE, sandbox.js pk * 100000. answered 2026-12-06

### 1. Movement
- [ ] (R261206) A collision on the lower half of the body that would normally cause damage causes a faceplant instead. The character continues moving over the surface that caused the collision. Only applies to objects connected to a surface that could be faceplanted across. Ricky (2026-12-03): ledge lips, and slopes too steep to run on that curve down into gentler ground (e.g. 80° into 20°).
- [ ] (R261129) Paths should accept any slope value up to 360 degrees. 180 would be fully upside down. (Large, in stages: Slope Angle is capped at ±85° and Bank at ±90°, and the ground is a height map; wall paths' tilted-plane handling would grow into a stick-to-the-path system.) Ricky (2026-12-03): Slope Angle and Bank together. No stick speed upside down: passing vertical she keeps her speed as a stick budget that drains at gravity's rate (straight up at 80 Zips -> sticks as long as gravity takes to stop an 80 Zips climb in the air), then falls off.

- [ ] (C261205) Surface Run: a wall whose low edge is under the ground (a bank past 80° on a path at ground level) can catch her again from the ground at its foot and take nearly all her speed (seen with an 85° wall at ground level; raised walls are fine).
- [ ] (C261205) Surface Run: mobs are not on 3D segments (they treat a wall's face as a wall); hearts, checkpoints and wind on 3D segments are not placed along the surface yet (Segs are).

### 2. Game flow
- [ ] (R261206) Level start animations: When a level begins, the camera starts low, facing the character, and sweeps around to its normal spot. As the camera sweeps, a "3", "2", "1", "Go!" splashes in the center of the screen. Two animations in the rig editor to start. One is like a boxer jumping back and forth, and the other is runner's pose; for the runner's pose one, the character starts running at 50 zips on "Go!". **Q:** which plays: per character, per level, or the player's pick?
- [ ] (R261206) Level progression, levels locked to one character; best rank, high score, and bonus goal tracking. (of course, dev mode can circumvent the locks) (Largest item, mostly decisions first.) **Q:** what sets a rank, what a score counts, what a bonus goal is.

## Backburner
Parked by Ricky. Not part of backlog reviews: skip this section and never bring these up unless Ricky does first.
- [ ] (R261129) Pathfinder (Dev Mode): plays a level at its true fastest (or within a few seconds) to set rank times and find unintended shortcuts. Backburner; plan in PATHFINDER-PLAN.md.
- [ ] (R261130) Test suite clean-up: run every test, find the flaky and stale ones, and fix or remove each.

## Built on Nightly-backlog (not yet published)
- [x] (C261206) backlog: tests for Camera Zoom and Free Look (from C261203); tests/ui/camera_zoom.py, tests/ui/free_look.py
- [x] (C261206) backlog: test for Wind push and streaks (from C261203); tests/sandbox/wind_push.py
- [x] (C261207) backlog: the bumpUntil comment says BUMP_COOL seconds (a second by default), not a quarter second (answered C261204 bugs item); comment only, no test
- [x] (C261207) backlog: build and test scripts find the repo from their own location, package.py zips go beside the repo (answered C261204 perf item); tests/core/repo_paths.py

## Nightly sweep suggestions
- [ ] (C261205) Physics Curves finding: mud on the path doesn't slow anyone holding W at top speed (Test Track, every character). Intended?
- [ ] (C261205) Physics Curves finding: Comet's Hover is held to 80 Zips going downhill and coasts to 0 on every ramp; coasting into a tailwind she stops in it. Intended?

Questions and suggestions the sweep may not act on (possible bugs that might be intended, features, physics, tuning, looks, design) are appended below by the sweeps themselves, one line each, tagged with the night (`(CYYMMDD) <tag>:`); details are in that night's report in `sweep-reports/`. Ricky promotes or deletes them.
- [ ] (C261204) path-editor-edges: Negative segment lengths in a layout file are kept, so the path runs backwards (the inspector's minimum is 0.5). Clamp on load? path-editor.html upgSeg
- [ ] (C261204) tests: No test: Sidestep. core/sidestep.py was flaky on v214 and v213 (about 1 run in 3) and was deleted after one fix attempt. Cause: after the spawn her heading is still easing toward the camera yaw, so the start heading it measures against is stale; waiting for heading to match yaw before the first step should fix it. tests/core (deleted on Nightly-tests).
- [ ] (C261204) tests: Missing test: Dodecadash launch speed, 20 Zips per second held, 120 at most; src/core/loop.js "Dodecadash".
- [ ] (C261204) tests: Missing test: mud ramp, below 30 Zips she can't grip, turns round and slides back down; src/core/loop.js "The mud ramp".
- [ ] (C261204) tests: Missing test: Jump height (JUMP_H) and a press just before landing remembered; src/core/loop.js "Jump".
- [ ] (C261204) tests: Missing test: glance-off collisions, a wall hit slides her along it instead of stopping her; src/core/loop.js (~line 223).
- [ ] (C261204) tests: Missing test: slopes push her along the fall line; src/core/loop.js "Slopes".
- [ ] (C261204) tests: Missing test: Pitch, her frame tilts nose up rising and nose down falling; src/core/loop.js "Pitch".
- [ ] (C261204) tests: Missing test: Drift crouch shows while drifting; src/core/loop.js "Drift".
- [ ] (C261204) tests: Missing test: spawn effect, about a second, red glow for Molly and blue for Comet; src/core/spawn.js.
- [ ] (C261205) bugs: Two comments disagree with the numbers under them: mounds say "each 300-unit cell" but MOUND_CELL is 240; the ramp says it holds 45 degrees for 350 and eases out over 150, but RMP_L2 is 575 and RMP_L3 50. Which is meant? src/level1/level1.js, MOUND_CELL and RMP_L1.
- [ ] (C261205) perf: Idea: in stamped-tree layouts (Grass Canyon) every tree rebuild, each 60 units she moves, re-measures the ground under every nearby tree: a 3 to 4 ms spike in one frame. Remembering each tree's foot height per layout, as Sunset Hill's own trees already do, would cut it to about 0.3 ms; it needs the question below settled first; src/level1/trees.js updateTrees (sbFoot).
- [ ] (C261205) perf: Bug or intended? A tree rebuild while Comet skims at the water's surface stands any tree that is in water on the water's surface (and, inside a cave zone within 8 units of her, on the tunnel floor) until the next rebuild, because the tree's foot is measured with her ground rules; src/level1/trees.js updateTrees, src/level1/level1.js groundH.
- [ ] (C261205) path-editor-edges: Moving stamps onto a locked or hidden layer (the inspector's Layer box, "Move All to Layer", Layer-Split Overlap) leaves them selected, so Delete or a drag still acts on them; locking or hiding the layer from the layers panel drops them from the selection. Should the move drop them too? path-editor.html, the inspector's change handlers (~1100-1123)
- [ ] (C261205) path-editor-edges: Layer-Split Overlap moves stamps onto the layers below the pile even when one is locked (they become unselectable); it un-hides a hidden layer but doesn't skip or unlock a locked one. Skip locked layers? path-editor.html splitOverlap (~526)
- [ ] (C261205) path-editor-edges: A file with a stamp type the editor doesn't know keeps it through a save, but selecting it with others throws an error and leaves the inspector empty. Drop unknown types on load, or show the raw name? path-editor.html renderGroup (~824), also ~852 and ~938
- [ ] (C261205) path-editor-edges: Layer-Split Overlap on 300 overlapping ledges freezes the editor for about 6 s (every pair compared point by point). Worth speeding up, or fine for a rare action? path-editor.html footIn / overlaps (~497-516)
- [ ] (C261205) No test: View 3D picking (tests/path_editor/view3d_picking.py deleted by the path-editor-edges sweep: Shift+click add / remove in the 3D View failed 2 of 4 runs after one fix attempt; may be a real intermittent fault)
- [ ] (C261205) tests: Missing test: Walls, a path banked past 80 degrees is a tilted plane she runs on as on flat ground (and can leave); src/sandbox/sandbox.js "Walls" (~815).
- [ ] (C261205) tests: Missing test: cave mouth, where a cave meets the terrain the ground over its opening is left out so she can run straight in; src/sandbox/sandbox.js ~1694.
- [ ] (C261205) tests: Missing test: Height With Others Independent and Additive (Ledge, Hill, Crags) in the game, only Supersede is tested; src/sandbox/sandbox.js (heightMode).
- [ ] (C261205) tests: Missing test: tile streaming, the ground's 100 x 100 tiles build nearest first around her and drop out of range without gaps or seams where she stands; src/sandbox/sandbox.js ~1703, ~1877.
- [ ] (C261205) tests: Some sandbox test names use feature words that GLOSSARY.md doesn't list (Cave Shaft, Joined Tunnels, Cone Hole, circular decks, gradual slopes, stamp ends, Sloped Tunnel Floor). Add them as glossary terms, or say which existing term each test should be renamed to? tests/sandbox/.
- [ ] (R261205) Path Editor: a Rise field for 3D segments that sets Pitch from the height wanted (as Slope Angle and Rise set each other on a height-map segment); segments that do not loop only. Today a 3D segment's Rise is unused: its height comes from Start Pitch, Pitch and Length.
- [ ] (C261205) Bug, Terminal Velocity on Slopes (built-in dial): it holds gravity's part "both ways", so on a climb gravity stops slowing her once it has taken Terminal Velocity from her, and with W held she can then climb a wall or 3D segment forever. Suggested fix: hold only what gravity adds going down, never what it takes going up. Ricky's call.
- [ ] (C261205) Bug, a 3D segment under a height-map segment: a normal path segment is part of the height map, solid all the way down, so one above a 3D segment (the flat after a 90° wall) makes a pillar the wall stands inside. Leaving the 3D surface there (stepping off its side, sliding off) puts her in the air below that ground, and the landing step (ground.js, `pp.y = g`) lifts her straight to its top (Ricky's recording: Y 238 to 1983 in one frame). Workaround: give that segment a Slab Thickness (10 is enough). Fix options, Ricky's call: make a segment touching a 3D segment a slab automatically, or have the Path Editor warn.
- [ ] (C261206) bugs: Four comments in the Oceana Crags code no longer match it: "2,100 straight" (the first straight is 70), the range "carries on 200 west" (it is 500, ending at X 0, Z 1000), a "Tunnel" comment with no tunnel code under it, and the Sink "about 750 across" (about 350). Fix the words, or are the numbers wrong? src/level2/level2.js lines 4, 48, 58, 108.
- [ ] (C261206) perf: Idea: the Sandbox's spatial lookup scans mostly empty grid cells: on Oceana Crags it is about a fifth of all CPU while ground is built (2.6 million lookups looked at 74 million cells in 6 s of running, 0.3% held anything). A sparser lookup (a Map, a bounding box per grid, or rows of filled cells) could save most of it; it is a restructure of every Sandbox grid. src/sandbox/sandbox.js sbHash/sbAdd/sbNear, and sbBuild line 346 which edits the grids directly.
- [ ] (C261206) gameplay-edges: Leftover leak: loading a layout takes the old layout's own meshes out of the scene without freeing their geometry (2 per load on Oceana: the Crags 2 sea and the deck; more with stamps). Some may be shared between meshes, so each kind needs a look before freeing; src/sandbox/sandbox.js sbDispose.
- [ ] (C261206) gameplay-edges: Poison's "a heart a second" (toxic patches, toxic ledges, the Sink) runs on the wall clock, while movement is capped at 0.05 s a frame: below 20 frames a second poison takes hearts faster than game time passes. Intended?; src/sandbox/sandbox.js toxUntil lines, src/core/loop.js frame (dt).
- [ ] (C261206) gameplay-edges: On Crags 2 a path not set to win over the rock lets spikes through its deck; a spike at the path's start spawns her on its top (about 160 up) and the fall costs 2 hearts. A Path Editor warning?; src/level2/level2.js crags2H, src/sandbox/sandbox.js level3H (pov).
- [ ] (C261206) path-editor-edges: Typed values outside an inspector box's range are kept as typed (min/max only limit the arrows): a ledge Length of -50 or a cycle of 0 seconds goes into the layout. Clamp typed values to the box's range? path-editor.html applyOk (~1144)
- [ ] (C261206) tests: Missing test: Strafe streaks, would check the light lines appear during a sidestep and are gone 0.3 s after; src/characters/strafe-streaks.js
- [ ] (C261206) tests: Two characters test names aren't GLOSSARY.md terms: tests/characters/hover_pose.py ("Hover pose") and tests/characters/shipped_defaults.py ("Shipped Defaults"). Add them as terms, or pick names you prefer?
- [ ] (C261206) tests: A Sidestep test is back on Nightly-tests (tests/core/sidestep.py, waits for her heading to settle; 3/3 passes): the 2026-12-04-tests "No test: Sidestep" line can go when it merges.
- [ ] (C261207) backlog: Bumps on a 3D surface use a fixed second (`now + 1000`), not the Bump dial (BUMP_COOL) that ground bumps use, so the Physics Panel's Bump seconds don't reach them. Use the dial there too? src/physics/surface.js line 64.
- [ ] (C261207) backlog: Flaky once on 2026-12-07: `core/water_slowdown.py` ("part deep, 50%": 32.1 against 0.48), passed on re-run.
- [ ] (C261207) bugs: Oceana deck dips: sbDeckLedge says a dip goes no deeper than the deck, but it caps it at the default deck thickness even where the segment sets its own slab thickness, and a trench hill on the deck (sbDeckHill) adds its own 1.8 on top, so together the top can sink 3.6, deeper than a 2-thick deck. Intended, or cap by the segment thickness and the sum?; src/sandbox/sandbox.js sbDeckLedge, sbDeckHill, sbDeckTop.
- [ ] (C261207) perf: `sandbox/doors.py` was flaky once in a full sandbox run (passed on retry, alone twice, and on v216); a test fix belongs to the tests sweep or a session; tests/sandbox/doors.py
- [ ] (C261207) gameplay-edges: Pressed against a tunnel's end wall after landing there (a 45-degree cave, depth 60, run in holding W), she doesn't move but her speed and the Speedometer climb to about 65 Zips over 4 s. Intended, or should a blocked run hold her speed down? Seen in the Sandbox cave code's floor (src/level1/level1.js groundH, src/sandbox/sandbox.js sbCaveQ); the speed itself is core movement.
- [ ] (C261207) gameplay-edges: Test trap: `__fstep` restarts its clock at 1e6 after `__unhold()`, but timers stored on the old clock (Surface Run's `wallCool`) keep their values, so in the next run on the same page Surface Run can't catch her (she runs through loops and walls). Carry the clock on, or reset such timers in `__unhold`? tests/mk_test.py (`__fstep`, `__unhold`); src/physics/surface.js:55.
- [ ] (C261207) gameplay-edges: Console noise: cave, wall and many stamp meshes print "MeshLambertMaterial: 'flatShading' is not a property of this material" (r128's Lambert has no flat shading; these meshes look flat anyway since each triangle has its own vertices). Drop the option? src/sandbox/sandbox.js 500, 877, 913, 971, 1219 and others.
- [ ] (C261207) path-editor-edges: A layout file with an entry in `objects` that has no type, or isn't a stamp at all (`{}`, `5`), loads with "Loaded." and saves with empty positions (x and z null). Drop such entries on load? path-editor.html, Load From Box (~1405)
- [ ] (C261207) path-editor-edges: Delete Path now frees a piece joined to one of its stamps where it stands (as deleting that stamp alone does). Or should joined pieces go with the path? path-editor.html, delPath (~1336)
- [ ] (C261207) tests: Missing test: minion chase, within 100 units a minion chases her and tops out at 10 Zips, an idle one only turns to face her; src/mobs/mobs.js (updateMobs, chase)
- [ ] (C261207) tests: Missing test: touch damage, a minion touched from the side without the Barrier costs a heart, then the hit cooldown, its head is harmless; src/mobs/mobs.js (touch rules)
- [ ] (C261207) tests: Missing test: Power refill, beating a minion adds 5 to the Power Line, a Big Minion 20; src/mobs/mobs.js (killMob)
- [ ] (C261207) tests: Missing test: Big Minion rest, for 1.5 s after it is damaged it cannot hurt her; src/mobs/mobs.js (BIG_REST)
- [ ] (C261207) tests: Missing test: Wind on mobs, Wind pushes mobs (idle ones too) but cannot blow one up a wall; src/mobs/mobs.js (mobWind)
- [ ] (C261207) tests: Missing test: mobs keep apart, two mobs chasing her do not overlap; src/mobs/mobs.js (keep each other apart)
- [ ] (C261207) tests: Missing test: laser blocked, a wall between a Roost Gazer and her stops its shots; src/mobs/mobs.js (gzSight, laserSolid)
- [ ] (C261207) tests: Missing test: dead pieces and restart, a beaten mob's pieces vanish after 3 s and mobs come back on restart; src/mobs/mobs.js (killMob, resetMobs)
