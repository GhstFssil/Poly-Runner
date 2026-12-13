# Physics inventory
Every movement rule and number in Poly Runner today, and where it lives: phase 1 of the Physics Engine project (BACKLOG). Units: TILE 2, 1 Zip = 2 u/s; speeds shown in Zips. Written 2026-12-03 from `next` (v213, unpublished).

## The project (Ricky, 2026-12-03)
- One physics area, `src/physics/`, where every formula lives. The character stats (Rig Editor Stats tab, `stat.*` in RIGCFG) are only the inputs to its variables. Stat keys are frozen saved data: renaming one needs a migration.
- Velocity becomes separate parts that add up each step: **drive** (her running), **gravity** (always on), **pushes** (wind, boosts, jumps). The surface takes away what pushes into it; friction and drag act on the rest.
- **Gravity Ramp**: gravity's acceleration grows the longer it pulls, with no cap on the growth. It resets when gravity's own velocity drops to 0.
- **Terminal Velocity**: one stat, the most gravity's own velocity can reach, everywhere (falling, slopes, later loops). Her other parts add on top. It replaced Max Fall Speed (v216, saved as `stat.fall`); on slopes behind the built-in dial Terminal Velocity on Slopes (off).
- Phase 4 added (v216, each off or unchanged by default): Fading Drive, **Overspeed Drag** (its own stat), the Uphill Floor as a stat, Friction Fades on Slopes (normal force), wind as a push.
- Phases: 1 inventory (this file); 2 move today's rules into the engine with no change in feel (done, v215); 3 dial table + Dev Mode readouts (done, on `next` for v216); 4 velocity as parts (drive, gravity, pushes) on the surface, then new behaviour, each off by default; 5 test track and measured curves (done, on `next` for v216); 6 3D path surfaces and loops on the same engine (done, on `next` for v216); 7 the rest onto the engine (done, on `next` for v216; PHYSICS-PHASE7-PLAN.md).

## The Dial Table (phase 3, `src/physics/dials.js`)
- `DIALS`: one row per number the rules read: key, label, unit, range, step, default, which characters use it, its live value. **Stat dials** are the character stats (25 in v216) (same frozen keys and defaults); RIGCFG's defaults, the Rig Editor's `DEF` and Stats tab (`STAT_ROWS`), the stat cards and Movement details read them. **Built-in dials** (`phys.*`: `CLIMB_SLOPE`, `STEEP_REL_MIN`, `LAUNCH_ANGLE`, `DROP_SLOPE`, `STEP_UP`, `MAX_TURN`, `SCRUB`, `AIR_GRIP`) change only from Dev Mode's Physics Panel, for the session; not saved, not per character (Ricky, 2026-12-05).
- `PHYS_RULES`: the rules written out with their values now (the Physics Panel). `physLive()`: the Physics Readout. `PHYS.fricN` and `PHYS.lim` (the limit holding her) are written by `physSpeed` / `physAir` for these; movement is unchanged (`physics_same.py` passes).
- `window.__physDials` exposes it to the Rig Editor's script and Dev Mode. Since phase 7 every movement number is a dial or a stat (see Phase 7).

## Velocity Parts (phase 4a, `src/physics/physics.js`)
- `VP`: drive, grav, push along her heading (they add up to `speed`); gy, py up and down (they add up to `vy`). Books only so far: no rule reads them, so movement is exact (`physics_same.py`); the Physics Readout shows them. Test: `tests/core/velocity_parts.py`.
- Credited by the rules: drive's gain up to top speed; the slope pull and the fall line's vector sum to gravity; the Uphill Floor holds back gravity's part; in the air gravity to gy (held to Terminal Velocity), the Barrier slam to py.
- Everything else is settled at the next step (`vpTo`, `vpY`): a loss (friction, Overspeed past top, turn scrub, bumps, landing's cfac) comes off every part in proportion; a gain (Dodecadash, Runner's Pose, Style Boost, wind, a set speed) is a push; a stop clears them. Jumps and launches are pushes in vy; landing clears vy's parts.
- Terminal Velocity (4b, v216) is the first rule that reads them: it caps `VP.gy` (and `VP.grav` with `phys.termSlope`, only going downhill: her velocity plus gravity's push points downhill; a climb is never held). Test: `tests/core/terminal_velocity.py`.
- Gravity Ramp (4c, v216): `phys.gramp`, a built-in dial (Dev Mode; was the stat `stat.gramp`) (%/s, 0 = off) multiplies gravity by 1 + ramp x seconds pulled: in the air (`VP.ta`, reset on landing) and the slope's pull (`VP.tg`, runs only while pull != 0, reset when `VP.grav` reaches 0 or changes sign). Test: `tests/core/gravity_ramp.py` (written, not yet run).
- Fading Drive (4d, v216): `stat.driveFade` (% of top speed, 0 = off): over that last share her drive is x sqrt(share left / fade share), so she eases into top speed and still reaches it. Time From 0 to Top Speed then means the time to the start of the fade plus the fade. Test: `tests/core/fading_drive.py`.
- Overspeed Drag (4e, v216): `stat.overDrag` (Zips/s², -1 = her Friction, so unchanged): driving past top speed she bleeds back at this (x ½ in the Barrier, x 1 + Water Slowdown); coasting and braking stay Friction. Test: `tests/core/overspeed_drag.py`.
- Uphill Floor (4f, v216): `stat.minUp` (30 Zips), was the built-in dial `phys.minUp`. Running uphill only: the mud ramp's grip speed is its own built-in dial, Mud Grip Speed (`phys.mudGrip`, 30 Zips). Test: `tests/core/uphill_floor.py`.
- Friction Fades on Slopes (4g, v216): `stat.fadeFric` (off): friction on the ground x cos(slope), and the sliding check uses it too. Overspeed Drag does not fade. Test: `tests/core/friction_fades_on_slopes.py`.
- Wind (4h, v216): what the wind adds or takes from her speed is a push, both ways (`vpPush`, called from loop.js); its up push was already a vy push. Test: `tests/core/velocity_parts_wind.py`.
- Left for phase 6: the surface taking away what pushes into it as 3D vectors (today landing clears vy and keeps her ground speed; a 2D model has nothing more to remove).

## Test Track and measured curves (phase 5)
- **Test Track** (`src/data/test-track.json`, `TEST_TRACK`; Dev Mode title screen, Test Track): one straight path toward -z: Straight 0-4000; for 10, 20, 30, 45°: a 300 run-up, 600 up, a 300 top, 600 down, a 300 run-out (vertical curves 100 long); Mud (400 on the path), Wind (500 tailwind, 30 Zips/s, Top Speed 120); off it at x 300: Circle Pad (z -500, radius 150), lake (z -1000, 3 deep), Drop Tower (z -1500, platform at true Y 500, wind lift). `track` in the file: where each section starts.
- **Physics Recorder** (Dev Mode, pause screen): every frame of play logged (`physLive` plus keys and position), a live graph of speed, the three parts and vy; Export Recording saves JSON.
- **Physics Curves**: `tests/lib/curves.py` runs each measurement at 1/60 s on the Test Track; `tests/tools/physics_curves.py` (`--dial key=value`, `--only`, `--quick`, `--compare old.json`) writes `curves.json` and `report.html` (charts, expected against measured) to /tmp/polyrun-work/physics-curves/; `tests/core/physics_curves.py` checks Molly and Comet (Hover) against their stats and the stored run (`tests/fixtures/physics_curves.json`, `--record` only when a movement change is meant).
- Expected from the stats: 0 to top = top / ACCEL (Fading Drive off); coasting = top / FRIC; braking = top / (FRIC x BRAKE_MULT); jump apex JUMP_H, air time 2 JUMP_V / GRAV; fall tops out at TERM_V after TERM_V / GRAV; turn radius speed² / GRIP (speed / MAX_TURN where GRIP / speed passes MAX_TURN); up a ramp from top speed, never below the Uphill Floor.

## Surface Run and 3D segments (phase 6, `src/physics/surface.js`)
- **Path Frames** (`sbFrames`, sandbox.js): every path sample has along (`tX..`), up (`uX..`, the surface's normal) and across (`aX..`), from its yaw, pitch (its rise, or a 3D segment's Pitch) and bank; `kap` its curve, `pch` its pitch (unwrapped on 3D segments). Test: `tests/core/path_frames.py`.
- **3D segments** (`p3`; `sb3dSeg`, the Path Editor's `seg3d`, kept alike): yaw by Curve Angle, pitch Start Pitch to Pitch, bank Start Bank to End Bank, all even; Side Shift `sw`, corkscrew Radius `hx`. Two 3D segments in a row carry the yaw on as it is; a normal segment after one faces the way it ends up (turned round if upside down). Out of the height map, like any bank past 80° (`wl`); drawn from the frames (`sbWallMeshes`).
- **Surface Run** (replaces wall-running): she moves by (srI, srT) along and srA across the surface; the engine's speed rules run as on the ground (drive, friction, Overspeed Drag, Terminal Velocity on Slopes, Gravity Ramp), then gravity along the surface (`-g tY`) and across it (`g aY`). Onto it from the ground or landing: the part of her velocity into it is taken away (4h's 3D half). Off its side or end: an ordinary flight, or the ground where she meets it. Sidestep and Strafe move her across it.
- **Stick** = kap × (speed along the path)² / GRAV + uY (a share of gravity); under -0.02 she leaves (`PHYS.lim` 'Stick'). With Friction Fades on Slopes, friction × Stick; with the wall grip fade, grip × Stick (a vertical wall: none). A jump goes out along the surface's up (JUMP_V, x 0.7071 in the Barrier). Tests: `tests/core/stick.py`, `tests/sandbox/wall_path_surface_run.py`.
- **Camera Follow** (12 built-in dials `cam.{yaw,pitch,roll}{Follow,Ease,Speed,Angle}`): yaw takes that share of the surface's own turns; pitch and roll turn the camera (and its up) about her by that share of the path's pitch and bank, eased, once her speed and that angle pass their starts; off the surface they ease back. Defaults: yaw 100%; pitch 100% from 60°; roll 100% from 100° (walls up to 90° keep the camera level, as before). Her body takes the surface's frame (`srPose`). Test: `tests/ui/camera_follow.py`.
- **Path Editor**: 3D switch, Start Pitch, Pitch, Loop Radius, Side Shift, Corkscrew Radius; banks any angle; + Loop (radius 40, shift 12), + Corkscrew (240 long, one roll, radius 10); **Stay-On** (`stayOn`): coasting in, the least speed with Stick ≥ 0 all the way (a loop: √(5 GRAV R)), and red on the map where she falls at her top speed. Test: `tests/path_editor/loop_preset.py`.
- Test Track: `loop_run`, `loop`, `cork_run`, `cork`, `ceiling_run`, `ceiling_up`, `ceiling`, `ceiling_down`, `loops_out` past the old end (`track` keys).

## Phase 7: the rest onto the engine (v216)
- **Engine Calls** (7a): `physSpeedTo`, `physVyTo`, `physHeadingTo` are the one way any file outside `src/physics/` changes her speed, vy or heading; `tests/core/physics_engine.py` fails on any direct write. The Velocity Parts still settle at the next step, so movement is exact.
- **Ground** (7b): the sub-step move left `loop.js` for `src/physics/ground.js` (`physMove`): bumps, the wall check, following the ground, launches, losing her footing, landing, the Barrier bounce. Bump Dials `phys.bumpLoss` (30 Zips), `phys.bumpHurt` (50), `phys.bumpCool` (1 s); Barrier Bounce is `stat.bounceKeep` (50%).
- **Pushes** (7c): Wind (`physWind`) and platform momentum (`physCarry`) are one vector-sum push, `physAddVel`; sandbox only says where and how hard. Wall paths were already Surface Run (phase 6).
- **Move Stats** (7d; Ricky: a character's move is a stat, a stamp or sandbox trait a built-in dial): Dodecadash `stat.dashRate`, `stat.dashMax`; Runner's Pose `stat.rpTime`, `stat.rpSpeed`; Faceplant `stat.fpMin`, `stat.fpDecel`; Comet `stat.hovFp`, `stat.skim`; Lock Heading `stat.lhCool`, `stat.lhTripDeg`, `stat.lhTripZips`. Built-in dials: `phys.styleBoost` (20 Zips), `phys.styleLift` (22 Zips), `phys.mobBump` (0.35). Defaults unchanged.
- **Patches as Forces** (7e, all off): `stat.fpForce` (the Faceplant skid is a friction on top of the ground's), `stat.starForce` (charging a Star Throw brakes her; the slope still pulls), `phys.mudForce` (the fall line turns her on mud, no spin). `physFaceplant`, `physMudTurn`. Test `tests/core/patches_as_forces.py`.
- Left as they are: the jump's shape (short hop 0.35, Barrier 0.7071), launch caps (40 up off a lip), Brass's and Comet's own move settings (`brass.*`, `comet.*`, already per character).

## Character stats (inputs) -> variables
Set in `applyStats()` (`src/characters/character-stats.js`); clamps there. Comet's Hover swaps in `comet.hov.*` for top, accelT, brake, gripZ, jumpH, fric; Brass's Pyrarmor swaps `brass.pyr.top`.

| Stat key | Variable | Meaning |
|---|---|---|
| `stat.top` | `RUN_SPEED` | top speed her drive reaches (default 80 Zips) |
| `stat.accelT` | `ACCEL_TIME`, `ACCEL` | seconds 0 -> top; ACCEL = top / time, constant |
| `stat.brake` | `BRAKE_MULT` | holding S: friction x this |
| `stat.fric` | `FRIC` | slowdown when not driving: coasting, braking, and past top speed (unless Overspeed Drag is set) |
| `stat.driveFade` | `DRIVE_FADE` | Fading Drive: share of top speed over which her drive eases off (0 off) |
| `stat.overDrag` | `OVER_DRAG` | Overspeed Drag: past top speed while driving (-1 = Friction) |
| `stat.fadeFric` | `FRIC_FADE` | friction x cos(slope) on the ground, if on |
| `stat.minUp` | `MIN_UP` | Uphill Floor (30 Zips; a built-in dial before v216) |
| `phys.mudGrip` | `MUD_GRIP` | Mud Grip Speed (30 Zips): slower than this on the mud ramp she cannot grip |
| `stat.grav` | `GRAV` | gravity (20 Zips/s^2): falling, jump arc, slope pull |
| `stat.fall` | `TERM_V` | Terminal Velocity: the most gravity's part of vy can reach (and of her ground speed, with `phys.termSlope`); pushes add on top. Was Max Fall Speed (clamped all of vy) |
| `stat.jumpH` | `JUMP_H`, `JUMP_V` | jump apex; JUMP_V = sqrt(2 GRAV JUMP_H) |
| `stat.gripZ` | `GRIP` | sideways grip: turn radius = speed^2 / GRIP |
| `stat.fadeSlope` | `SLOPE_FADE` | grip x cos(slope) on ground, if on |
| `stat.fadeWall`, `stat.wallGrip` | `WALL_FADE`, `WALL_GRIP` | grip on wall paths |
| `stat.driftGrip` | `DRIFT_GRIP` | grip x this while drifting |
| `stat.water` | `WATER_SLOW` | Water Slowdown: share off top, accel, gravity, onto friction, by depth |
| `stat.slamAcc`, `stat.slamMax` | `SLAM_ACC`, `SLAM_MAX` | Barrier: S in the air drives it down |
| `stat.strafe`, `stat.sidestep` | `STRAFE_DIST`, `SIDESTEP_SPEED` | Sidestep |
| `stat.colH`, `stat.colW` | `PLAYER_H`, `PLAYER_RADIUS` | collision box (x Overall scale) |
| `comet.fly.lift` | (in loop.js) | Fly: share of gravity taken off |

## Built-in constants (not stats)
`src/physics/` unless noted. Since phase 7 the last rows are stats or built-in dials (keys in Phase 7).

| Name | Value | Meaning |
|---|---|---|
| `CLIMB_SLOPE` | 1.05 (~46°) | steeper than this is too steep / a wall (Relative Slope Check on top) |
| `STEEP_REL_MIN` | 10 Zips | Relative Slope Check applies at this speed or more |
| `LAUNCH_ANGLE` | 0.4 rad (~23°) | slope steepening this sharply throws her into the air |
| `DROP_SLOPE` | 0.35 | ground falling away faster leaves her in the air |
| `STEP_UP` | 1 unit | ledge she steps up with no speed loss |
| `MAX_TURN` | 7 rad/s | fastest heading swing (limits slow turns) |
| `SCRUB` | 0.1 | share of speed lost per radian turned |
| `AIR_GRIP` | 0.35 | steering left in the air |
| `BOUNCE_KEEP` | 0.5 | Barrier Bounce (`stat.bounceKeep`; `BOUNCE_MIN` is unused) |
| `RP_TIME`, `RP_SPEED` | 3 s, 50 Zips | Runner's Pose launch |
| `FP_MIN`, `FP_DECEL` (molly.js) | 60, 25 Zips/s | Faceplant: leaving the Barrier this fast; its slowdown |
| `DASH_RATE`, `DASH_MAX` (molly.js) | 20, 120 Zips | Dodecadash |
| `HOV_SKIM` (comet.js) | 25 Zips | Water Skim |
| `BUMP_LOSS`, `BUMP_HURT`, `BUMP_COOL` (ground.js) | 30 Zips, 50 Zips, 1 s | hitting a solid or ledge face (Bump Dials) |

## Where the rules are (`src/physics/physics.js` since phase 2, v215, unless noted)
Phase 2 moved the constants, stat variables and slope helpers out of `start.html`, and the slope, speed, fall line, steering and air rules out of `loop.js`, unchanged: `physSlope` (Slope pull), `physSpeed` (Speed), `physFallLine` (the across part of the slope pull), `physSteer` (Steering), `physAir` (Air). `loop.js` calls them in the old order. `tests/core/physics_same.py` checks 16 cases frame by frame against a recorded run; later phases keep it passing while new behaviour is off. Still in `loop.js` and other files: sub-steps, ground, wall check, launches, landing, wind, wall paths, the per-character moves.
- **Slope pull**: `slopeAt` (start.html) gives `slA` = GRAV x sin(angle) and the fall line; split into `pull` (along her heading, added to speed) and `perpD` x slA (across: turns her heading, a vector sum at 8+ u/s). Zeroed at a `lowPoint`, off on wall paths.
- **Speed** (one number, plus `heading`): holding W: speed += pull; drive adds ACCEL up to top, a hard cap (eased in with Fading Drive); past top, Overspeed Drag (FRIC unless set) pulls her back to top; uphill floor MIN_UP. Not holding W: speed += pull - friction (x BRAKE_MULT with S). Mud ramp and Star Throw charge are special cases.
- **Sliding**: only where slA beats FRIC with neither W nor S held.
- **Steering**: `maxStep` = GRIP / speed (x drift, air, wall and slope fades), capped by MAX_TURN.
- **Wind**: `physWind` (physics.js) reads `sbWindAt` / `sbWindDv` (sandbox.js): a vector sum on speed and heading (`physAddVel`); lifts her when its up push beats GRAV.
- **Air**: gravity's part of vy -= GRAV (less Fly lift, water) each sub-step, held to -TERM_V; pushes on top, unclamped; Barrier slam instead with S.
- **Ground**: a height map (`groundH`, `groundGrad`); grounded she is pinned to it. Paths, decks, platforms, lanes are always standable (`ggPath`); open ground uses `tooSteep` (Relative Slope Check, `slopeWide`). Wall check per sub-step (`climbRise`). Launch off lips by `LAUNCH_ANGLE`. Landing via `landFall`.
- **Wall paths and 3D segments**: Surface Run (physics/surface.js, `wallOn`, WALL_STEEP 60°), since phase 6.
- **Per character**: Comet Hover and Fly (comet.js), Brass Wall Climb and Punch (brass.js), Molly's moves (molly.js, molly-moves.js).

## Overlaps and problems found
- **The drive hides slope pull uphill**: ACCEL (~12.9 Zips/s^2) beats the pull below ~40°, and top speed is the same on any slope; MIN_UP stops climbs at 30 Zips.
- **Friction does two jobs**: coasting, and dragging her back to top speed (v216: Overspeed Drag can take the second job). Downhill gains are eaten unless FRIC is tiny, which makes flat coasting icy.
- **Friction ignores the slope** unless Friction Fades on Slopes is on (v216); grip fades with it (if `stat.fadeSlope`).
- **Max Fall Speed vs Terminal Velocity**: settled in v216: Max Fall Speed is gone; Terminal Velocity caps only gravity's part (the value migrated as `stat.fall`). Pushes are no longer clamped (a fast launch up keeps its speed; a jump then a long fall tops out at Terminal Velocity less the jump).
- **No 3D velocity on the ground**: speed + heading, height pinned to the ground; gravity added to vy while grounded would be discarded. The engine's velocity parts (drive, gravity, pushes) and that surface handling are phase 4 (Ricky, 2026-12-05), so phase 2 could be an exact move.
- **Speeds settle on per-step rules**, not forces, so special cases (mud, Star Throw charge, faceplant) each patch the speed directly.
