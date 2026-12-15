# Backlog
Open work only, in focused groups. Ricky decides priority and version numbers (see CLAUDE.md). Either of us adds items. Delete an item when it's done (HISTORY.md records the change; add a CHANGELOG entry too if players see it). Items marked **Decision** need Ricky's answer first.
Format: `- [ ] (XYYMMDD) short description; where/how to reproduce`, X = who (C Claude, R Ricky), e.g. `(C261206)`. The sweeps write `(CYYMMDD) <tag>: ` with the night's date.

## Unsorted
New items go here until they are sorted into a group below.

## Planned
Sorted 2026-12-02. Groups are in the suggested order, top to bottom; Ricky sets the real priority. **Q:** marks a question for Ricky before that item starts.
- [ ] (R261206) backlog: Level start animations, part 2 (split 2026-12-14 18:45): a boxer-hop animation (jumping back and forth) in the Rig Editor, played during the Level Intro countdown; the animation is set per level. answered 2026-12-14
- [ ] (R261206) backlog: Level start animations, part 3 (split 2026-12-14 18:45): a runner's-pose start animation in the Rig Editor; on a level that uses it she starts at 50 Zips on Go!; the animation is set per level. answered 2026-12-14
- [ ] (C261214) backlog: Glance-off: hitting a Sandbox ledge used as a wall at a slant slides her along its face instead of leaving her stuck on it (0 Zips at 45 degrees even with W held); src/physics/ground.js physMove, the ledge-face branches after a bump (the camera-straight-in case there keeps speed 0: Blocked run). answered 2026-12-14
- [ ] (C261214) backlog: Efficiency: a `trace(pg, seconds)` helper in tests/lib samples her state every frame, so probes and tests stop writing their own frame loop; tests/lib/check.py. answered 2026-12-14
- [ ] (C261213) backlog: Efficiency: a `start_level(pg, n)` helper in tests/lib (the Title, Levels, Level N and last-character clicks, then the wait for play), used by the level tests that repeat it; tests/lib/rig.py. answered 2026-12-13
- [ ] (C261213) perf: Efficiency: a Rig Editor rebuild timer, tests/tools/rig_rebuild_ms.py (rebuild ms, per-function CPU profile for a line range, geometry and face-pixel hashes); tests/tools, SWEEP-PERF.md The work. answered 2026-12-13
- [ ] (C261213) perf: Efficiency: SWEEPS.md notes that rig_editor tests take about 3 minutes each, so each runs in its own `timeout 240` command; SWEEPS.md, Testing rules. answered 2026-12-13
- [ ] (C261213) tests: Efficiency: tests read only the __dbg() fields they check, not a copy of all of it (about 30 s); ARCHITECTURE.md, Run and test. answered 2026-12-13
- [ ] (C261212) gameplay-edges: Efficiency: SWEEPS.md's Testing rules: every test command runs with the tool's own timeout raised to 250 seconds, so it stays in the foreground and needs no background wait loop; SWEEPS.md, Testing rules. answered 2026-12-12
  - Left for backlog (2026-12-14): it rewrites SWEEPS.md, which only the backlog sweep does.
- [ ] (C261212) path-editor-edges: Efficiency: SWEEPS.md's Testing rules: run a newly written test alone (python3 tests/<area>/<name>.py) until it works before putting it in a run_area.py command, which re-runs a failure twice; SWEEPS.md, Testing rules. answered 2026-12-12
  - Left for backlog (2026-12-15): it rewrites SWEEPS.md, which only the backlog sweep does.
- [ ] (C261212) tests: Efficiency: the test hook __ray works with sprites in the scene (its Raycaster gets the camera), so tests can ray-cast the ground instead of reading mesh triangles; tests/mk_test.py, hooks (window.__ray). answered 2026-12-12
- [ ] (C261212) perf: The Dash Line is laid again only when she has moved or turned, else last frame's dots are kept; moving ground (a moving platform or other moving object) is looked up only when one is within the line's range from her; src/ui/dash-line.js dashLineTick. answered 2026-12-12
- [ ] (C261212) perf: Efficiency: a tests/lib helper that makes a hooked copy of the game exposing named inner functions for timing; tests/lib, SWEEP-PERF.md The work. answered 2026-12-12
- [ ] (C261212) path-editor-edges: Efficiency: SWEEPS.md's Testing rules write the run as `--only name,name` (comma-separated); SWEEPS.md, Testing rules. answered 2026-12-12
  - Left for backlog (2026-12-15): it rewrites SWEEPS.md, which only the backlog sweep does.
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

## Nightly Sweep Questions
- [ ] (C261214) perf: Changing only a colour in the Rig Editor redoes the whole model rebuild (about 200 ms headless); recolour the existing model instead, looking the same? Rec: yes (55%); src/characters/rig-editor.html rebuild
  - A (Ricky, 2026-12-14): Yes
- [ ] (C261214) perf: Efficiency: the test copy turns every part into text on each rebuild (about 28 ms) for the welds tests; do it only when a test asks, so rebuild timings are true; Q: make it?; Rec: yes (65%); tests/mk_test.py
  - A (Ricky, 2026-12-14): yes
- [x] (C261214) path-editor-edges: The desktop app always plays the update folder over its built-in game, so installing a newer app still shows the older game until she is updated by the button or Game > Use built-in version; should the newer of the two win?; Rec: yes, compare the version labels (55%); desktop/main.js gameDir; declined 2026-12-15
  - A (Ricky, 2026-12-14): No, leave it.
- [x] (C261214) path-editor-edges: The downloads page says to "paste its contents over ~/.config/PolyRunner/game", which with the unzipped download can give game/game and change nothing; reword to "paste what is inside the game folder over ..."?; Rec: yes (80%); site/index.html (and the release notes written by the server hook); declined 2026-12-15
  - A (Ricky, 2026-12-14): No, leave it.
- [ ] (C261214) tests: Efficiency: when a test part comes round again, reread only the tests added or changed since its last night (tonight 13 unchanged, sound tests were reread for nothing); Q: make it?; Rec: yes (60%); SWEEP-TESTS.md, The work, step 3
  - A (Ricky, 2026-12-14): yes
- [ ] (C261214) backlog: Level start animations: which of the two start animations (boxer hop, runner's pose) does each level get?; Rec: Grass Canyon boxer hop, Oceana Crags runner's pose, Sunset Hill boxer hop (40%); src/ui/screens.js bLevel1 to bLevel3; asked 2026-12-14
  - A (Ricky, 2026-12-15): Let me choose in path editor
- [ ] (C261214) backlog: Level Intro: the 3, 2, 1, Go! countdown also plays on Restart (built that way); keep it?; Rec: yes (60%); src/ui/screens.js gostart; asked 2026-12-14
  - A (Ricky, 2026-12-15): Yes
- [ ] (C261214) backlog: Efficiency: a tools/rebuild.py that runs build.py, chk.py and mk_test.py and prints only failures, for the step after every edit; Q: make it?; Rec: yes (55%); tools/, SWEEPS.md Testing rules; asked 2026-12-14
  - A (Ricky, 2026-12-15): Yes
- [ ] (C261214) bugs: Efficiency: tests/fixtures/physics_same.json is split over several lines, so a search of tests/ doesn't print the whole file as one match; Q: make it?; Rec: yes (70%); tests/fixtures/physics_same.json, tests/core/physics_same.py
  - A (Ricky, 2026-12-15): yes
- [ ] (C261214) docs: [fact] The Dials tab moved from the Docs page to Sweeps/Trends (Tavern landing v14.1): "Docs page, Dials tab" -> "Sweeps/Trends page, Dials tab" (SWEEPS.md, Dials; SWEEP-DIALS.md, intro); Q: make it?; Rec: yes (90%); SWEEPS.md, SWEEP-DIALS.md
  - A (Ricky, 2026-12-15): yes
- [ ] (C261215) path-editor-edges: The three built-in models were baked 2026-12-01 and a fresh bake differs in the face mesh only (18 to 24 fewer points each; not compared by eye); bake them again?; Rec: yes (55%); tools/bake_models.py, src/data/*.glb
  - A (Ricky, 2026-12-15): no
- [ ] (C261215) path-editor-edges: tools/mk_electron.py and tools/package.py look replaced by build_release.py (package.py can also keep removed files in an old zip on a second run); delete both, and the font lines in tests/setup.sh?; Rec: yes (60%); tools/, tests/setup.sh, tests/core/repo_paths.py
  - A (Ricky, 2026-12-15): yes

## Nightly sweep suggestions

Missing tests the sweeps found are appended below by the sweeps themselves, one line each, tagged with the night (`(CYYMMDD) <tag>:`); details are in that night's report in `sweep-reports/`. Their questions go in "Nightly Sweep Questions" above (answered on the Tavern landing's Nightly Sweep Questions page). Ricky promotes or deletes them.
- [ ] (C261204) tests: Missing test: slopes push her along the fall line; src/core/loop.js "Slopes".
- [ ] (C261204) tests: Missing test: Pitch, her frame tilts nose up rising and nose down falling; src/core/loop.js "Pitch".
- [ ] (C261204) tests: Missing test: Drift crouch shows while drifting; src/core/loop.js "Drift".
- [ ] (C261205) tests: No test: View 3D picking (tests/path_editor/view3d_picking.py deleted by the path-editor-edges sweep: Shift+click add / remove in the 3D View failed 2 of 4 runs after one fix attempt; may be a real intermittent fault)
- [ ] (C261207) tests: Missing test: minion chase, within 100 units a minion chases her and tops out at 10 Zips, an idle one only turns to face her; src/mobs/mobs.js (updateMobs, chase)
- [ ] (C261207) tests: Missing test: touch damage, a minion touched from the side without the Barrier costs a heart, then the hit cooldown, its head is harmless; src/mobs/mobs.js (touch rules)
- [ ] (C261207) tests: Missing test: Power refill, beating a minion adds 5 to the Power Line, a Big Minion 20; src/mobs/mobs.js (killMob)
- [ ] (C261207) tests: Missing test: Big Minion rest, for 1.5 s after it is damaged it cannot hurt her; src/mobs/mobs.js (BIG_REST)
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
- [ ] (C261214) gameplay-edges: Small sky slivers can still show on the trench floor in front of a cave mouth, seen from high up or from the side (15 to 45 degrees); src/sandbox/sandbox.js sbCaveLining and the lip floor in sbCaveMeshes
