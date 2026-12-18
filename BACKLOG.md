# Backlog
Open work only, in focused groups. Ricky decides priority and version numbers (see CLAUDE.md). Either of us adds items. Delete an item when it's done (HISTORY.md records the change; add a CHANGELOG entry too if players see it). Items marked **Decision** need Ricky's answer first.
Format: `- [ ] (XYYMMDD) short description; where/how to reproduce`, X = who (C Claude, R Ricky), e.g. `(C261206)`. The sweeps write `(CYYMMDD) <tag>: ` with the night's date.

## Unsorted
New items go here until they are sorted into a group below.

## Planned
Sorted 2026-12-02. Groups are in the suggested order, top to bottom; Ricky sets the real priority. **Q:** marks a question for Ricky before that item starts.
- [ ] (C261205) backlog: Auto-slab for the pillar (sandbox): a normal segment within reach of a 3D segment gets a Slab Thickness on its own, so it no longer makes a solid pillar she can be lifted onto (Y 238 to 1983 in one frame); workaround meanwhile: Slab Thickness (10) by hand; src/sandbox/sandbox.js, src/physics/ground.js. Waits on the One Surface Q1 below.
- [ ] (C261211) backlog: **Q:** One Surface Q1, scope: the full plan in SURFACE-UNITE-PLAN.md now, or the auto-slab above first? Rec: the auto-slab now, the full plan when Ricky wants it (80%)
- [ ] (C261211) backlog: **Q:** One Surface Q2, feel: re-record `physics_same` and the Test Track curves once, within a tolerance, since her movement on paths changes slightly? Rec: yes, every Test Track curve within 2% (75%)
- [ ] (C261211) backlog: **Q:** One Surface Q3, ground beside a path: keep the terrain's shoulders easing up to a path's edges where it is near the ground? Rec: yes, but inside the path's width she always stands on its surface (70%)
- [ ] (C261211) backlog: **Q:** One Surface Q4, Height With Others (Supersede, Independent, Additive) compared with the path's surface instead of the height map: same meaning? Rec: keep all three as they mean now (70%)
- [ ] (C261211) backlog: **Q:** One Surface Q5, caves: Rec: they stay part of the terrain for this project (85%)
- [ ] (C261211) backlog: **Q:** One Surface Q6, saved data: Rec: no migration; the frozen keys `p3`, `pt0`, `pitch`, `sw`, `hx` keep their meaning (90%)
- [ ] (C261211) backlog: One Surface phases (Ricky starts them; not for the sweeps), plan in SURFACE-UNITE-PLAN.md: 0 baselines (tests); 1 one ground query `surfaceAt` (sandbox, physics; no change in play); 2 paths leave the height map, a deck on every level (sandbox; fixes the pillar); 3 Surface Run on every path (physics); 4 objects and mobs on surfaces (sandbox, mobs; closes C261205 mobs on 3D segments); 5 one segment kind in the Path Editor (takes in R261205 Rise field); 6 cleanup (`wl`, `dsk`).
  - Parked by Ricky (2026-12-13): bring up again on or after Friday 2026-12-18.

### 1. Movement
- [ ] (R261129) backlog: Paths should accept any slope value up to 360 degrees. 180 would be fully upside down. (Large, in stages: Slope Angle is capped at ±85° and Bank at ±90°, and the ground is a height map; wall paths' tilted-plane handling would grow into a stick-to-the-path system.) Ricky (2026-12-03): Slope Angle and Bank together. No stick speed upside down: passing vertical she keeps her speed as a stick budget that drains at gravity's rate (straight up at 80 Zips -> sticks as long as gravity takes to stop an 80 Zips climb in the air), then falls off. (Left for One Surface, Ricky 2026-12-13.)

- [ ] (C261205) backlog: Surface Run: a wall whose low edge is under the ground (a bank past 80° on a path at ground level) can catch her again from the ground at its foot and take nearly all her speed (seen with an 85° wall at ground level; raised walls are fine). (Left for One Surface, Ricky 2026-12-13.)
- [ ] (C261205) backlog: Surface Run: mobs are not on 3D segments (they treat a wall's face as a wall); hearts, checkpoints and wind on 3D segments are not placed along the surface yet (Segs are). (Left for One Surface, Ricky 2026-12-13.)

### 2. Game flow
- [ ] (R261206) backlog: Level progression, levels locked to one character; best rank, high score, and bonus goal tracking (Dev Mode can skip the locks). Ricky starts it; not for the sweeps. Plan in PROGRESSION-PLAN.md: 1 data (`char` and `bonus` layout keys, `pr_progress`); 2 locks on Level Select; 3 saving bests on Level Cleared; 4 bonus goals (sandbox, Path Editor); 5 Dev Mode switches (Unlock All Levels, Play As Any Character, Reset Progress).
  - Parked by Ricky (2026-12-13): bring up again on or after Friday 2026-12-18.
- [ ] (C261211) backlog: **Q:** Progression Q1, "locked to one character": one fixed character per level, set in its layout? Rec: yes; Grass Canyon is Molly, Ricky sets Oceana Crags and Sunset Hill (75%)
- [ ] (C261211) backlog: **Q:** Progression Q2, what unlocks a level: Rec: clearing the one before it at any rank; Grass Canyon starts open (70%)
- [ ] (C261211) backlog: **Q:** Progression Q3, what sets a rank: Rec: today's rank from the score; the best rank is the best score's rank (80%)
- [ ] (C261211) backlog: **Q:** Progression Q4, what a score counts: Rec: today's formula (clock, hearts, Segs); a bonus goal gives a star, not points (65%)
- [ ] (C261211) backlog: **Q:** Progression Q5, what a bonus goal is: Rec: one per level from a short list: all Segs, no damage taken, under a set time, every target broken (60%)
- [ ] (C261211) backlog: **Q:** Progression Q6, which runs count: Rec: none with Invulnerable on, a changed built-in dial, Unlock All Levels, or a character other than the level's own (80%)
- [ ] (C261211) backlog: **Q:** Progression Q7, where progress is kept: Rec: this browser only for now; Tavern Account sync is a later item (75%)
- [ ] (C261211) backlog: **Q:** Progression Q8, hiding Dev Mode from players: Rec: not part of this plan; Dev Mode stays open (70%)

## Backburner
Parked by Ricky. Not part of backlog reviews: skip this section and never bring these up unless Ricky does first.
- [ ] (R261129) backlog: Pathfinder (Dev Mode): plays a level at its true fastest (or within a few seconds) to set rank times and find unintended shortcuts. Backburner; plan in PATHFINDER-PLAN.md.

## Built on Nightly-backlog (not yet published)
- [x] (C261216) tests: Remove the unused Drift lowering of her body; on Nightly-backlog; tests/core/drift_crouch.py
- [x] (C261216) tests: Efficiency: correct the code comment about coasting (Steering comment, loop.js); on Nightly-backlog; comment only
- [x] (C261217) bugs: Surface Run's wall bump reads the Bump dials (srBump); on Nightly-backlog; tests/sandbox/wall_path_surface_run.py

- [x] (C261216) path-editor-edges: Missing test: each shipped level file opens in the Path Editor and saves back with nothing lost beyond heading becoming rot and the ignored trapped; tests/path_editor, src/data/*.json; on Nightly-path-editor-edges

## Nightly Sweep Questions
- [ ] (C261216) perf: Efficiency: take the slice reading out of the sweeps' "What a night does" steps 2 and 3 and the "Next slice" state (SWEEPS.md, the sweep files); it was answered yes, but it is unclear what a code sweep's share should be instead (whole set each night? a rotating focus?) and it rewrites SWEEPS.md and six sweep files. Q: what replaces the slice?; Rec: keep the slice for choosing what to fix, but stop requiring a full read of it (60%); SWEEPS.md steps 2 and 3; asked 2026-12-18
- [ ] (C261216) gameplay-edges: The thin sky slit low beside a cave mouth: answered yes to a new backing wall behind the trench sides, but a wall is level geometry that must be seen on screen and the sweeps run no render. Q: build it in a session, or describe the wall (height, material, how far along the trench)?; Rec: a session builds it (70%); src/sandbox/sandbox.js sbCaveLining, sbCaveMeshes; asked 2026-12-18
- [x] (C261214) path-editor-edges: The desktop app always plays the update folder over its built-in game, so installing a newer app still shows the older game until she is updated by the button or Game > Use built-in version; should the newer of the two win?; Rec: yes, compare the version labels (55%); desktop/main.js gameDir; declined 2026-12-15
  - A (Ricky, 2026-12-14): No, leave it.
- [x] (C261214) path-editor-edges: The downloads page says to "paste its contents over ~/.config/PolyRunner/game", which with the unzipped download can give game/game and change nothing; reword to "paste what is inside the game folder over ..."?; Rec: yes (80%); site/index.html (and the release notes written by the server hook); declined 2026-12-15
  - A (Ricky, 2026-12-14): No, leave it.
- [x] (C261215) path-editor-edges: The three built-in models were baked 2026-12-01 and a fresh bake differs in the face mesh only (18 to 24 fewer points each; not compared by eye); bake them again?; Rec: yes (55%); tools/bake_models.py, src/data/*.glb; declined 2026-12-16
  - A (Ricky, 2026-12-15): no
  - A (Ricky, 2026-12-18): yes

- [ ] (C261218) bugs: The Barrier's bounce off the ground never shakes the camera: the code asks for a shake of min(0.3, vy*0.004) but vy is negative on a bounce, so the shake is ignored (shake keeps only larger values). Should it shake by the size of the fall (-vy*0.004, up to 0.3)? Q: make it?; Rec: yes (60%); src/physics/ground.js, the ballOn bounce line
- [ ] (C261218) bugs: The bump comment in physMove says a bump costs speed "once every quarter second" but BUMP_COOL is 1 second (and a later comment says a full second). Q: fix the comment to "once a second"?; Rec: yes (90%); src/physics/ground.js, 'A collision no longer stops her'

## Nightly sweep suggestions

Missing tests the sweeps found are appended below by the sweeps themselves, one line each, tagged with the night (`(CYYMMDD) <tag>:`); details are in that night's report in `sweep-reports/`. Their questions go in "Nightly Sweep Questions" above (answered on the Tavern landing's Nightly Sweep Questions page). Ricky promotes or deletes them.
- [ ] (C261205) tests: No test: View 3D picking (tests/path_editor/view3d_picking.py deleted by the path-editor-edges sweep: Shift+click add / remove in the 3D View failed 2 of 4 runs after one fix attempt; may be a real intermittent fault)
- [ ] (C261207) tests: Missing test: touch damage, a minion touched from the side without the Barrier costs a heart, then the hit cooldown, its head is harmless; src/mobs/mobs.js (touch rules)
- [ ] (C261207) tests: Missing test: Wind on mobs, Wind pushes mobs (idle ones too) but cannot blow one up a wall; src/mobs/mobs.js (mobWind)
- [ ] (C261207) tests: Missing test: mobs keep apart, two mobs chasing her do not overlap; src/mobs/mobs.js (keep each other apart)
- [ ] (C261207) tests: Missing test: laser blocked, a wall between a Roost Gazer and her stops its shots; src/mobs/mobs.js (gzSight, laserSolid)
- [ ] (C261207) tests: Missing test: dead pieces and restart, a beaten mob's pieces vanish after 3 s and mobs come back on restart; src/mobs/mobs.js (killMob, resetMobs)
- [ ] (C261208) tests: Missing test: hard landing tiers, a fall past each landing height costs one more heart (the heights are a stat: read them from landFall, don't fix them in the test); src/ui/health.js landFall
- [ ] (C261208) tests: Missing test: Breath, fully under water five bubbles show, one pops every 10 s and the last sends her back; src/ui/health.js "Breath"
- [ ] (C261208) tests: Missing test: Physics Recorder, while on every frame of play is logged and can be exported; src/ui/screens.js "Physics Recorder"
- [ ] (C261208) tests: Missing test: scoring, 100 points per tenth of a second left, doubled per heart, plus the Segs; src/ui/screens.js "The scoring"
- [ ] (C261208) tests: Missing test: Dodecadash charge bar, fills over 6 s inside the speedometer ring and shows only while the Barrier is up; src/ui/speedometer.js
- [ ] (C261208) tests: Missing test: Changes screen, the Changes button opens the version list and Back closes it; src/ui/page-body.html (bClog)
- [ ] (C261209) tests: Missing test: Grass Canyon's old terrain, the Valley's cliff walls, the cave, the doorway and the mud ramp heights; src/level1/level1.js sections.
- [ ] (C261209) tests: Missing test: Level 2's water, below its surface she drowns; src/level1/goal.js "Level 2's water".
- [ ] (C261209) tests: Missing test: Paste after a reload, Ctrl+V pastes what was copied before the page was reloaded (the copy is kept in browser storage, polyrunner-pe-clip); path-editor.html copySel / pasteClip.
- [ ] (C261214) tests: Missing test: Jumping Ramp, running off it launches her and a jump in its checkered last stretch gives a Style Boost; src/sandbox/sandbox.js ramps
- [ ] (C261214) tests: Missing test: a sign stamp stands in the game as a post and board carrying its text; src/sandbox/sandbox.js "Signs"

## Bugs
- [ ] (C261217) tests: `tools/weld_report.py` on Nightly-backlog failed at c317c4c (IndexError: list index out of range)
- [ ] (C261217) tests: `rig_editor/reset_part_points.py` on Nightly-backlog failed at c317c4c (SOME FAILED (2 of 4): the forearm's moved point is back, no errors)
- [ ] (C261217) tests: `path_editor/split_undo.py` on Nightly-path-editor-edges failed at 96627e9 (TypeError: '<' not supported between instances of 'int' and 'NoneType')
- [ ] (C261218) tests: `core/intro_breath.py` on Nightly-gameplay-edges failed at 6481ff8 (SOME FAILED (2 of 3): the intro is counting, under water but waiting for Go!, the breath has not started to run down)
- [ ] (C261218) tests: `path_editor/level_files.py` on Nightly-path-editor-edges failed at 149c43f (SOME FAILED (3 of 16): grass-canyon: opening the saved text again gives it back identical, oceana-crags: opening the saved text again gives it back identical, t)
