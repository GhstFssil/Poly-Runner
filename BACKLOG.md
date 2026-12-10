# Backlog
Open work only, in focused groups. Ricky decides priority and version numbers (see CLAUDE.md). Either of us adds items. Delete an item when it's done (HISTORY.md records the change; add a CHANGELOG entry too if players see it). Items marked **Decision** need Ricky's answer first.
Format: `- [ ] (XYYMMDD) short description; where/how to reproduce`, X = who (C Claude, R Ricky), e.g. `(C261206)`. The sweeps write `(CYYMMDD) <tag>: ` with the night's date.

## Unsorted
New items go here until they are sorted into a group below.
- [ ] (C261203) No tests now (flaky/broken/stale ones deleted): Comet's Fly apex, Hover tiers and Star Throw charging, deck stamps, Roost Gazer line of sight, Path Editor next-stamp panel and layers, stamp Ends, steep-ground comparisons.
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
- [ ] (C261208) backlog: Respawn messages, part 2 (C261204 gameplay-edges, split 2026-12-08-backlog): remove spawnAt's unused message argument (and spawnStart's) and every caller's message ('Back at checkpoint n', 'Back at the start', ''), across core, sandbox and ui in one change (Ricky OK'd the three areas); src/core/spawn.js spawnAt, src/sandbox/sandbox.js spawnStart, src/ui/screens.js, menu.js, menu-wiring.js, path-editor-host.js. answered 2026-12-09
- [ ] (C261205) Terminal Velocity on Slopes (built-in dial): limit gravity's part only while the sum of her velocity and gravity's push points along gravity (downhill); going up it is never held, so gravity always slows a climb. When that sum is 0 it counts as an acceleration reset (the held amount starts over). answered 2026-12-09
- [ ] (C261205) **Decision** (discuss with Ricky before building): a normal segment above a 3D segment makes a pillar she can be lifted onto (Y 238 to 1983 in one frame). Rather than an auto-slab or a Path Editor warning, consider a bigger project: uniting the 2D (height-map) and 3D surfaces back into one surface type. Workaround meanwhile: a Slab Thickness (10) on that segment; src/physics/ground.js, src/sandbox/sandbox.js. answered 2026-12-09
- [ ] (C261206) bugs: Fix the words of four Oceana Crags comments to match the code (the numbers stay): the first straight is 70 (not "2,100"), the range carries on 500 west ending at X 0, Z 1000 (not 200), drop or correct the "Tunnel" comment with no tunnel code under it, the Sink is about 350 across (not 750); src/level2/level2.js lines 4, 48, 58, 108. answered 2026-12-09
- [ ] (C261206) perf: Make the Sandbox's spatial lookup sparse (a Map, a bounding box per grid, or rows of filled cells) so it stops scanning empty cells (about a fifth of all CPU on Oceana Crags while ground is built); a restructure of every Sandbox grid; src/sandbox/sandbox.js sbHash/sbAdd/sbNear, and sbBuild line 346 which edits the grids directly. answered 2026-12-09
- [ ] (C261206) gameplay-edges: Loading a layout frees the old layout's geometry (the Crags 2 sea, the deck, stamps), after checking each kind for geometry shared between meshes; src/sandbox/sandbox.js sbDispose. answered 2026-12-09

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
- [x] (C261208) backlog: respawn messages, part 1 (core): outOfHearts and resetLevel no longer build the dropped "Time's up" / "Out of breath" text (answered C261204 gameplay-edges item, split 2026-12-08-backlog); tests/core/respawn_quiet.py
- [x] (C261208) backlog: test for Brass's Wall Climb (from C261203); tests/characters/wall_climb.py
- [x] (C261209) backlog: Path Editor clamps a file's negative segment lengths to 0.5 on load (answered C261204 path-editor-edges item); tests/path_editor/negative_length.py
- [x] (C261209) backlog: Grass Canyon mound and ramp comments match their numbers (answered C261205 bugs item); comment only, no test
- [x] (C261209) backlog: tree feet measured on the plain ground, not on the water or tunnel floor while she skims or is near (answered C261205 perf item); tests/sandbox/tree_foot.py
- [x] (C261209) backlog: flaky ui/copy_settings fixed (catches the button's words as they change); tests/ui/copy_settings.py
- [x] (C261209) backlog: stamped trees' feet measured once per layout and remembered (answered C261205 perf item); tests/sandbox/tree_foot_memory.py
- [x] (C261209) backlog: Path Editor: stamps moved onto a hidden or locked layer leave the selection (answered C261205 path-editor-edges item); tests/path_editor/layer_moves.py
- [x] (C261209) backlog: Path Editor: Layer-Split Overlap skips locked layers (answered C261205 path-editor-edges item); tests/path_editor/layer_moves.py
- [x] (C261209) backlog: Path Editor: stamps of an unknown type are left out on load (answered C261205 path-editor-edges item); tests/path_editor/layer_moves.py
- [x] (C261210) backlog: toxic ground takes its heart a second on game time, not the wall clock (answered C261206 gameplay-edges item); tests/sandbox/poison_clock.py
- [x] (C261210) backlog: Path Editor inspector holds typed numbers to each box's min and max (answered C261206 path-editor-edges item); tests/path_editor/inspector_clamp.py
- [x] (C261210) backlog: flatShading dropped from the Lambert materials (Sandbox meshes and mobs), ending the console warnings (answered C261207 gameplay-edges item); tests/sandbox/lambert_warnings.py

## Nightly sweep suggestions

Questions and suggestions the sweep may not act on (possible bugs that might be intended, features, physics, tuning, looks, design) are appended below by the sweeps themselves, one line each, tagged with the night (`(CYYMMDD) <tag>:`); details are in that night's report in `sweep-reports/`. Ricky promotes or deletes them.
- [ ] (C261204) tests: Missing test: Dodecadash launch speed, 20 Zips per second held, 120 at most; src/core/loop.js "Dodecadash".
- [ ] (C261204) tests: Missing test: mud ramp, below 30 Zips she can't grip, turns round and slides back down; src/core/loop.js "The mud ramp".
- [ ] (C261204) tests: Missing test: Jump height (JUMP_H) and a press just before landing remembered; src/core/loop.js "Jump".
- [ ] (C261204) tests: Missing test: glance-off collisions, a wall hit slides her along it instead of stopping her; src/core/loop.js (~line 223).
- [ ] (C261204) tests: Missing test: slopes push her along the fall line; src/core/loop.js "Slopes".
- [ ] (C261204) tests: Missing test: Pitch, her frame tilts nose up rising and nose down falling; src/core/loop.js "Pitch".
- [ ] (C261204) tests: Missing test: Drift crouch shows while drifting; src/core/loop.js "Drift".
- [ ] (C261204) tests: Missing test: spawn effect, about a second, red glow for Molly and blue for Comet; src/core/spawn.js.
- [ ] (C261205) No test: View 3D picking (tests/path_editor/view3d_picking.py deleted by the path-editor-edges sweep: Shift+click add / remove in the 3D View failed 2 of 4 runs after one fix attempt; may be a real intermittent fault)
- [ ] (C261205) tests: Missing test: Walls, a path banked past 80 degrees is a tilted plane she runs on as on flat ground (and can leave); src/sandbox/sandbox.js "Walls" (~815).
- [ ] (C261205) tests: Missing test: cave mouth, where a cave meets the terrain the ground over its opening is left out so she can run straight in; src/sandbox/sandbox.js ~1694.
- [ ] (C261205) tests: Missing test: Height With Others Independent and Additive (Ledge, Hill, Crags) in the game, only Supersede is tested; src/sandbox/sandbox.js (heightMode).
- [ ] (C261205) tests: Missing test: tile streaming, the ground's 100 x 100 tiles build nearest first around her and drop out of range without gaps or seams where she stands; src/sandbox/sandbox.js ~1703, ~1877.
- [ ] (R261205) Path Editor: a Rise field for 3D segments that sets Pitch from the height wanted (as Slope Angle and Rise set each other on a height-map segment); segments that do not loop only. Today a 3D segment's Rise is unused: its height comes from Start Pitch, Pitch and Length.
- [ ] (C261206) tests: Missing test: Strafe streaks, would check the light lines appear during a sidestep and are gone 0.3 s after; src/characters/strafe-streaks.js
- [ ] (C261207) backlog: Flaky once on 2026-12-07: `core/water_slowdown.py` ("part deep, 50%": 32.1 against 0.48), passed on re-run.
- [ ] (C261207) perf: `sandbox/doors.py` was flaky once in a full sandbox run (passed on retry, alone twice, and on v216); a test fix belongs to the tests sweep or a session; tests/sandbox/doors.py
- [ ] (C261207) gameplay-edges: Test trap: `__fstep` restarts its clock at 1e6 after `__unhold()`, but timers stored on the old clock (Surface Run's `wallCool`) keep their values, so in the next run on the same page Surface Run can't catch her (she runs through loops and walls). Carry the clock on, or reset such timers in `__unhold`? tests/mk_test.py (`__fstep`, `__unhold`); src/physics/surface.js:55.
- [ ] (C261207) path-editor-edges: A layout file with an entry in `objects` that has no type, or isn't a stamp at all (`{}`, `5`), loads with "Loaded." and saves with empty positions (x and z null). Drop such entries on load? path-editor.html, Load From Box (~1405)
- [ ] (C261207) tests: Missing test: minion chase, within 100 units a minion chases her and tops out at 10 Zips, an idle one only turns to face her; src/mobs/mobs.js (updateMobs, chase)
- [ ] (C261207) tests: Missing test: touch damage, a minion touched from the side without the Barrier costs a heart, then the hit cooldown, its head is harmless; src/mobs/mobs.js (touch rules)
- [ ] (C261207) tests: Missing test: Power refill, beating a minion adds 5 to the Power Line, a Big Minion 20; src/mobs/mobs.js (killMob)
- [ ] (C261207) tests: Missing test: Big Minion rest, for 1.5 s after it is damaged it cannot hurt her; src/mobs/mobs.js (BIG_REST)
- [ ] (C261207) tests: Missing test: Wind on mobs, Wind pushes mobs (idle ones too) but cannot blow one up a wall; src/mobs/mobs.js (mobWind)
- [ ] (C261207) tests: Missing test: mobs keep apart, two mobs chasing her do not overlap; src/mobs/mobs.js (keep each other apart)
- [ ] (C261207) tests: Missing test: laser blocked, a wall between a Roost Gazer and her stops its shots; src/mobs/mobs.js (gzSight, laserSolid)
- [ ] (C261207) tests: Missing test: dead pieces and restart, a beaten mob's pieces vanish after 3 s and mobs come back on restart; src/mobs/mobs.js (killMob, resetMobs)
- [ ] (C261208) backlog: Path length cap at 100000 (C261204 path-editor-edges, answered 2026-12-06): how should it work? The Path Editor refuses (or clamps) an edit that would take a path past it, trims the last segment, or the editor and the game both just end the path there? A path's length comes from many fields (Length, 3D segments, decks, curves); path-editor.html build (STRIDE), src/sandbox/sandbox.js (pk * 100000).
- [ ] (C261208) bugs: When a mob stands exactly on her, the push-out fallback goes forward across but backward along her heading (-sin, +cos), the mirror of the target sign error fixed tonight. Meant to be straight back? src/mobs/mobs.js pushOutOf
- [ ] (C261208) bugs: Test hook clash: mk_test.py's __hd(v) (sets her heading) is replaced by the game's own read-only __hd() defined later, so __hd(0) in tests (tests/lib/curves.py) sets nothing. Rename one? tests/mk_test.py, src/sandbox/sandbox.js window.__hd
- [ ] (C261208) perf: Idea: wind lookups pay for the widest wind in the layout: on Sunset Hill (a 600-wide wind) each lookup walks about 2,700 grid cells, and with the wind streaks live that is roughly 8 ms a frame while she stands in a wind. Filing wide winds in a coarser grid of their own, or letting each streak re-check only its own wind, would cut that to well under 1 ms. Risk: which of two equally strong overlapping winds wins could change; the streak idea changes the look slightly. src/sandbox/sandbox.js sbWindAt, sbWindFx.
- [ ] (C261208) perf: Bug or intended? A wind piece's bottom is measured once, the first time it is asked, from the ground including moving platforms, so a wind under a moving platform takes its bottom from wherever the platform was at that moment. src/sandbox/sandbox.js sbWindAt (e.gy), sbWindFx.
- [ ] (C261208) gameplay-edges: Plates are checked only where she is each frame, not along her path: at Barrier speed (60 u/s) she ran over a smallest plate (radius 0.5) without pressing it. Should small plates catch her at speed? src/sandbox/sandbox.js, sbTrigTick
- [ ] (C261208) gameplay-edges: Wind strength and top speed have no upper limit in a layout: at 1e6 she was flung to Y 78,000+ in two seconds. Cap them, or leave it to the Path Editor? src/sandbox/sandbox.js, sbBuild wind parse (about line 229)
- [ ] (C261208) path-editor-edges: a new stamp placed while the active layer (the star) is hidden or locked goes onto that layer and vanishes at once (or cannot be selected); so does a paste or preset whose own layer is gone. Show the layer, switch the active layer, or warn? path-editor.html, stampTool (~447) and pasteSnap (~1673)
- [ ] (C261208) tests: Missing test: hard landing tiers, a 30+ unit fall costs one heart, 60+ two, 90+ all three; src/ui/health.js "Health"
- [ ] (C261208) tests: Missing test: Breath, fully under water five bubbles show, one pops every 10 s and the last sends her back; src/ui/health.js "Breath"
- [ ] (C261208) tests: Missing test: Physics Recorder, while on every frame of play is logged and can be exported; src/ui/screens.js "Physics Recorder"
- [ ] (C261208) tests: Missing test: scoring, 100 points per tenth of a second left, doubled per heart, plus the Segs; src/ui/screens.js "The scoring"
- [ ] (C261208) tests: Missing test: Dodecadash charge bar, fills over 6 s inside the speedometer ring and shows only while the Barrier is up; src/ui/speedometer.js
- [ ] (C261208) tests: Missing test: Changes screen, the Changes button opens the version list and Back closes it; src/ui/page-body.html (bClog)
- [ ] (C261209) backlog: Trees now stand on the plain ground, but other objects still take their foot from her ground rules (Water Skim's surface, a tunnel floor near her) when first measured: winds' bottoms, plates, targets, Segs, signs, toxic bubbles. Make every object's foot plain too? src/sandbox/sandbox.js sbFoot (and its callers), src/level1/props.js.
- [ ] (C261209) bugs: Running under a raised goal or checkpoint (one set at a true Y) still counts, because the check only has a top limit, not a bottom one. Should it only count when she goes through it? src/sandbox/sandbox.js, sbTick, the goal and checkpoint loops
- [ ] (C261209) gameplay-edges: Sky shows through thin slits at cave mouths (a cave going down at 30 degrees: a band across the far lip; at 45: slivers down both sides), where the ground's cut and the tunnel don't quite meet. Which side should give? Screenshots in sweep-reports/2026-12-09-gameplay-edges/ on Nightly-gameplay-edges; src/sandbox/sandbox.js caveHole/emitSub (~1685, ~1728) and the cave meshes.
- [ ] (C261209) gameplay-edges: A Player start set 45+ units above the ground costs hearts on the opening landing (60 up: 2 hearts left; 300 up: she loses all three and silently restarts on the ground). Should the opening drop be free? src/sandbox/sandbox.js spawnStart (~1608).
- [ ] (C261209) gameplay-edges: The game holds saved stats from below but not above: a Top Speed of 1e300 in this browser's storage hangs the page. The Rig Editor never saves such a value (it caps Top Speed at 10,000), so only hand-edited storage or a damaged shipped file reach it. Add the editor's upper limits on the game side too? src/characters/character-stats.js applyStats (~135).
- [ ] (C261209) tests: Missing test: Level 1 (Grass Canyon, Act 1) starts as the official layout and its Map draws, as Level 2 and Level 3 are checked (tests/levels/every_way_in only checks she can run there); src/ui/screens.js bMapL1, OFFICIAL_L1.
- [ ] (C261209) tests: Missing test: the Sink on Oceana Crags' `level2` ground, standing in it costs a heart a second; src/level2/level2.js "The Sink".
- [ ] (C261209) tests: Missing test: Oceana Crags' spikes on the `level2` ground (only the Act 2 ground's are checked); src/level2/level2.js "The Crags".
- [ ] (C261209) tests: Missing test: Grass Canyon's old terrain, the Valley's cliff walls, the cave, the doorway and the mud ramp heights; src/level1/level1.js sections.
- [ ] (C261209) tests: Missing test: Level 2's water, below its surface she drowns; src/level1/goal.js "Level 2's water".
- [ ] (C261209) tests: Missing test: Paste after a reload, Ctrl+V pastes what was copied before the page was reloaded (the copy is kept in browser storage, polyrunner-pe-clip); path-editor.html copySel / pasteClip.
- [ ] (C261210) backlog: Blocked run (C261207 gameplay-edges, answered 2026-12-09) not reproduced as written: in a 45-degree cave, depth 60, holding W, she stops at the end wall and her speed saw-tooths between about 4 and 10 Zips (each second's bump zeroes it, then she speeds up again), not 65. Should it read 0 the whole time she is held there, and was the 65 Zips seen with another character or setup? src/physics/ground.js physMove (bumps, BUMP_COOL), src/sandbox/sandbox.js cave walls (~1530).
- [ ] (C261210) bugs: The Barrier's faint red outer glow (a fixed red shell 1.14x its size) is added once at load, but every Barrier rebuild (switching runner, Rig Editor Save or Close) clears it and never adds it back, and it never follows a new Barrier size. Rebuild it with the Barrier, or drop it? src/characters/molly.js, just after barrierBuild.
- [ ] (C261210) bugs: Rig Editor Movement Details use her Friction wherever she is past top speed while driving (Dodecadash row, "Down, W Held", the calculator's past-top case), but the game uses Overspeed Drag there when that stat is 0 or more. Right with the default (-1); off when it is set. Needs new wording; src/characters/molly.js moveVals, __moveStatsHTML, __moveScenHTML.
- [ ] (C261210) bugs: Flaky test: tests/core/relative_slope_check.py failed once ("15 Zips, already on that slope: keeps her footing") and passed on two re-runs (nightly 2026-12-10-bugs).
- [ ] (C261210) gameplay-edges: After a Faceplant, a W (or A/S/D) still held does not count until pressed again (or until the keyboard auto-repeats it, which stops once another key was pressed): should a key held through the skid carry on when she gets up? src/core/loop.js "helpless while she skids" clears keys; src/core/input.js ignores them while fpOn.
- [ ] (C261210) path-editor-edges: A chain of more than 61 joined pieces ("Add Next Piece (joined)") goes wrong: piece 62 onward are laid out from the wrong place (about 200 units off, stacked on itself), in the editor and the game alike, because both stop looking back after 60 joints (a guard against loops). Raise the limit, or warn when a chain passes 60? path-editor.html `base` ~484; src/sandbox/sandbox.js ~201
- [ ] (C261210) path-editor-edges: A joined Seg Chain whose Chain Length is shorter than its Spacing has no segs at all (the first is skipped because the joint sits there): invisible on the map, can't be clicked or box-selected, the game builds nothing. Keep at least one seg, or draw an empty chain as an outline? path-editor.html `chainPts` ~499; src/sandbox/sandbox.js ~276
- [ ] (C261210) path-editor-edges: Layer-Split Overlap froze the editor about 14 s on just 8 selected stamps when two were 5000-long strips (each strip's outline is rebuilt for every point tested). Speed it up, or fine as a rare action? path-editor.html `footIn` / `footPts` / `overlaps` ~544-557
