# Backlog
Open work only, in focused groups. Ricky decides priority and version numbers (see CLAUDE.md). Either of us adds items. Delete an item when it's done (HISTORY.md records the change; add a CHANGELOG entry too if players see it). Items marked **Decision** need Ricky's answer first.
Format: `- [ ] (XYYMMDD) short description; where/how to reproduce`, X = who (C Claude, R Ricky), e.g. `(C261206)`. The sweeps write `(CYYMMDD) <tag>: ` with the night's date.

## Unsorted
New items go here until they are sorted into a group below.
- [ ] (C261203) No tests now (flaky/broken/stale ones deleted): Comet's Fly apex, Hover tiers and Star Throw charging, deck stamps, Roost Gazer line of sight, Path Editor next-stamp panel and layers, stamp Ends, steep-ground comparisons.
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
- [ ] (C261209) backlog: Every object's foot is measured on the plain ground, as trees' are: winds' bottoms, plates, targets, Segs, signs and toxic bubbles no longer take it from her ground rules (Water Skim's surface, a tunnel floor near her); src/sandbox/sandbox.js sbFoot (and its callers), src/level1/props.js. answered 2026-12-11
- [ ] (C261209) bugs: A raised goal or checkpoint (set at a true Y) only counts when she goes through it: the check gets a bottom limit as well as its top one, so running under it no longer counts; src/sandbox/sandbox.js, sbTick, the goal and checkpoint loops. answered 2026-12-11
- [ ] (C261209) gameplay-edges: Sky slits at cave mouths (30 degrees: a band across the far lip; 45: slivers down both sides): the tunnel gives, its meshes meet the ground's cut so no sky shows; screenshots in sweep-reports/2026-12-09-gameplay-edges/ on Nightly-gameplay-edges; src/sandbox/sandbox.js caveHole/emitSub (~1685, ~1728) and the cave meshes. answered 2026-12-11
- [ ] (C261210) backlog: Blocked run: while she is held against a tunnel's end wall (45-degree cave, depth 60, W held) her speed reads 0 the whole time, not a saw-tooth between about 4 and 10 Zips (each second's bump zeroes it, then she speeds up again); src/physics/ground.js physMove (bumps, BUMP_COOL), src/sandbox/sandbox.js cave walls (~1530). answered 2026-12-11
- [ ] (C261210) bugs: Drop the Barrier's faint red outer glow (the fixed red shell 1.14x its size added once at load, lost on every Barrier rebuild); src/characters/molly.js, just after barrierBuild. answered 2026-12-11
- [ ] (C261210) bugs: Rig Editor Movement Details: Friction and Overspeed Drag are different stats; past top speed while driving (Dodecadash row, "Down, W Held", the calculator's past-top case) the details use and name Overspeed Drag where the game does (that stat 0 or more), Friction otherwise; src/characters/molly.js moveVals, __moveStatsHTML, __moveScenHTML. answered 2026-12-11
- [ ] (C261210) path-editor-edges: Raise the joined-chain limit: "Add Next Piece (joined)" chains past 61 pieces lay out from the right place, in the editor and the game alike (both stop looking back after 60 joints today; keep a guard against loops); path-editor.html `base` ~484; src/sandbox/sandbox.js ~201. answered 2026-12-11
- [ ] (C261208) perf: Bug: a wind piece's bottom is measured from the ground without moving platforms, so a wind under a moving platform no longer takes its bottom from wherever the platform was when first asked; src/sandbox/sandbox.js sbWindAt (e.gy), sbWindFx. answered 2026-12-10
- [ ] (C261208) gameplay-edges: Plates are checked along her path each frame, not only where she ends up, so she presses even the smallest plate (radius 0.5) at Barrier speed (60 u/s); src/sandbox/sandbox.js, sbTrigTick. answered 2026-12-10
- [ ] (C261208) path-editor-edges: A new stamp, paste or preset placed onto a hidden or locked layer shows that layer (unhidden and unlocked) so the stamp stays visible and selectable; path-editor.html, stampTool (~447) and pasteSnap (~1673). answered 2026-12-10
- [ ] (C261208) backlog: Respawn messages, part 2 (C261204 gameplay-edges, split 2026-12-08-backlog): remove spawnAt's unused message argument (and spawnStart's) and every caller's message ('Back at checkpoint n', 'Back at the start', ''), across core, sandbox and ui in one change (Ricky OK'd the three areas); src/core/spawn.js spawnAt, src/sandbox/sandbox.js spawnStart, src/ui/screens.js, menu.js, menu-wiring.js, path-editor-host.js. answered 2026-12-09
- [ ] (C261205) Terminal Velocity on Slopes (built-in dial): limit gravity's part only while the sum of her velocity and gravity's push points along gravity (downhill); going up it is never held, so gravity always slows a climb. When that sum is 0 it counts as an acceleration reset (the held amount starts over). answered 2026-12-09
- [ ] (C261205) Auto-slab for the pillar (sandbox): a normal segment within reach of a 3D segment gets a Slab Thickness on its own, so it no longer makes a solid pillar she can be lifted onto (Y 238 to 1983 in one frame); workaround meanwhile: Slab Thickness (10) by hand; src/sandbox/sandbox.js, src/physics/ground.js. Waits on the One Surface Q1 below.
- [ ] (C261211) **Q:** One Surface Q1, scope: the full plan in SURFACE-UNITE-PLAN.md now, or the auto-slab above first? Rec: the auto-slab now, the full plan when Ricky wants it (80%)
- [ ] (C261211) **Q:** One Surface Q2, feel: re-record `physics_same` and the Test Track curves once, within a tolerance, since her movement on paths changes slightly? Rec: yes, every Test Track curve within 2% (75%)
- [ ] (C261211) **Q:** One Surface Q3, ground beside a path: keep the terrain's shoulders easing up to a path's edges where it is near the ground? Rec: yes, but inside the path's width she always stands on its surface (70%)
- [ ] (C261211) **Q:** One Surface Q4, Height With Others (Supersede, Independent, Additive) compared with the path's surface instead of the height map: same meaning? Rec: keep all three as they mean now (70%)
- [ ] (C261211) **Q:** One Surface Q5, caves: Rec: they stay part of the terrain for this project (85%)
- [ ] (C261211) **Q:** One Surface Q6, saved data: Rec: no migration; the frozen keys `p3`, `pt0`, `pitch`, `sw`, `hx` keep their meaning (90%)
- [ ] (C261211) One Surface phases (Ricky starts them; not for the sweeps), plan in SURFACE-UNITE-PLAN.md: 0 baselines (tests); 1 one ground query `surfaceAt` (sandbox, physics; no change in play); 2 paths leave the height map, a deck on every level (sandbox; fixes the pillar); 3 Surface Run on every path (physics); 4 objects and mobs on surfaces (sandbox, mobs; closes C261205 mobs on 3D segments); 5 one segment kind in the Path Editor (takes in R261205 Rise field); 6 cleanup (`wl`, `dsk`).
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
- [ ] (R261206) Level progression, levels locked to one character; best rank, high score, and bonus goal tracking (Dev Mode can skip the locks). Ricky starts it; not for the sweeps. Plan in PROGRESSION-PLAN.md: 1 data (`char` and `bonus` layout keys, `pr_progress`); 2 locks on Level Select; 3 saving bests on Level Cleared; 4 bonus goals (sandbox, Path Editor); 5 Dev Mode switches (Unlock All Levels, Play As Any Character, Reset Progress).
- [ ] (C261211) **Q:** Progression Q1, "locked to one character": one fixed character per level, set in its layout? Rec: yes; Grass Canyon is Molly, Ricky sets Oceana Crags and Sunset Hill (75%)
- [ ] (C261211) **Q:** Progression Q2, what unlocks a level: Rec: clearing the one before it at any rank; Grass Canyon starts open (70%)
- [ ] (C261211) **Q:** Progression Q3, what sets a rank: Rec: today's rank from the score; the best rank is the best score's rank (80%)
- [ ] (C261211) **Q:** Progression Q4, what a score counts: Rec: today's formula (clock, hearts, Segs); a bonus goal gives a star, not points (65%)
- [ ] (C261211) **Q:** Progression Q5, what a bonus goal is: Rec: one per level from a short list: all Segs, no damage taken, under a set time, every target broken (60%)
- [ ] (C261211) **Q:** Progression Q6, which runs count: Rec: none with Invulnerable on, a changed built-in dial, Unlock All Levels, or a character other than the level's own (80%)
- [ ] (C261211) **Q:** Progression Q7, where progress is kept: Rec: this browser only for now; Tavern Account sync is a later item (75%)
- [ ] (C261211) **Q:** Progression Q8, hiding Dev Mode from players: Rec: not part of this plan; Dev Mode stays open (70%)

## Backburner
Parked by Ricky. Not part of backlog reviews: skip this section and never bring these up unless Ricky does first.
- [ ] (R261129) Pathfinder (Dev Mode): plays a level at its true fastest (or within a few seconds) to set rank times and find unintended shortcuts. Backburner; plan in PATHFINDER-PLAN.md.
- [ ] (R261130) Test suite clean-up: run every test, find the flaky and stale ones, and fix or remove each.

## Built on Nightly-backlog (not yet published)

## Nightly Sweep Questions
- [ ] (C261210) path-editor-edges: A joined Seg Chain whose Chain Length is shorter than its Spacing has no segs at all (the first is skipped because the joint sits there): invisible on the map, can't be clicked or box-selected, the game builds nothing. Keep at least one seg, or draw an empty chain as an outline? path-editor.html `chainPts` ~499; src/sandbox/sandbox.js ~276
  - A (Ricky, 2026-12-11): keep at least one seg.
- [ ] (C261210) path-editor-edges: Layer-Split Overlap froze the editor about 14 s on just 8 selected stamps when two were 5000-long strips (each strip's outline is rebuilt for every point tested). Speed it up, or fine as a rare action? path-editor.html `footIn` / `footPts` / `overlaps` ~544-557
  - A (Ricky, 2026-12-11): speed it up, if nothing else changes.
- [ ] (C261210) tests: Rig Editor labels and Title Case: the headings "Points tool", "Hair locks", "Draw tool", the "cycle" label and the "See-through" button (the hyphen rule would make it "See-Through") are not in Title Case; are the stat labels with a sentence after a colon ("Lock Heading: seconds before it can turn her again") meant as sentences? A labels test waits on this; src/characters/rig-editor-panel.html and the stat lists in src/characters/rig-editor.html
  - A (Ricky, 2026-12-11): yes.
- [ ] (C261211) backlog: Test heading hook: tests set Molly's starting heading through a test-only hook, `__hd(v)`, which never worked (the game overwrites her heading every frame), so `core/physics_same.py`, `core/physics_curves.py` and `core/friction_fades_on_slopes.py` recorded their reference runs without her turned the way they meant. A working hook, `__setHd`, makes those three fail against their old recordings; Q: re-record those three with the working hook (their stored numbers change, but they then test what they say), or leave them and use the working hook only in new tests?; Rec: re-record them (80%); tests/mk_test.py, tests/core, tests/lib/curves.py; reworded 2026-12-11 after Ricky asked "what setters?"
  - A (Ricky, 2026-12-11): re-record them
- [ ] (C261211) backlog: Path length cap: typing a segment length can no longer take a path past 100000 units, but three things still can: dragging a segment's end far across the map (needs a very long drag zoomed far out), Add Next Piece again and again (only after a few hundred pieces), and loading a saved or hand-edited path that is already longer (the likeliest, e.g. a file from before the cap); Q: check only on loading (warn, and stop the path at the cap) and leave dragging and adding alone?; Rec: yes, on load only (75%); path-editor.html, the 'pe' drag (~1560), Add Next Piece, Load From Box; reworded 2026-12-11 after Ricky asked "when would that ever come up?"
  - A (Ricky, 2026-12-11): Cap in all instances.
- [ ] (C261211) bugs: A Comet star now stops at closed doors, moving platforms' sides and tilted walls (it uses the same collision test as the Gazer lasers since tonight's tunnel fix; before, it flew through them). Should stars pass through those? src/characters/comet.js, cometStars
  - A (Ricky, 2026-12-11): no (stars keep stopping at doors, platform sides and tilted walls).
- [ ] (C261211) gameplay-edges: The Barrier's collision width is a fixed 1.6, while its look follows the Rig Editor's Barrier radius (1.76 by default). Should its collision follow the radius you set? src/characters/character-stats.js applyStats (the Barrier line) and src/characters/molly.js BALL_R
  - A (Ricky, 2026-12-11): yes, collision follows the radius set in the Rig Editor.

## Nightly sweep suggestions

Missing tests the sweeps found are appended below by the sweeps themselves, one line each, tagged with the night (`(CYYMMDD) <tag>:`); details are in that night's report in `sweep-reports/`. Their questions go in "Nightly Sweep Questions" above (answered on the Tavern landing's Nightly Sweep Questions page). Ricky promotes or deletes them.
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
- [ ] (C261207) tests: Missing test: minion chase, within 100 units a minion chases her and tops out at 10 Zips, an idle one only turns to face her; src/mobs/mobs.js (updateMobs, chase)
- [ ] (C261207) tests: Missing test: touch damage, a minion touched from the side without the Barrier costs a heart, then the hit cooldown, its head is harmless; src/mobs/mobs.js (touch rules)
- [ ] (C261207) tests: Missing test: Power refill, beating a minion adds 5 to the Power Line, a Big Minion 20; src/mobs/mobs.js (killMob)
- [ ] (C261207) tests: Missing test: Big Minion rest, for 1.5 s after it is damaged it cannot hurt her; src/mobs/mobs.js (BIG_REST)
- [ ] (C261207) tests: Missing test: Wind on mobs, Wind pushes mobs (idle ones too) but cannot blow one up a wall; src/mobs/mobs.js (mobWind)
- [ ] (C261207) tests: Missing test: mobs keep apart, two mobs chasing her do not overlap; src/mobs/mobs.js (keep each other apart)
- [ ] (C261207) tests: Missing test: laser blocked, a wall between a Roost Gazer and her stops its shots; src/mobs/mobs.js (gzSight, laserSolid)
- [ ] (C261207) tests: Missing test: dead pieces and restart, a beaten mob's pieces vanish after 3 s and mobs come back on restart; src/mobs/mobs.js (killMob, resetMobs)
- [ ] (C261208) tests: Missing test: hard landing tiers, a 30+ unit fall costs one heart, 60+ two, 90+ all three; src/ui/health.js "Health"
- [ ] (C261208) tests: Missing test: Breath, fully under water five bubbles show, one pops every 10 s and the last sends her back; src/ui/health.js "Breath"
- [ ] (C261208) tests: Missing test: Physics Recorder, while on every frame of play is logged and can be exported; src/ui/screens.js "Physics Recorder"
- [ ] (C261208) tests: Missing test: scoring, 100 points per tenth of a second left, doubled per heart, plus the Segs; src/ui/screens.js "The scoring"
- [ ] (C261208) tests: Missing test: Dodecadash charge bar, fills over 6 s inside the speedometer ring and shows only while the Barrier is up; src/ui/speedometer.js
- [ ] (C261208) tests: Missing test: Changes screen, the Changes button opens the version list and Back closes it; src/ui/page-body.html (bClog)
- [ ] (C261209) tests: Missing test: Level 1 (Grass Canyon, Act 1) starts as the official layout and its Map draws, as Level 2 and Level 3 are checked (tests/levels/every_way_in only checks she can run there); src/ui/screens.js bMapL1, OFFICIAL_L1.
- [ ] (C261209) tests: Missing test: the Sink on Oceana Crags' `level2` ground, standing in it costs a heart a second; src/level2/level2.js "The Sink".
- [ ] (C261209) tests: Missing test: Oceana Crags' spikes on the `level2` ground (only the Act 2 ground's are checked); src/level2/level2.js "The Crags".
- [ ] (C261209) tests: Missing test: Grass Canyon's old terrain, the Valley's cliff walls, the cave, the doorway and the mud ramp heights; src/level1/level1.js sections.
- [ ] (C261209) tests: Missing test: Level 2's water, below its surface she drowns; src/level1/goal.js "Level 2's water".
- [ ] (C261209) tests: Missing test: Paste after a reload, Ctrl+V pastes what was copied before the page was reloaded (the copy is kept in browser storage, polyrunner-pe-clip); path-editor.html copySel / pasteClip.
- [ ] (C261210) bugs: Flaky test: tests/core/relative_slope_check.py failed once ("15 Zips, already on that slope: keeps her footing") and passed on two re-runs (nightly 2026-12-10-bugs).
