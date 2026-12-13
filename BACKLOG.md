# Backlog
Open work only, in focused groups. Ricky decides priority and version numbers (see CLAUDE.md). Either of us adds items. Delete an item when it's done (HISTORY.md records the change; add a CHANGELOG entry too if players see it). Items marked **Decision** need Ricky's answer first.
Format: `- [ ] (XYYMMDD) short description; where/how to reproduce`, X = who (C Claude, R Ricky), e.g. `(C261206)`. The sweeps write `(CYYMMDD) <tag>: ` with the night's date.

## Unsorted
New items go here until they are sorted into a group below.

## Planned
Sorted 2026-12-02. Groups are in the suggested order, top to bottom; Ricky sets the real priority. **Q:** marks a question for Ricky before that item starts.
- [ ] (C261212) backlog: Efficiency: a `hurt_flashes(pg)` helper in tests/lib counts the hurt flashes; tests/mobs/pyrarmor_laser.py and zero_touch.py use it in place of their own MutationObserver line; tests/lib/check.py. answered 2026-12-12
- [ ] (C261212) bugs: The pause menu's Checkpoints screen lists only the checkpoints reached this run; Dev Mode's list keeps them all; showScreen('cps') and cpFill, src/ui/menu-wiring.js; spawnAt, src/core/spawn.js. answered 2026-12-12
- [ ] (C261212) bugs: Efficiency: tools/reslice.py counts <style> blocks and plain markup at a fraction of their size, so a code slice holds more code; tools/reslice.py. answered 2026-12-12
- [ ] (C261212) perf: The Tavern Account's sign-in library starts just after the first frame (requestIdleCallback), not at start-up (about 28 ms before the first frame); the Tavern Account button appears a moment later; src/ui/tavern-account.js, the IIFE at the top. answered 2026-12-12
- [ ] (C261212) perf: Efficiency: SWEEP-PERF.md says a speed-up is kept or dropped from an A/B of the real function in the before and after builds, never from a copy of the code timed on its own; SWEEP-PERF.md The work. answered 2026-12-12
- [ ] (C261212) gameplay-edges: The Physics Recorder's Export button refreshes its frame count about once a second while recording; src/ui/screens.js, physRecTick and setPhysRec. answered 2026-12-12
- [ ] (C261212) gameplay-edges: Efficiency: SWEEPS.md's Testing rules: every test command runs with the tool's own timeout raised to 250 seconds, so it stays in the foreground and needs no background wait loop; SWEEPS.md, Testing rules. answered 2026-12-12
- [ ] (C261212) path-editor-edges: A layout file's Width is held to 2-40 on load, and a number given as text reads as 0, as the boxes do (Load From Box and the game); path-editor.html $('load').onclick ~1442, src/sandbox/sandbox.js ~135. answered 2026-12-12
- [ ] (C261212) path-editor-edges: Efficiency: SWEEPS.md's Testing rules: run a newly written test alone (python3 tests/<area>/<name>.py) until it works before putting it in a run_area.py command, which re-runs a failure twice; SWEEPS.md, Testing rules. answered 2026-12-12
- [ ] (C261212) tests: Efficiency: the test hook __ray works with sprites in the scene (its Raycaster gets the camera), so tests can ray-cast the ground instead of reading mesh triangles; tests/mk_test.py, hooks (window.__ray). answered 2026-12-12
- [ ] (C261212) bugs: Toxic ground's heart loss is clamped at 0 like the other damage paths, so at half a heart her health never reads -0.5 before she is sent back; src/sandbox/sandbox.js toxic ground (~1504, 1513, 1519). answered 2026-12-12
- [ ] (C261212) bugs: Efficiency: run_area.py shows the failing test's own file and line, not only Playwright's last line; tests/run_area.py failure summary. answered 2026-12-12
- [ ] (C261212) perf: The Dash Line is laid again only when she has moved or turned, else last frame's dots are kept; moving ground (a moving platform or other moving object) is looked up only when one is within the line's range from her; src/ui/dash-line.js dashLineTick. answered 2026-12-12
- [ ] (C261212) perf: Efficiency: a tests/lib helper that makes a hooked copy of the game exposing named inner functions for timing; tests/lib, SWEEP-PERF.md The work. answered 2026-12-12
- [ ] (C261212) gameplay-edges: Escape acts as each screen's Back button on the Characters, Changelog, Dev Tools, Saves, Physics and Pick a Character screens; src/core/input.js (Escape line), src/ui/menu-wiring.js. answered 2026-12-12
- [ ] (C261212) gameplay-edges: The Health card's hearts wrap to a second row after 4, so 6 or more hearts in a narrow window stay on screen; src/ui/page-head.html (#hp). answered 2026-12-12
- [ ] (C261212) path-editor-edges: A placed stamp's X and Z boxes are held to -99999 to 99999 like every other box; path-editor.html, applyOk (~1139). answered 2026-12-12
- [ ] (C261212) path-editor-edges: Efficiency: SWEEPS.md's Testing rules write the run as `--only name,name` (comma-separated); SWEEPS.md, Testing rules. answered 2026-12-12
- [ ] (C261208) bugs: Heading hook, part 2 (split 2026-12-11-backlog): the sandbox and ui tests set her heading with `__setHd` in place of `__hd(v)` (which never set it: tests/sandbox/wall_path_surface_run.py, fstep_clock.py, ui/camera_follow.py); a test that then fails because it relied on the unset heading is set up to test what it says, as the core tests were; tests/sandbox, tests/ui.
- [ ] (C261208) bugs: Heading hook, part 3 (split 2026-12-11-backlog): the same for the characters and rig_editor tests (star_throw, pyrarmor, star_tunnel, wall_climb, punch, comet, drift_preview, brass_page); tests/characters, tests/rig_editor.
- [ ] (R261206) backlog: Faceplant instead of damage: a collision below half her Collision Box Height that would cost a heart today (50 Zips straight into it, outside the Barrier) faceplants her instead, and she carries on over the surface; on ledge lips and too-steep slopes curving into gentler ground (e.g. 80° into 20°); src/physics/ground.js physMove bumps, phys.bumpHurt. answered 2026-12-11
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
- [ ] (C261205) Auto-slab for the pillar (sandbox): a normal segment within reach of a 3D segment gets a Slab Thickness on its own, so it no longer makes a solid pillar she can be lifted onto (Y 238 to 1983 in one frame); workaround meanwhile: Slab Thickness (10) by hand; src/sandbox/sandbox.js, src/physics/ground.js. Waits on the One Surface Q1 below.
- [ ] (C261211) **Q:** One Surface Q1, scope: the full plan in SURFACE-UNITE-PLAN.md now, or the auto-slab above first? Rec: the auto-slab now, the full plan when Ricky wants it (80%)
- [ ] (C261211) **Q:** One Surface Q2, feel: re-record `physics_same` and the Test Track curves once, within a tolerance, since her movement on paths changes slightly? Rec: yes, every Test Track curve within 2% (75%)
- [ ] (C261211) **Q:** One Surface Q3, ground beside a path: keep the terrain's shoulders easing up to a path's edges where it is near the ground? Rec: yes, but inside the path's width she always stands on its surface (70%)
- [ ] (C261211) **Q:** One Surface Q4, Height With Others (Supersede, Independent, Additive) compared with the path's surface instead of the height map: same meaning? Rec: keep all three as they mean now (70%)
- [ ] (C261211) **Q:** One Surface Q5, caves: Rec: they stay part of the terrain for this project (85%)
- [ ] (C261211) **Q:** One Surface Q6, saved data: Rec: no migration; the frozen keys `p3`, `pt0`, `pitch`, `sw`, `hx` keep their meaning (90%)
- [ ] (C261211) One Surface phases (Ricky starts them; not for the sweeps), plan in SURFACE-UNITE-PLAN.md: 0 baselines (tests); 1 one ground query `surfaceAt` (sandbox, physics; no change in play); 2 paths leave the height map, a deck on every level (sandbox; fixes the pillar); 3 Surface Run on every path (physics); 4 objects and mobs on surfaces (sandbox, mobs; closes C261205 mobs on 3D segments); 5 one segment kind in the Path Editor (takes in R261205 Rise field); 6 cleanup (`wl`, `dsk`).

### 1. Movement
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

## Built on Nightly-backlog (not yet published)
- [x] (C261205) backlog: Terminal Velocity on Slopes holds gravity's part only going downhill; a climb is never held; a stop starts it over; tests/core/terminal_velocity.py
- [x] (C261206) backlog: Oceana Crags' four comments match the code (first straight 70, 500 west to X 0 Z 1000, no Tunnel, Sink about 350 across); comments only
- [x] (C261206) backlog: Sandbox grids keep their range of filled cells, so lookups skip empty ones (Oceana Crags starts in 3.1 s, was 5.5 s); tests/sandbox/sparse_grid.py
- [x] (C261206) backlog: Loading a layout frees the old layout's geometry, keeping any the scene still shares; tests/sandbox/layout_free.py

## Nightly Sweep Questions
- [ ] (C261212) docs: [fact] ARCHITECTURE.md still names the old GitHub workflow: "The workflow replaces the files of a release with the same label" -> "The release hook rebuilds the files of a release with the same label"; Q: make it?; Rec: yes (90%); ARCHITECTURE.md, Branches and versions; asked 2026-12-13
  - A (Ricky, 2026-12-13): yes
- [ ] (C261212) docs: [fact] HANDOFF.md Done doesn't list v218.1: add "v218.1 (published 2026-12-11): the six `Nightly-*` branches merged."; update "Last updated"; Q: make it?; Rec: yes (85%); HANDOFF.md, Done; asked 2026-12-13
  - A (Ricky, 2026-12-13): yes
- [ ] (C261212) docs: [decision] CLAUDE.md gives `poly-runner.html` as 3.4 MB; it is 6.2 MB: "(3.4 MB, generated, committed)" -> "(about 6 MB, generated, committed)"; Q: make it?; Rec: yes (70%); CLAUDE.md, Project; asked 2026-12-13
  - A (Ricky, 2026-12-13): Remove the reference to its exact size.
- [ ] (C261213) backlog: R261129 (paths accept any slope up to 360 degrees) and the two C261205 Surface Run items under Planned, 1. Movement, all sit inside the One Surface plan (phases 3 and 4), which you start: should the sweeps leave them for it?; Rec: yes, leave them for One Surface (80%); BACKLOG.md Planned, 1. Movement; SURFACE-UNITE-PLAN.md; asked 2026-12-13
  - A (Ricky, 2026-12-13): yes, leave them for One Surface
- [ ] (C261213) backlog: Efficiency: a `start_level(pg, n)` helper in tests/lib (the Title, Levels, Level N and last-character clicks, then the wait for play), used by the level tests that repeat it; Q: make it?; Rec: yes (60%); tests/lib/rig.py; asked 2026-12-13
  - A (Ricky, 2026-12-13): yes
- [ ] (C261213) bugs: Efficiency: the Rig Editor test hook (__rigdbg) also exposes hold, holdT, takeSettings and the Comet / Brass defaults (DEFC, DEFB), so a sweep can check stat limits without copying the source; Q: make it?; Rec: yes (70%); tests/mk_test.py, the __rigdbg hook
  - A (Ricky, 2026-12-13): yes
- [ ] (C261213) perf: Make the Rig Editor's drawn-face canvas a CPU canvas (willReadFrequently), so a Face-stat edit's rebuild skips the GPU readback (about 75 ms headless, likely less on a real GPU)? The face's edge pixels shift slightly (antialiasing), and Molly's saved face too after the next Save to game; Rec: no (65%); src/characters/rig-editor.html faceSheet
  - A (Ricky, 2026-12-13): no
- [ ] (C261213) perf: Efficiency: commit a Rig Editor rebuild timer as tests/tools/rig_rebuild_ms.py (rebuild ms, per-function CPU profile for a line range, geometry and face-pixel hashes) so perf nights don't rewrite one; Q: make it?; Rec: yes (75%); tests/tools, SWEEP-PERF.md The work
  - A (Ricky, 2026-12-13): yes
- [ ] (C261213) perf: Efficiency: note in SWEEPS.md that rig_editor tests take about 3 minutes each, so each runs in its own `timeout 240` command; Q: make it?; Rec: yes (70%); SWEEPS.md, Testing rules
  - A (Ricky, 2026-12-13): yes
- [ ] (C261213) docs: [fact] HANDOFF.md misses v218.5 and its Next step 1 is built: Done, add "v218.5 (published 2026-12-12 with the Publish button): `next` and five `Nightly-*` branches merged."; Next steps, drop 1 ("fix Terminal Velocity on Slopes", built on `Nightly-backlog` 2026-12-13); update "Last updated"; Q: make it?; Rec: yes (85%); HANDOFF.md, Done and Next steps
  - A (Ricky, 2026-12-13): yes
- [ ] (C261213) gameplay-edges: Efficiency: a `paste(settings)` helper on the Rig test harness (fills Apply Pasted Settings, clicks it, waits for the rebuild), used by pasted_settings, ringlet_limits and the sweeps' probes in place of their own line; Q: make it?; Rec: yes (65%); tests/lib/rig.py
  - A (Ricky, 2026-12-13): yes

## Nightly sweep suggestions

Missing tests the sweeps found are appended below by the sweeps themselves, one line each, tagged with the night (`(CYYMMDD) <tag>:`); details are in that night's report in `sweep-reports/`. Their questions go in "Nightly Sweep Questions" above (answered on the Tavern landing's Nightly Sweep Questions page). Ricky promotes or deletes them.
- [ ] (C261204) tests: Missing test: mud ramp, below 30 Zips she can't grip, turns round and slides back down; src/core/loop.js "The mud ramp".
- [ ] (C261204) tests: Missing test: glance-off collisions, a wall hit slides her along it instead of stopping her; src/core/loop.js (~line 223).
- [ ] (C261204) tests: Missing test: slopes push her along the fall line; src/core/loop.js "Slopes".
- [ ] (C261204) tests: Missing test: Pitch, her frame tilts nose up rising and nose down falling; src/core/loop.js "Pitch".
- [ ] (C261204) tests: Missing test: Drift crouch shows while drifting; src/core/loop.js "Drift".
- [ ] (C261205) No test: View 3D picking (tests/path_editor/view3d_picking.py deleted by the path-editor-edges sweep: Shift+click add / remove in the 3D View failed 2 of 4 runs after one fix attempt; may be a real intermittent fault)
- [ ] (C261206) tests: Missing test: Strafe streaks, would check the light lines appear during a sidestep and are gone 0.3 s after; src/characters/strafe-streaks.js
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
- [ ] (C261209) tests: Missing test: Level 1 (Grass Canyon, Act 1) starts as the official layout and its Map draws, as Level 2 and Level 3 are checked (tests/levels/every_way_in only checks she can run there); src/ui/screens.js bMapL1, OFFICIAL_L1.
- [ ] (C261209) tests: Missing test: the Sink on Oceana Crags' `level2` ground, standing in it costs a heart a second; src/level2/level2.js "The Sink".
- [ ] (C261209) tests: Missing test: Oceana Crags' spikes on the `level2` ground (only the Act 2 ground's are checked); src/level2/level2.js "The Crags".
- [ ] (C261209) tests: Missing test: Grass Canyon's old terrain, the Valley's cliff walls, the cave, the doorway and the mud ramp heights; src/level1/level1.js sections.
- [ ] (C261209) tests: Missing test: Level 2's water, below its surface she drowns; src/level1/goal.js "Level 2's water".
- [ ] (C261209) tests: Missing test: Paste after a reload, Ctrl+V pastes what was copied before the page was reloaded (the copy is kept in browser storage, polyrunner-pe-clip); path-editor.html copySel / pasteClip.
