# Glossary

One source of truth for the game's words. Use these terms, spelled this way, in the game's text, the CHANGELOG, code comments, docs and commit messages. Ricky owns the names.

- **proposed** marks a term Ricky has not confirmed yet. Claude proposes where the repo disagrees with itself; the mark goes when Ricky confirms. Every term here is confirmed today.
- Labels: every label in the UI is in Title Case: buttons, tabs, panels, menu items, stat names, field names and option names (Big Minion, Pressure Plate, Seg Chain, Left Arm Raise). Small words stay lowercase (a, an, the, and, but, or, for, at, by, in, of, on, to, per) unless first; the word after a colon is capitalized; each part of a hyphenated word is (Side-to-Side). Not changed: anything in parentheses, units, tooltips (`title=`), placeholders, messages, hints and sentences. A label built from pieces goes through `tcLabel` (in the Rig Editor code). Stat keys (`Foot.len`) and file keys (`'Poly Runner rig settings'`) are not labels.
- Add a term here in the same change that introduces it. Numbers (speeds, costs, cooldowns, sizes) live in the game and the Rig Editor, never here, so they can't go stale.
- "Code" cells name the identifiers to search for.

## Say this, not that
| Say | Not | Why |
|---|---|---|
| Poly Runner | Poly Run, Polyrunner, PolyRun | the game's name everywhere players see it; old spellings survive only in frozen names (below) and old log lines |
| Seg | segment (for the collectible) | a segment is a piece of a path |
| segment | Seg (for a path piece) | see above |
| Barrier | ball, shell, Hedron Barrier | one name; the Controls screen says Barrier |
| stamp | object, element | the Path Editor's word for something placed |
| mob (any kind); minion, Big Minion, Roost Gazer (the kinds) | enemy, enemies | everywhere: text, comments and code names. See Mobs |
| character | runner (for Molly, Comet or Brass) | "runner" is part of the game's name |
| tile | square | TILE is 2 units |
| stat, stats | dial, dials | the Rig Editor has a Stats panel and no panel of dials |
| saved / shipped / built-in | custom, default, baked-in (see Settings) | three distinct places |
| Zips | u/s, units per second (in anything players read) | speeds are shown in Zips |

## The game and the people
| Term | Meaning | Code / notes |
|---|---|---|
| Poly Runner | the game | the game file is `poly-runner.html` (was `checker-run.html` until 2026-11-24) |
| Molly | the main character | `CHAR = 'molly'` |
| Comet | the second character: no Strafe, no Barrier; has Star Throw, Hover and Fly | `CHAR = 'comet'` |
| Brass | the third character (v210): yellow, twice Molly's size (collision box too), top speed 70 Zips over 12 s; no Strafe, Runner's Pose, Barrier or Dodecadash; Punch (Q/E); Pyrarmor (2). Her own colour (`brass.cTheme`) tints her Power Line, Segs, charge bar and spawn glow | `CHAR = 'brass'`, `isBrass`, `BRASS_DEF`, `brassRig`, `brassGlb` |
| character | Molly, Comet or Brass; picked on Character Select | `CHAR`, `CHARS`, `setChar`, `loadCharModel`, `pr_char` |
| Character Select | the screen after choosing a level where you pick who runs it; the last pick is marked and focused | `scr-pickchar`, `pickThen`, `__pickChar`, `pcLast` |
| Ricky | builds the levels; Claude builds the tools and mechanics | CLAUDE.md |

## Units and space
| Term | Meaning | Code / notes |
|---|---|---|
| unit (u) | the base length | |
| tile | 2 units. Players' text says "tile", never "square" | `TILE` |
| Zip | the speed unit: 1 Zip = 2 u/s, so one tile a second. Gravity is also in Zips (per second) | |
| True Y | height measured from where her feet are at the start of the path | `yAbs`, `B.y0`, `o.T = ya + y0` |
| world offsets | each level sits at its own x offset so levels never overlap | `L2_X`, `L3_X` |

## Levels and the world
| Term | Meaning | Code / notes |
|---|---|---|
| level | a place you play. Level 1 Grass Canyon, Level 2 Oceana Crags, Level 3 Sunset Hill (all Act 1). In code, `level` is 3 for any loaded layout, official or Sandbox | |
| Act | a part of a level; Level Select lists "Grass Canyon, Act 1". Only Act 1 exists | |
| Level Select | the screen that lists the levels, with View Map beside each | |
| Map | the WORLD MAP overview of a level, opened by View Map | `scr-map` |
| Sandbox | a level built from a Path Editor layout that is not an official level (Dev Mode, saved sandboxes), and the engine every official level plays on | `sbBuild`, `sb*`, `sbHash`, `sbNear` |
| layout | a Path Editor document: the path, the stamps and the terrain, saved as JSON. Never "map" or "level file" | `OFFICIAL_L1` (Grass Canyon), `OFFICIAL_L2` (Oceana Crags), `OFFICIAL_L3` (Sunset Hill) |
| path | the line of straights and arcs a layout is built around | `B.samples` |
| segment | one straight or arc of a path (not a Seg) | |
| Ground | a layout's terrain, picked in the Path Editor's Ground list: Flat Patchy Grass, Grass Canyon's / Oceana Crags' Generated Terrain, Bumpy Grass, Open Ocean, Crags, Giant Hill, Sunset Hill | `terrain`: '', `level1`, `level2`, `grass`, `ocean`, `crags`, `giant`, `sunset` |
| Sunset Hill (ground) | the Giant Hill's footprint with slopes that wander between almost flat and about 45 degrees, Ravines, its own trees up to the Treeline, and the sunset sky. Also the stage name (Sunset Hill, Act 1) | `sunset`, `shBase`, `shTable`, `skyDome` |
| Ravine | a winding steep-walled channel carved through Sunset Hill's ground; it cuts through a path rather than being bridged (a floating piece can span it) | `shRavine`, `shCut` |
| Relative Slope Check | running at 10 Zips or more, open ground counts as too steep (she cannot run onto it, or loses her footing on it) only when it is more than CLIMB_SLOPE's angle (~46°) steeper than the slope she is running on (smoothed), with no upper limit, and only for a steep surface at least a unit wide measured along it (a lip or step under a unit is a wall as before; `slopeWide`); slower, standing or landing, it is judged from level ground. Never stricter than from level ground | `STEEP_REL_MIN`, `tooSteep(x, z, rx, rz)`, `climbRise`, `slopeWide`, `sgx` / `sgz` |
| Physics Engine | the area where every movement formula lives (PHYSICS.md); the character stats are its inputs. Phase 2 (v215): the slope, speed, fall line, steering and air rules, the movement constants and the slope helpers, called from `loop.js` | `src/physics/dials.js`, `src/physics/physics.js`: `physSlope`, `physSpeed`, `physFallLine`, `physSteer`, `physAir`, `PHYS` |
| Engine Calls | the one way anything outside the Physics Engine changes her speed, vy or heading (phase 7a); the Velocity Parts still settle at the engine's next step | `physSpeedTo`, `physVyTo`, `physHeadingTo`; pushes across the ground (wind, platform carry): `physAddVel`, `physWind`, `physCarry` (physics.js); `tests/core/physics_engine.py` |
| Bump Dials | built-in dials for bumps (hitting a solid or a ledge face): speed lost, the speed into it that costs a heart, the cooldown (phase 7b) | `phys.bumpLoss`, `phys.bumpHurt`, `phys.bumpCool`; `BUMP_LOSS`, `BUMP_HURT`, `BUMP_COOL` (physics/ground.js) |
| Style Boost Dials, Mob Bump | built-in dials (phase 7d): the speed a Style Boost jump adds and the least it leaves the ramp with upward; the share of her speed kept running into a mob | `phys.styleBoost`, `phys.styleLift`, `phys.mobBump`; `STYLE_BOOST`, `STYLE_LIFT`, `MOB_BUMP` |
| Move Stats | the character moves' numbers as stats (phase 7d; Ricky: a character's move is a stat, a stamp or sandbox trait a built-in dial): Dodecadash, Runner's Pose, Faceplant, Hover Faceplant, Water Skim, Lock Heading | `stat.dashRate`, `stat.dashMax`, `stat.rpTime`, `stat.rpSpeed`, `stat.fpMin`, `stat.fpDecel`, `stat.hovFp`, `stat.skim`, `stat.lhCool`, `stat.lhTripDeg`, `stat.lhTripZips` |
| Patches as Forces | switches, off, that turn a rule which set her speed or heading directly into a force on her (phase 7e): Faceplant Skid as a Force (a friction on top of the ground's), Star Charge as a Force (charging a Star Throw brakes her; the slope still pulls), Mud as a Force (the fall line turns her instead of a spin) | `stat.fpForce`, `stat.starForce`, `phys.mudForce`; `physFaceplant`, `physMudTurn` (physics.js); `tests/core/patches_as_forces.py` |
| Barrier Bounce | the Barrier landing: it bounces back up with this share of its fall speed (a stat, Molly) | `stat.bounceKeep`, `BOUNCE_KEEP` |
| Dial Table | the Physics Engine's one list of every number its rules read: key, label, unit, range, default, which characters use it, its live value. Stat dials are the character stats; built-in dials are its constants (Dev Mode only). Phase 3 | `DIALS`, `window.__physDials` (dials.js) |
| Built-in Dial | a Dial Table row for a movement constant (`CLIMB_SLOPE`, `SCRUB`, `AIR_GRIP`...): changed only from Dev Mode's Physics panel, for this session; not saved, not per character | `phys.*` keys, `dialSet`, `dialsReset` |
| Copy Settings | the Physics panel's button: copies every dial's value now as text, the ones changed from their defaults listed first (stats marked [stat], their default being what the character ships with), with the version and character; also shown in a box below it to copy by hand | `physCopy`, `physSettingsText`, test hook `__physSettingsText` |
| Physics Readout | a Dev Mode switch: her speed, slope, pull, drive, friction, turn radius and vy under the speedometer every frame, with the limit holding her (Top Speed, Fading Drive, Past Top Speed, Uphill Floor, Terminal Velocity) | `dvphysBtn`, `#physRead`, `PHYS.lim`, `physLive` |
| Physics Panel | the Dev Mode screen (title and pause) listing the Dial Table: the built-in dials to change, the rules with their formulas and values now, the stat dials' live values | `scr-phys`, `dvphysPanel`, `dtPhys`, `PHYS_RULES` |
| Test Track | the Physics Engine's measuring course (Dev Mode title screen, phase 5): a 4,000-unit straight, 10/20/30/45° ramps up and down with flat run-outs, mud and a tailwind on the path; off it, the Circle Pad (flat, for turns), a 3-deep lake and the Drop Tower (a platform 500 up, with a wind lift); tips name each part. Its `track` key lists where each path section starts | `TEST_TRACK`, `src/data/test-track.json`, `dtTrack` |
| Physics Recorder | a Dev Mode switch (pause screen): logs every frame of play (speed, vy, the Velocity Parts, slope, pull, friction, the limit holding her, keys, position), draws the last 10 seconds above the Physics Readout; Export Recording saves the log as JSON | `dvrecBtn`, `dvrecExp`, `physRec`, `#physGraph`, `window.__physRec` |
| Physics Curves | the measured curves: scripted fixed-step runs on the Test Track for each character and mode, against what her stats say (report: `tests/tools/physics_curves.py`; test: `tests/core/physics_curves.py`) | `Curves` (tests/lib/curves.py) |
| 3D segment | a path segment with 3D on (phase 6): it pitches (Start Pitch to Pitch, any angle) and banks to any angle, and can shift sideways (Side Shift) or ride the inside of a tube (Radius, a corkscrew); not part of the height map, she runs on it with Surface Run. Its Rise is unused. Saved keys `p3`, `pt0`, `pitch`, `sw`, `hx` (frozen) | `sb3dSeg` (game), `seg3d` (Path Editor) |
| Path Frames | every path sample's own frame (phase 6b): along, up (the surface's normal) and across, from its yaw, pitch and bank; its curve `kap` | `sbFrames`, `tX..`, `uX..`, `aX..`, `kap`, `pch` |
| Surface Run | moving on a path's own surface at any angle, by where she is along it and across it: walls (a bank past 80°), 3D segments, loops. Gravity's part along the surface speeds or slows her, its part into it goes to Stick; a jump goes straight out from the surface; the surface takes away the part of her velocity into it when she lands on it. Replaced wall-running (v216) | `wallOn` (on it), `srEnter`, `srMove`, `srLeave`, `srFind`, `srFrame`, `srAdvance`, `srPose` (physics/surface.js) |
| Stick | the surface's push on her on Surface Run = speed along the path² × its curve + gravity's part into the surface (shown as a share of gravity, 1 on level ground); under 0 she leaves it (an overhang, the top of a loop too slowly). Friction (with Friction Fades on Slopes) and wall grip (with its fade) scale with it | `srPush`, `srStick`, `PHYS.stick` |
| Camera Follow | built-in dials (Dev Mode): for yaw, pitch and roll, how closely the camera turns with the surface she runs on (Follow %), how fast it catches up (Ease), and the speed and surface angle at which it starts following | `CAM_F`, `cam.*Follow/Ease/Speed/Angle`, `camFollowQ` |
| Loop, Corkscrew (Path Editor presets) | buttons that add a ready 3D segment after the selected one: a Loop (radius, Side Shift so the way out clears the way in) or a Corkscrew (length, turns, Radius) | `addLoop`, `addCork` |
| Stay-On readout | the Path Editor's line for a selected 3D segment: the least speed coming in that holds her all the way round (coasting, no friction, her gravity), and the stretch where she falls off at her top speed (red on the map) | `stayOn` |
| Velocity Parts | her velocity split by what made it: drive (her running), gravity, pushes (dashes, boosts, wind, jumps, launches). Along her heading the three add up to her speed; vy splits into gravity and pushes. Phase 4a keeps the books only (movement reads speed and vy); a loss made outside the engine comes off every part in proportion, a gain is a push; wind's change, either way, is a push | `VP`, `vpTo`, `vpY`, `vpPush` (physics.js) |
| Gravity Ramp | built-in dial `phys.gramp` (Dev Mode, one value for every character; was the character stat `stat.gramp` from v216, saved values dropped; %/s, default 0 = off): gravity's pull grows by this share for every second it has pulled, without limit (Terminal Velocity still holds gravity's part). Two clocks: in the air (starts over on landing) and on the ground (runs while the slope pulls; starts over when gravity's part reaches 0 or changes sign, or she stops) | `stat.gramp`, `GRAMP`, `VP.ta`, `VP.tg` |
| Terminal Velocity | character stat (v216): her fastest fall from gravity (default 50 Zips). In the air, gravity first cancels any upward push (a jump, a launch, a Barrier bounce), then her fall stops at Terminal Velocity; a downward push (the Barrier slam, wind) adds on top (v217: before, a push up bigger than Terminal Velocity floated her away). On the ground it holds gravity's own part of her speed; on the ground only with the built-in dial Terminal Velocity on Slopes (`phys.termSlope`, off), and only while she goes downhill: a climb is never held, and a stop starts the held amount over. Replaced Max Fall Speed, which clamped her whole vy both ways; saved as `stat.fall` (frozen) | `TERM_V`, `TERM_SLOPE` |
| Overspeed Drag | character stat (v216, Zips/s², default -1 = her Friction): how fast she bleeds back to her top speed when past it while driving; coasting and braking stay Friction | `stat.overDrag`, `OVER_DRAG` |
| Fading Drive | character stat (v216, % of top speed, default 0 = off): her drive eases off over that last share of top speed (x the square root of the share left) instead of stopping hard at it; she still reaches top speed | `stat.driveFade`, `DRIVE_FADE` |
| Friction Fades on Slopes | character stat (v216, toggle, off): her friction on the ground x the cosine of the slope (normal force); Overspeed Drag does not fade | `stat.fadeFric`, `FRIC_FADE`, `fricCos` |
| Uphill Floor | character stat (v216, default 30 Zips; a built-in dial before): running uphill never drops her below it (if she was at or above it) | `stat.minUp`, `MIN_UP` |
| Mud Grip Speed | built-in dial (Dev Mode, default 30 Zips): slower than this on the mud ramp she cannot grip; she is dragged to a stop, turned round and slid back down (was the Uphill Floor's job) | `phys.mudGrip`, `MUD_GRIP` |
| the Island (Sunset Hill) | the ground inside the ring of Ravines centred at X -4700, Z -4700: those Ravines are about 100 wide on average (others 60), and the ground inside stands 100 higher, its Ravine floors unchanged | `shIsland`, `SH_ISL_*` |
| Ground Chunk | one square of the ground's mesh: built around her as she moves, freed when she leaves its range and when a layout loads (Sandbox, Path Editor play) | `chunks`, `updateChunks`, `CHUNK` |
| Treeline | the height on Sunset Hill above which its own trees stop growing | `SH_TREES`, `shTrees` |
| Toxic Tree | a tree whose trunk touches toxic ground (a toxic terrain patch or a Toxic Patch stamp): black trunk, dark lavender leaves. Trees standing on or cut by a platform (over its whole travel) are left out | `TOX_SET`, `treeTox`, `treeBlocked` |
| Valley, The Sink | names in the old hand-coded terrain code only: Level 1's original terrain, and the poisoned low ground in Oceana Crags. Not for players | code comments |
| Dev Mode | the menu screen (title page and pause) with the Path Editor, Rig Editor, Sandbox buttons, Saved Sandboxes, the Change Log, and in-game tools (Fill Power Line, Invulnerable) | `bDevT`, `bDev` |
| Saved Sandboxes | layouts kept in the browser | `polyrunner-sandboxes` |

## Things you place (Path Editor stamps)
Each is a stamp. The first column is the exact label, as the Path Editor shows it.

| Stamp | Code id | Notes |
|---|---|---|
| Tree, Trees (Patch) | `tree`, `forest` | |
| Minion, Big Minion, Roost Gazer | `minion`, `bigminion`, `gazer` | see Mobs |
| Seg, Seg Chain | `seg`, `segchain` | a chain follows the path or its own curve |
| Toxic Patch | `toxic` | hurts. Toxic ground is terrain, a Toxic Patch is a stamp |
| Caution Sign | `sign` | |
| Ramp | `ramp` | its last stretch is the Style Boost zone, marked with a red and white checkerboard |
| Door, Pressure Plate, Target | `door`, `plate`, `target` | a Door opens once every linked minion is beaten, the plate is pressed and the target is broken (`sbDoorLinked`) |
| Checkpoint, Goal | `checkpoint`, `goal` | |
| Player Start | `start` | |
| Tip Area | `tip` | a hint box that types itself out when you enter it (`showHint`); Lingers For (JSON `linger`, seconds, default 6) is how long it stays |
| Cave, Hill, Lake, Spawner | `cave`, `hill`, `lake`, `spawner` | a Spawner's Spawns (JSON `mob`: `minion` default, `bigminion`, `gazer`) picks what it makes; it never reuses a placed mob |
| Ledge, Platform, Gap | `ledge`, `platform`, `gap` | |
| Platform momentum | `B.carry` | leaving a moving Platform in the air adds its velocity to hers (a vector sum, like Wind) |
| Mud | `mud` | not "Mud stretch" |
| Wind | `wind` | a strip with no collision, from the ground up to its height, that pushes Molly, Comet and every mob (idle ones too) the way it blows, never past its Top Speed along it. Direction: Along the Strip (turns with its bends) or Fixed (compass), plus Up/Down (-180 to 180°; past ±90 it tips over the top and blows back), measured from Flat or with Tilt With the Ground (adds the ground's slope the way it blows); Blows: All the Time or On a Cycle. Saved `width`, `height`, `blowDir` (`strip`/`fixed`), `blowAngle`, `upAngle`, `tiltWithGround` (true when on), `strength` (Zips/s), `topSpeed` (Zips), `blows: 'cycle'`, `onTime`, `offTime`, `phase` (frozen). Code `sbWindAt`, `sbWindDv`, `mobWind`; the streaks `sbWindFx` |
| Crags, Terrain Patch | `crag`, `patch` | Crags, not "Crag patch" |

Path Editor panel words: inspector, next-stamp panel (has every inspector option; where-it-goes choices are kept apart in `NEXT`, and Place at X, Z stamps at a typed spot), Shortcuts column (always shown, left of everything; `#keys`), presets (`polyrunner-pe-presets`), Snap, Layer, Bend, Rise, Length, Width, Height, Rotation. 3D View (in the game only: the layout in 3D left of the editor, the game paused, Molly hidden, a free camera; replaced Live preview, never call it that again; `pe3D`, `v3On`, `V3`, `v3Frame`, `v3Pick`, test hook `__v3dbg`); column handles (the bars between 3D View | Shortcuts | inspector | map; `#v3Grip`, `.colgrip`; widths kept in `polyrunner-pe-cols` as `split` %, `kw`, `sw` px); carry (3D View: G picks up the selection, its see-through copy (the map's drawing of it, flat) rides the crosshair line at the carry distance until G drops it or right-click drops it onto the ground; `V3.carry`, `v3CarryStart`, `v3CarryDrop`, editor `carryShot` / `carryDrop`); camera readout (top left of the 3D View: X, Y, Z and the way it faces, X / -X / Z / -Z; `#v3Where`).

Draw (Path Editor toggle under the tools): with Seg Chain, Ledge, Platform, Gap, Mud or Wind chosen, a drag becomes a chain of joined pieces (each starts from the one before: `after`, `turn`; platforms cannot be joined, so they are laid end to end as separate pieces) fitted to the stroke; code `drawFit`, `drawCommit`. With Terrain Patch chosen, the stroke closes into a drawn patch: Shape Drawn (`shape: 'drawn'`, `points` [[x, z], ...] in the patch's own frame, centred; Width / Length are the outline's size and stretch it); code `drawPatch`, game `patchRec` (each patch's signed distance `pd`). Type sections (Path Editor): with several stamps selected, one inspector per kind of stamp (`renderGroup`, `groupSection`, `groupChange`); every box a single stamp has, a box that differs shows (mixed) (`MIXED` in dropdowns); buttons stay out. Draw Path (tool): a stroke from a path's end extends it, anywhere else starts a new path (`extraPaths`); a sharp corner sets the next piece's start heading (`sh`); code `drawPath`. Stretch (tool): handles on every path joint (square) and start (round), and on the selected strips' start and end; dragging one reshapes the piece it ends, what follows moves with it; code `stHandles`, `stApply`.

Height With Others (Ledge, Hill, Crags): Additive (stacks on what it crosses), Independent (its own height, merges in; saved `heightMode: 'independent'`), Supersede (everything under its footprint, other ledges included, is cut or filled flat to its bottom, with a short slope at the edge; saved `heightMode: 'supersede'`, frozen; code `sbSupApply`). A Hill's or Crags' bottom is its true Y, or the ground at its centre without it; a Ledge's bottom is the ground where it starts without it (its true Y is still its top there). A Terrain Patch has two: Supersede (the default, no field: its own ground replaces the level's) and Additive (saved `heightMode: 'additive'`: an overlay that keeps the ground's shape, lifted by its true Y minus the ground at its centre; code `pa.add`, `pa.lift`).

## Moves and the HUD
| Term | Meaning | Code / notes |
|---|---|---|
| Brake | S: slide to a stop | |
| Drift | A or D while fast: a quick swing to that side. "Grip while drifting" is a stat | |
| Strafe | Q or E: an instant hop to the side (Molly only). Its distance is a stat | `strafe`, `stat.strafe` |
| Sidestep | left or right mouse button held: she walks to her left or right of her heading, at a stat speed; its own animation (Rig Editor page Sidestep, clips `Step_L`, `Step_R`) shows only while she is not running forward | `sidestepTick`, `sideKeys`, `sideNow`, `stat.sidestep`, `step.*` |
| Leg Twist | Left / Right Leg Twist (Rig Editor, every animation's legs): the whole leg turned round the thigh's own length at the hip joint, + toes out on either leg; mirrored animations swap the two | pose stat sets `tL`, `tR` (`KD`, `CQ_KEYS`); the loops' `idle.`, `step.`, `runS.`, `runM.`, `runF.` + `tL` / `tR`; `legTw` |
| Water Skim | Comet in Hover at 25 Zips or more (`HOV_SKIM`, the stat `stat.skim`): the water's surface (the layout's sea or a lake) is her ground, flat; not if she is already under it | `skimOn`, `sbWaterTop` |
| Water Slowdown | a character stat (Rig Editor Stats): % off her top speed, acceleration and gravity (falling and the slope's pull), and onto her friction (x 1 + share), fully under water; in proportion to depth (0 at the surface, all of it once the water is her height over her feet); 0 by default | `stat.water`, `WATER_SLOW`, `wDepth`, `wSlow`, `wTop` |
| Camera Zoom | the mouse wheel: how far the camera sits behind her (4 to 20, saved), stretched up to 30% by her speed | `camZoom`, `camPull`, `CAM_PULL`, `pr_camzoom` |
| Free Look | each Caps Lock press flips it (the key's lock light is not read): on, the mouse turns only the camera, not her; off, the camera swings back behind her | `freeLook`, `lookBack` |
| Lock Heading | the Caps Lock press that turns Free Look on also turns her (Molly or Comet) once along the path under her feet (the nearer of its two ways); never on a wall path or 3D segment, at most once a second (`LH_COOL`); over 30° at over 20 Zips it trips her into the Faceplant instead | `lockHeadingTry`, `lockHeadingPath` (characters/lock-heading.js) |
| Faceplant | she falls on her face and skids to a stop, helpless till she does: leaving the Barrier at 60 Zips or more, Comet leaving Hover faster than 40 Zips (`HOV_FP`), a Lock Heading turn too sharp at speed, or a hit that would cost a heart into a ledge or steep face no more than half her Collision Box Height high (she goes up onto it, keeping her speed and heading) | `fpOn`, `FP_MIN`, `HOV_FP`, clip `Faceplant` |
| Level Intro | at an official level's start and Restart the camera sweeps from low in front of her to its place while "3, 2, 1, Go!" counts down (`INTRO_SECS`); she and the clock wait for Go!; off in the test copy (`__intro(3)` turns it on) | `introStart`, `introTick` (core/spawn.js), `#intro` |
| Start Animation | a layout's Level Intro setting (Path Editor: None or Runner's Pose; JSON `startAnim`): with Runner's Pose Molly waits crouched and leaves at Runner's Pose speed on Go!; Comet and Brass start as usual. A layout with one set has the Level Intro, official or not | `startAnim`, `introRun`, `#lvstart` |
| Runner's Pose | hold S standing still, then let go to launch | `RP_DROP` |
| Barrier | Molly's key 2: a red shell nothing can hurt (a ball you roll in). Costs Power | `ballOn`, `barrier*`, `BARRIER_COST` |
| Dodecadash | hold S inside the Barrier, then let go to launch | |
| Dash Line | the dotted red line on the ground, 200 units straight ahead, shown while a Dodecadash charges (look only); each dot lies flat on the surface under it, and where a path banks up into a wall the line runs on along the wall's face | `dashLineTick` (ui/dash-line.js) |
| Style Boost | what a jump from the Style Boost zone of a ramp gives: it multiplies how fast Segs fill the Power Line for a while | `styleStacks`, `styleMult` |
| Star Throw | Comet's Q or E: a thrown star, bigger the longer it is charged | `starPress`, `spawnStar`, `cometStars` |
| Punch | Brass's Q or E: held to charge (each whole second, up to 2, adds half a heart, more knockback and a lunge), let go to punch with that hand (E right, Q left). Hits the nearest mob or Target within reach straight ahead (2 units times her Overall scale, past her front); half a heart; knockback shoves a mob straight away, dying away fast; no Power | `punchPress`, `punchRelease`, `punchLand`, `brass.punch.*`, pose sets `brass.pc.*` (charging) / `brass.ps.*` (strike), `kbx`/`kbz`, `KB_DEC` |
| Pyrarmor | Brass's 2 (v210): a toggle, 6 Power to put on then 2 a second, off at 0 Power (and at every spawn). Octahedrons on her forearms and calves, square pyramids on her shoulders. Top speed 40 Zips (same acceleration); damage taken halved, rounded down to the half heart; no harm from toxic ground; Punch does double; Wall Climb | `pyrOn`, `setPyr`, `pyrDmg`, `brass.pyr.*` |
| Wall Climb | Brass's climb, in Pyrarmor (v210): hold W into ground too steep to walk and press Space (on the ground or in the air) to grab it. W up, S down, A / D sideways, up to 20 Zips, no time limit; round outside corners; Space jumps off; a top she can stand on, she pulls up onto; climbing down to standing ground or past the side of it, she lets go. Not tree trunks. (Not the sandbox Wall's wall-running, `wallOn`.) | `clmOn`, `brassClimb`, `brassClimbTry`, `brass.climb.*` |
| Climb Pose / Pull-Up Pose | Brass's poses on a wall (Rig Editor: Wall Climb): the Climb Pose and its mirror take turns as she climbs (`brass.climb.cyc` cycles a second at the climb's top speed, slower as she slows; still, she holds); the Pull-Up Pose over a top | `brass.cl.*`, `brass.cu.*`, `clmPh` |
| Charging Pose / Strike Pose (Punch) | each hand's two punch poses (Rig Editor: Punch): E her right (`brass.pc.*`, `brass.ps.*`), Q her left (`brass.qc.*`, `brass.qs.*`) | |
| armor pieces | Pyrarmor's shapes: forearms `fa` and calves `cf` (octahedrons), shoulders `sh` (square pyramids); each with size, stretch, place along the bone, out and tilt (Rig Editor: Pyrarmor). Her Pyrarmor standing / running changes: `brass.ai.*` / `brass.ar.*` | `brass.arm.*`, `__brassArmor` |
| Oceana Crags Act 2 (ground) | Sandbox ground `crags2` (Level 4, Brass's): Act 1's rock shelf and spikes, endless east, west and -Z, to a jagged shore at about Z +100 with inlets, then the sea; no Sink; paths are decks (as on `level2`) | `crags2H`, `c2Lat`, `deckGround` |
| Brass's birthday | February 10, in honor of v210 (shown on her Characters page card) | |
| Star | the thrown projectile | |
| Hover, Fly | Comet's key 2 (Hover); hold Space while hovering in the air (Fly; from a jump it starts at the top, once her climb is under 0.5 u/s) | `hovOn`, `flyOn`, `FLY_APEX` |
| Hover speeds | Hover's three animations, each a set of changes laid over her Idle, for three speeds (0, 20 and 40 Zips by default); between two speeds she is part way from one to the next, past the last she holds the last. The Rig Editor's Hover page picks which one to show and edit. Replaced the old Lean Forward at Top Speed (`comet.hov.lean`, retired) | `comet.ho.*` / `comet.h2.*` / `comet.h3.*` (`ho` is frozen: saved data), `comet.hov.zip0/1/2`, `hovTier` |
| star turn speeds | turns a second of Comet's ankle stars (A) and her back / overhead star (B), set apart for each Hover speed and for Fly. Replaced the shared Stars: Turns a Second (`comet.hov.spinS`, retired; the back star turned at 0.7 of it). The thrown and held stars keep `comet.star.spin` | `comet.hov.spinA0-2`, `spinB0-2`, `comet.fly.spinA`, `spinB` |
| cometUpgrade | fills the Hover speeds and star turn speeds from settings saved before v208 (the old pose plus the old lean at each speed; the old star speed), so she looks the same; the game and the Rig Editor share it | `window.__cometUpgrade` |
| Seg | the red collectible (blue for Comet, yellow for Brass). Each one fills the Power Line and adds to the SEGS counter | `SEGS`, `SEGBY` |
| Big Seg | a Seg worth ten on the SEGS counter | |
| SEGS counter | how many Segs this run, ever up. Not the Power Line | `SEGS_MAX`, `#segs` |
| Power Line | the meter of Power: filled by Segs and by beating minions, spent by the Barrier and Star Throw. Written "Power Line" (changelog also has "Power line": use the capital L) | `POWER_MAX`, `setPower` |
| Power | what the Power Line holds | |
| charge bar | the speedometer's bar that shows how long Star Throw has been charged | |
| speedometer | the HUD readout of speed, in Zips | |
| hearts | health, shown as hearts; damage can take half a heart | `#hearts`, `#hp` |
| Breath | under water (fully under, the surface right over her head) five bubbles show below the hearts; one pops every 10 s and with the last she is sent back. Out of the water, or under a roof, they refill. She can't swim, but water doesn't hurt her | `breath`, `BREATH_N`, `BREATH_EVERY`, `drawBreath`, `breathReset`, `#breath` (src/ui/health.js) |
| respawn | coming back at the last Checkpoint; Plates, targets and minions reset | |
| Invulnerable | a Dev Mode switch: nothing can hurt her (mobs, falls, collisions, toxic ground), she can't drown, and mobs can't push her | `invulnMode` |
| Pathfinder | a planned Dev Mode tool that plays a level as fast as her stats allow, to set rank times and find unintended shortcuts; not built yet | `PATHFINDER-PLAN.md` |
| ghost run (**proposed**) | a recorded run's inputs, replayed tick by tick; Phase 0 of the Pathfinder | not built yet |

## Mobs
| Term | Meaning | Code / notes |
|---|---|---|
| mob | any kind of creature that is not a character: the umbrella word, and the Rig Editor's Mobs page | `MOBS` (the mobs in the level), `MOB_KINDS` (Path Editor: kinds that can be set Idle), `killMob`, `updateMobs`; `mn.*` (Molly's store only; Comet's never has them: `noMobs`) |
| minion | the basic mob; in the changelog the word for the kind | |
| Big Minion | the large minion | |
| Roost Gazer | the flying mob: a minion's head with wings and one big eye. Behavior is Chases, Idle or Cycle | |
| enemy | retired: say mob, or the kind. Applies to text, comments and code names | |

## Editors and settings
| Term | Meaning | Code / notes |
|---|---|---|
| Path Editor | builds layouts. Source `path-editor.html`, embedded in the game | `__peBoot`, `PE-BEGIN`/`PE-END` |
| Rig Editor | edits the characters' and mobs' models and stats. Pages: Molly, Comet, Brass, Mobs | `rig-tpl`, `__rigBoot`, `setPage` |
| Mirror Bulge 1 | a part's toggle in the Rig Editor's Bulge 2 panel: bulge 2 is kept bulge 1's mirror image across the part's front / back (top / underside) line; with it on for both torso parts the body is its own mirror image, so the shoulder and hip welds are made mirrored too (`weldMirror`) | `<part>.umir`, `bulgeMirSync` |
| model | a character's 3D body, a `.glb` file | |
| stat | one number that changes how a character or mob plays or looks. The Rig Editor's Stats panel lists them. "Dials" is retired | `DEFM`, `DEFC`, `DEFB` |
| settings | a character's or the mobs' whole set of stats, as one bundle. Copy settings copies all four pages as a block | |
| saved | in the player's browser: localStorage `runnerRig2`, `cometRig`, `brassRig`; models in IndexedDB | |
| shipped | inside the game file: `#molly-settings`, `#comet-settings`, `#brass-settings` (only Molly's has `mn.*`), and the models `#molly-glb`, `#comet-glb`, `#brass-glb` | `SHIPPED[ch]` |
| built-in | the numbers written in the code | `RIGCFG`, `COMET_DEF`, `BRASS_DEF` |
| lookup order | saved, then shipped, then built-in | `rigPick` |
| bake | write the shipped models into the game file | `tools/bake_models.py` |
| drawn face | eyes, brows and mouth painted on a canvas from the Face stats and laid over the front of the head (the nose stays built). Off: the old flat eyes and mouth. On for both Molly and Comet | `face.*`, `faceSheet`, `cBrow` |
| part controls | the Rig Editor's controls for the selected body part, in groups (Outline Views, Size, Position of the Max Diameter, Start / End Taper and Curve, Bulges, Extras) that fold away one at a time or all at once (Collapse All / Open All); which are open is remembered | `details.fold`, `rigFold` |
| Arm Swing (Drift) | how much each arm swings while drifting, as a share of her Fast run's swing: 1 = her run, 0 = held still. Mirrored when drifting right. Baked into the drift clips, so the game uses it after Save to game | `dA.swingL`, `dA.swingR` |
| face controls (Rig Editor) | the Face stats beyond the drawn face's first set: Iris Spacing / Iris Height in the Eye (cm, inside each eye, mirrored), Pupil Width / Height (x the iris), Nose Width / Length / Depth (x Nose Size) and How High the Nose Sits, and each mouth corner's own Raise and Out, named for her left and right (added to Smile and Mouth Width) | `face.irisX`, `face.irisY`, `face.pupilW`, `face.pupilH`, `face.noseW`, `face.noseL`, `face.noseD`, `face.noseY`, `face.cornerUpL/R`, `face.cornerOutL/R` |
| face sheet | the thin mesh carrying the drawn face, dropped onto the head's skin facets and following the head's bones; in a saved model it is the mesh `Runner_face` (unlit, casts no shadow) | `buildFace`, `faceMesh` |
| hair cap | (part of Hair) the hair over the crown and back of the head: patches of an ellipsoid, picked at Hair Volume 1. Its edge is welded to the head (where the hair locks start); Hair Volume swells only its inside, reaching full volume `HAIR_RAMP` grid steps in from the edge | `hairVol`, `HAIR_RAMP`, `headFeatures` |
| hair lock | one lock of hair, placed one by one on the hair cap (Add Lock). Each has a lasting lock ID and its own Length and Thickness (cm, at the head's size), Extra Curl, Angle, Lift, root (Down From the Crown, Round the Head), Wind the Other Way and Keep Out of Mirroring; Curl Amount, Curl Tightness, Spread, Taper, Ringlets and Hair Volume are shared. A lock on her right is built as the mirror image of one on her left. Old saves' ring of locks (Lock Count, Thickness, Part Position, Lock Length at the Front / Sides / Back, each pair's own `hair.L<k>`) were converted once with no change in look (2026-12-01); "bangs" and "partner" are retired | `P.locks` (frozen: `id`, `a`, `b`, `up`, `len`, `thick`, `curl`, `ang`, `flip`, `solo`, `mi`), `hairLocks`, `HAIRLOCKS`, `hairConvert`, `HAIR_OLD`; old `bangL` became the front length |
| Hair (part) | the Rig Editor part holding the hair cap and hair locks and every hair stat (before 2026-11-30 they were the Head's). It is built with the Head, on the head's shape, follows the Head bone and is weighted and shaded as the Head, then kept apart as its own mesh range | `SEGBY.Hair` (`of: 'Head'`), `Pt.hair0`, `soups.Hair`, `ranges.Hair` |
| See-Through (Rig Editor) | a switch per part (next to Reset This Part): the part is drawn faint and clicks go through it; its chip is dashed. The editor's own setting, remembered in this browser, never a stat: a saved model is always solid | `seeThru`, `seeSet`, `seeApply`, `seeMat`, `rigSee` |
| Points (Rig Editor) | a preview tool (Tools row, replaced Stretch): a dot on every corner of the selected part, where it sits on the welded skin (none on a see-through part, none for a corner a weld cut away). Click selects (the point box: its ID, Along / Round / Out, Reset), left-drag slides it over the surface, wheel moves it out or in (1 mm a notch, Shift 0.2 mm); right-click adds a point (on an edge if within a few pixels of it, else on the facet), Ctrl+Right-click on a dot deletes it. Turning it on poses her at Rest | `ptFrame`, `ptAt`, `ptDrag`, `#ptBox`, `ui.pt` |
| point ID | a corner's lasting name, `<part key>:<name>` (part key: the part and its side, `ThighL`; the hair cap and locks are `Hair`'s). Ring corners: the ring's name and the place round it (`max.3`); ring names come from the feature that makes the ring (`start`, `end`, `max`, `pre1`, `post2`, `bandS`, `bandE`, `u1p` / `u1s` / `u1e` / `u1sh` / `u1eh`, `sh-3`, `pit2`, `blendS`, `blendSh`, `blendE`, `blendEh`, `dome1`, `dome2`); end centres `startC` / `endC`; hair cap `cap.<row>.<column>` (crown `cap.0`); hair lock `lock<i>.<step>.<corner>`, `lock<i>.tip`; other shapes `<shape>.<n>` (`earL`, `earR`, `nose`, `chest`, `tie`, `pad`). A ring left out by the ring spacing rule takes its corners' edits with it until it comes back. Frozen: saved data | `tList(..).names`, `v.pid`, `PTV` |
| added and deleted points | the Points tool's right-clicks, kept in order: `ptOps` = `{k:'e', id, a, b, f}` (a point f of the way along the edge a-b; the facets either side split), `{k:'f', id, c, w}` (a point on facet c at weights w, joined to its corners), `{k:'d', id}` (the point and its edges deleted, the hole filled flat). An added point's ID is `<part key>:n<k>`; it sits where its parents put it and then takes its own point edit. Run on each part's facets as seen (after the quad diagonals, whose centre points are `<part key>:mid@<corner>`), before the welds. A facet a weld made has no IDs yet. Frozen: saved data | `ptOps` (frozen), `ptOpsRun`, `ptSplitE`, `ptSplitF`, `ptDel`, `ptRight` |
| mirror copies (Ctrl+R / Ctrl+L) | on the selected part, Ctrl+R makes her right side the mirror image of her left, Ctrl+L her left of her right (her left is +x): a pair's other part, the other half of a middle part, the hair cap and locks. Points are matched by their places with no edits (mirrored, nearest within a few mm), so a round place changes number (left `max.5` is right `max.6`). The target side's point edits and added / deleted points are replaced by mirrored copies; centre-line points are left alone. On the Hair, whole locks are mirrored first: each source-side lock's copy (its `mi`, else the lock at its mirror place, else a new one) takes its stats; target-side locks with no source are removed; Keep Out of Mirroring locks are left alone. Nothing mirrors by itself. The desktop app's Reload is F5 | `ptMirror`, `ptHome`, `PTPOS`, `lockMirror` |
| point edits | how far each moved point is from its own place: `pts[ID] = [along (cm), round (degrees), out (cm)]`, only moved points, per runner. A ring corner moves over the part's surface (re-read from the profile, so it follows the stats), then out along its normal; every other point the same three ways round the part's axis. Applied as each part is built, before the welds (a weld point's, round the limb's axis, after them). Frozen: saved data | `pts` (frozen), `ptEd`, `ptCyl` |
| weld stats (Rig Editor) | the hip's and shoulder's own weld stats (panel group Welds; 0 changes nothing): Body Cut Back and Limb Cut Back (cm added to how far each cut stays from the other part), Cut Tilt (degrees: + cuts further back at the front), Bridge Rows (rows of points across the bridge, row 1 next to the body), Bridge Bulge (cm: bows the rows out from the limb's axis). Frozen: saved data | `wHip.*`, `wShoulder.*` (`cutBody`, `cutLimb`, `tilt`, `bulge`, `rows`; frozen), `WELDJ[].st`, `bridgeRows` |
| weld points | the points a hip or shoulder weld makes, with lasting IDs under the limb: `<limb key>:weld.<row>@<angle>`, row `b` the body's cut edge, `l` the limb's, `r1`, `r2` .. the Bridge Rows; angle in whole degrees round the limb's axis (a tie gets a tenth, then `.2`, `.3`). Centre-line points of the hip belong to the left thigh. Dots on the Thighs / Upper Arms; edits, added / deleted points and Ctrl+R / Ctrl+L as for any point | `weldPoints`, `:weld.` |
| Draw (Rig Editor) | a preview tool: a stroke started where a hair lock leaves the cap sets that lock's own Length, Extra Curl and Angle (that lock alone) to match the stroke. Right-drag turns the view while it is on | `drawFit`, `HAIRLOCKS[].path` |
| lock ID | a hair lock's lasting name, `lock<n>` (converted locks keep their old place number round the ring; a new one takes the next number). Its points are `Hair:lock<n>.<step>.<corner>`. Frozen: saved data | `P.locks[].id`, `lockNewId` |
| Add Lock | the Hair panel's button: while on, each left click on the hair cap places a lock there with the selected lock's stats (like a Path Editor stamp); Esc or the button again stops | `ui.adding`, `lockAdding`, `lockPlace`, `capHit` |
| root dot | with Points on and the Hair selected, a green dot where each lock leaves the cap (the selected lock's orange): left-drag slides the root over the cap, the wheel lifts or sinks it (Lift: 1 mm a notch, Shift 0.2 mm), Ctrl+Right-click deletes the lock | `rootFrame`, `rootAt`, `rootDrag`, `ui.root` |
| Keep Out of Mirroring | a hair lock's switch: Ctrl+R / Ctrl+L leave it alone and make no copy of it, nor a second copy beside it of the lock it was copied from | `solo` |
| Wind the Other Way | a hair lock's switch: built from the other side and mirrored over, so a ringlet winds the other way (Comet's right-side locks after conversion) | `flip` |
| Undo / Redo (Rig Editor) | Ctrl+Z undoes the last saved change, Ctrl+Y or Ctrl+Shift+Z redoes it; each runner has her own history (mobs go with Molly), up to 200 steps, kept until the page reloads. Changes within 0.6 s of each other are one step (one slider drag, one wheel spin). Typing in the JSON box keeps the box's own undo | `HIST`, `histPush`, `histStep`, `UNDO_JOIN` |
| Controls column (Rig Editor) | the column left of the preview listing every control and shortcut (view, keys, Points tool, hair locks, Draw), always shown; hidden on a phone-width screen; the Mobs page shows only the view controls. The Path Editor's is the Shortcuts column | `#keys`, `.kRig` |
| stage times (Rig Editor) | each stage of an animation has a When It Happens time (% of the move); they stay in order, each at least 1% after the one before, however they are dragged, typed or pasted | `m.<animation>.<stage>.t` |
| ringlet | a hair lock wound into a corkscrew round its own centre line (Ringlet Turns, Ringlet Width; 0 turns = none). (Hair stats.) Ringlets hang straight down past the head's widest line; a lock on the centre line (front or back) waves to and fro instead, so it stays its own mirror image. Comet's hair | `hair.ring`, `hair.ringW` |
| Ponytail (switch) | on / off under Ponytail Pose: off builds no ponytail parts (its bones stay, so every clip still fits). Comet's is off | `ponyOn` |

## Build, repo and process
The rows for src, part, build and the game file describe the source split, which is on `next` until the next version ships. On `main` the game file is still edited directly.

| Term | Meaning | Code / notes |
|---|---|---|
| src, part | the source files in `src/`; a part is one file the build joins: a source file as it is, or a data file in `src/data/` (JSON, `.glb`) that the build wraps | `src/manifest.json` |
| build | join the parts, byte for byte, into the game file | `python3 tools/build.py` |
| the game file | the generated, committed single HTML file | `poly-runner.html` |
| area | a group of source files by function (core, physics, level1, level2, sandbox, characters, mobs, ui; level1 and level2 now hold only the old levels' terrain). One task works in one area. The tests are grouped by area too, in their own folders: `tests/<area>/` (core, sandbox, characters, mobs, ui, levels, path_editor, rig_editor) | |
| play world | where she runs: the loaded layout, at the origin | `worldH0`, `ledgeH` |
| old levels | the original hand-made Grass Canyon and Oceana Crags; only their terrain is left, sampled by a layout's `level1` and `level2` grounds in the old levels' own coordinates | `oldWorldH`, `oldLedgeH` |
| version label | the `v184` in `<div class="ver">`; a push to `main` that makes a release bumps it | |
| next, main | `next` is where work happens; `main` is what ships | |
| publish | merge `next` into `main` as the next version; the server's release hook does the rest | CLAUDE.md |
| Downloads page | the site at poly-runner.theunassumingtavern.dev, served by the home server (the Tavern's Poly Runner door): the newest release's game and desktop zips and `latest.json` describing them, rebuilt after each release | `site/index.html`, `/srv/git/hooks/release` |
| Update button | the main menu button just above Changes (`#bUpd`): in the desktop app (1.3+) it reads the Downloads page's `latest.json`, offers a newer version, and on a second click the app (`desktop/update.js`) downloads its game zip, merges its `game/` folder into `~/.config/PolyRunner/game` and reloads; in a browser it opens the Downloads page |
| Tavern Account | main menu and pause menu button (`#bAcct`, `#bPAcct`) and its screen (`scr-acct`): sign in and out with the account shared by the Tavern's apps (Bloodsoup Hell, Lifebrained, the landing), by username or email; shows the username and Dev. Hidden, and the vendored supabase-js never runs, while `TAVERN_URL`/`TAVERN_KEY` are blank (filled at the Tavern cut-over). Nothing is stored in the account yet | `src/ui/tavern-account.js`, `src/vendor/supabase.js` (`#supabase-lib`), test `ui/tavern_account` |
| nightly sweep | the six overnight runs (bugs, perf, gameplay edges, Editor edges & etc., tests, backlog), each on its own `Nightly-<tag>` branch; they report and don't change design, except the backlog sweep, which builds BACKLOG.md items | `SWEEPS.md`, `SWEEP-*.md` |
| slice, slice set | the share of the code a nightly sweep takes in one night; a slice set is the code one sweep cycles through (`all`, `gameplay`, `path_editor`) | `tools/reslice.py` |
| CHANGELOG | the player-facing log, `var CHANGELOG` in the game | |
| HISTORY, HANDOFF, BACKLOG | the change record (append-only), the state of the work, the list of bugs and ideas | |
| audit-notes | the old log, frozen at v184 | |
| flaky test | a test that passes and fails on the same build with no change; one fix attempt (state waits), else deleted (CLAUDE.md Testing) | |
| stale test | a test that fails on the previous build too, or can't run (a missing file or hook); updated if behaviour changed on purpose, else one fix attempt, else deleted | |

## Frozen names (they look old but hold players' saved data)
Renaming any of these loses saved layouts, settings and models unless the game reads the old name first and writes the new one. The rename task must decide each one; until then they stay as they are.

Decided 2026-11-24 (Ricky), renamed in v194 (browser storage: copied on first load; desktop app folders: a one-time script) (fill the new name only when it is empty; the old data stays): IndexedDB `polyrun` -> `polyrunner`; localStorage `polyrun-*` -> `polyrunner-*`; `window.polyrun` and `polyrun-*` messages -> `polyrunner`; `~/PolyRun` -> `~/PolyRunner`; `~/.config/PolyRun` -> `~/.config/PolyRunner`; package `polyrunner`; app id `com.polyrunner.game`. `pr_char`, `pr_gfx`, `pr_mouse2`, `runnerRig2` and `cometRig` keep their names.

- Browser storage: IndexedDB `polyrunner` (store `kv`, keys `mollyGlb`, `cometGlb` and `brassGlb`); localStorage `runnerRig2`, `cometRig`, `brassRig`, `pr_char`, `pr_gfx`, `pr_mouse2`, `polyrunner-sandboxes`, `polyrunner-pe-presets`, `polyrunner-pe-clip`, `polyrunner-last-export`, `polyrunner-path-editor-v2` (and `-v1`), `polyrunner-pe-cols` (the 3D View column widths), `rigFold` (which of the Rig Editor's part-control groups are open). Until v194 these were `polyrun` / `polyrun-*` (v194 copied them across once; that copy was removed in v195). Never reuse the old names, nor the retired markers `__migrated` and `polyrunner-migrated`.
- Desktop app: the bridge `window.polyrunner` and its `polyrunner-backup`/`polyrunner-restore` messages, the folders `~/PolyRunner` and `~/.config/PolyRunner` (with the update folder `game`), the package name `polyrunner` and the app id `com.polyrunner.game`. Until desktop app 1.2 these were `polyrun` / `PolyRun` / `com.ricky.polyrun`; the app does not migrate them itself (Ricky copied his with a one-time script).
- Character stats: Terminal Velocity is saved as `stat.fall` (Max Fall Speed's key, 2026-12-05), so old settings keep their value as Terminal Velocity.
- Saved layouts: a stamp's angle is `rot` (Rotation). Layouts saved before 2026-11-21 hold `heading` on gaps, ledges, platforms, mud and Seg Chains: both loaders (the game's and the Path Editor's) still read it, and the Path Editor writes `rot`. The shipped levels (`src/data/level1.js`, `level2.js`) still say `heading`; they load fine. `heading` also stays as the name for a path's own start angle (`extraPaths`) and for the direction the player faces in the game.
