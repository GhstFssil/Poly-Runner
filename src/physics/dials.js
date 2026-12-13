  // ---- Physics Engine, the dial table (PHYSICS.md, phase 3): every number the movement rules read, in one list. ----
  // Stat dials: the character stats (Rig Editor Stats tab, RIGCFG); their keys are frozen saved data. The Stats tab, RIGCFG's defaults and the stat cards all read this list.
  // Built-in dials: constants in physics.js, changed only from Dev Mode's Physics panel, for this session (not saved, not per character).
  // A row: k key, l label, u unit, lo/hi/st slider range and step, d default, ch which characters use it (and what swaps it), v the live value now (display units), set (built-in dials only).
  var DIALS = [
    { k: 'stat.top', l: 'Top Speed', u: 'Zips', lo: 20, hi: 160, st: 1, d: 80, ch: "all (Comet's Hover: comet.hov.top; Brass's Pyrarmor: brass.pyr.top)", v: function () { return RUN_SPEED / TILE; } },
    { k: 'stat.accelT', l: 'Time From 0 to Top Speed', u: 's', lo: 1, hi: 20, st: 0.1, d: 7, ch: "all (Comet's Hover: comet.hov.accelT)", v: function () { return ACCEL_TIME; } },
    { k: 'stat.driveFade', l: 'Fading Drive (% of top speed over which her drive eases off to nothing; 0 = full drive right up to top speed)', u: '%', lo: 0, hi: 100, st: 1, d: 0, ch: 'all', v: function () { return DRIVE_FADE * 100; } },
    { k: 'stat.brake', l: 'Braking Strength (x coasting)', u: 'x', lo: 1, hi: 8, st: 0.1, d: 3, ch: "all (Comet's Hover: comet.hov.brake)", v: function () { return BRAKE_MULT; } },
    { k: 'stat.jumpH', l: 'Jump Height', u: 'units', lo: 2, hi: 20, st: 0.1, d: 7.2, ch: "all (Comet's Hover: comet.hov.jumpH)", v: function () { return JUMP_H; } },
    { k: 'stat.grav', l: 'Gravity', u: 'Zips/s²', lo: 5, hi: 60, st: 0.5, d: 20, ch: 'all', v: function () { return GRAV / TILE; } },
    { k: 'stat.gripZ', l: 'Sideways Grip (turning)', u: 'Zips/s²', lo: 5, hi: 60, st: 0.5, d: 20, ch: "all (Comet's Hover: comet.hov.gripZ)", v: function () { return GRIP / TILE; } },
    { k: 'stat.fadeSlope', l: 'Grip Fades on Slopes (× the cosine of the slope)', u: 'tog', d: 0, ch: 'all', v: function () { return SLOPE_FADE; } },
    { k: 'stat.driftGrip', l: 'Grip While Drifting (x her grip)', u: 'x', lo: 0, hi: 3, st: 0.05, d: 1, ch: 'all', v: function () { return DRIFT_GRIP; } },
    { k: 'stat.fall', l: 'Terminal Velocity (the most gravity\'s own part of her speed can reach; her pushes add on top)', u: 'Zips', lo: 20, hi: 120, st: 1, d: 50, ch: 'all', v: function () { return TERM_V / TILE; } },
    { k: 'stat.hearts', l: 'Hearts', u: 'n', lo: 1, hi: 8, st: 1, d: 3, ch: 'all', v: function () { return MAXHP; } },
    { k: 'stat.colH', l: 'Collision Box Height (standing; × her Overall scale)', u: 'units', lo: 1.5, hi: 8, st: 0.1, d: 3.6, ch: 'all', v: function () { return PLAYER_H / mollyScale; } },
    { k: 'stat.colW', l: 'Collision Box Width (× her Overall scale)', u: 'units', lo: 0.4, hi: 4, st: 0.05, d: 1, ch: 'all', v: function () { return PLAYER_RADIUS * 2 / mollyScale; } },
    { k: 'stat.wallGrip', l: 'Wall Grip (x her grip)', u: 'x', lo: 0, hi: 2, st: 0.05, d: 1, ch: 'all', v: function () { return WALL_GRIP; } },
    { k: 'stat.fadeWall', l: 'Wall grip fades with Stick (× the surface\'s push as a share of gravity: none on a vertical wall)', u: 'tog', d: 1, ch: 'all', v: function () { return WALL_FADE; } },
    { k: 'stat.fric', l: 'Friction (slowdown when not driving)', u: 'Zips/s²', lo: 0, hi: 40, st: 0.1, d: 11.4, ch: "all (Comet's Hover: comet.hov.fric)", v: function () { return FRIC / TILE; } },
    { k: 'stat.overDrag', l: 'Overspeed Drag (how fast she bleeds back to top speed when past it while driving; -1 = her Friction)', u: 'Zips/s²', lo: -1, hi: 60, st: 0.1, d: -1, ch: 'all', v: function () { return OVER_DRAG < 0 ? -1 : OVER_DRAG / TILE; } },
    { k: 'stat.fadeFric', l: 'Friction Fades on Slopes (× the cosine of the slope)', u: 'tog', d: 0, ch: 'all', v: function () { return FRIC_FADE; } },
    { k: 'stat.minUp', l: 'Uphill Floor (running uphill never drops her below this)', u: 'Zips', lo: 0, hi: 80, st: 1, d: 30, ch: 'all', v: function () { return MIN_UP / TILE; } },
    { k: 'stat.bounceKeep', l: 'Barrier Bounce (% of its fall speed it bounces back up with)', u: '%', lo: 0, hi: 100, st: 1, d: 50, ch: 'Molly (the Barrier)', v: function () { return BOUNCE_KEEP * 100; } },
    { k: 'stat.dashRate', l: 'Dodecadash: launch speed per second held', u: 'Zips/s', lo: 1, hi: 120, st: 1, d: 20, ch: 'Molly (the Barrier)', v: function () { return DASH_RATE; } },
    { k: 'stat.dashMax', l: 'Dodecadash: Top Launch Speed', u: 'Zips', lo: 5, hi: 300, st: 1, d: 120, ch: 'Molly (the Barrier)', v: function () { return DASH_MAX; } },
    { k: 'stat.rpTime', l: "Runner's Pose: seconds held before she is ready", u: 's', lo: 0, hi: 10, st: 0.1, d: 3, ch: 'Molly', v: function () { return RP_TIME; } },
    { k: 'stat.rpSpeed', l: "Runner's Pose: launch speed", u: 'Zips', lo: 0, hi: 200, st: 1, d: 50, ch: 'Molly', v: function () { return RP_SPEED / TILE; } },
    { k: 'stat.fpMin', l: 'Faceplant: leaving the Barrier this fast trips her', u: 'Zips', lo: 0, hi: 300, st: 1, d: 60, ch: 'Molly (the Barrier)', v: function () { return FP_MIN; } },
    { k: 'stat.fpDecel', l: 'Faceplant: how fast her skid slows', u: 'Zips/s', lo: 1, hi: 200, st: 1, d: 25, ch: 'all', v: function () { return FP_DECEL; } },
    { k: 'stat.hovFp', l: 'Hover Faceplant: leaving Hover faster than this trips her', u: 'Zips', lo: 0, hi: 300, st: 1, d: 40, ch: 'Comet', v: function () { return HOV_FP; } },
    { k: 'stat.skim', l: 'Water Skim: in Hover at this speed or more, water holds her up', u: 'Zips', lo: 0, hi: 200, st: 1, d: 25, ch: 'Comet', v: function () { return HOV_SKIM; } },
    { k: 'stat.lhCool', l: 'Lock Heading: seconds before it can turn her again', u: 's', lo: 0, hi: 10, st: 0.1, d: 1, ch: 'Molly, Comet', v: function () { return LH_COOL / 1000; } },
    { k: 'stat.lhTripDeg', l: 'Lock Heading: a turn sharper than this at speed trips her', u: '°', lo: 0, hi: 180, st: 1, d: 30, ch: 'Molly, Comet', v: function () { return LH_TRIP_DEG; } },
    { k: 'stat.lhTripZips', l: 'Lock Heading: the speed above which a sharp turn trips her', u: 'Zips', lo: 0, hi: 300, st: 1, d: 20, ch: 'Molly, Comet', v: function () { return LH_TRIP_ZIPS; } },
    { k: 'stat.fpForce', l: 'Faceplant Skid as a Force (her skid is a friction, so a slope can keep her sliding)', u: 'tog', d: 0, ch: 'all', v: function () { return FP_FORCE; } },
    { k: 'stat.starForce', l: 'Star Charge as a Force (charging a Star Throw brakes her; the slope still pulls)', u: 'tog', d: 0, ch: 'Comet', v: function () { return STAR_FORCE; } },
    { k: 'stat.slamAcc', l: 'Barrier Slam: how hard S in the air drives it down', u: 'Zips/s²', lo: 5, hi: 200, st: 1, d: 40, ch: 'Molly (the Barrier)', v: function () { return SLAM_ACC / TILE; } },
    { k: 'stat.slamMax', l: 'Barrier Slam: Top Speed', u: 'Zips', lo: 10, hi: 200, st: 1, d: 60, ch: 'Molly (the Barrier)', v: function () { return SLAM_MAX / TILE; } },
    { k: 'stat.strafe', l: 'Strafe Distance (Q/E hop; 2 = one tile)', u: 'units', lo: 0.5, hi: 12, st: 0.1, d: 2, ch: 'Molly', v: function () { return STRAFE_DIST; } },
    { k: 'stat.sidestep', l: 'Sidestep Speed (mouse buttons held)', u: 'Zips', lo: 1, hi: 40, st: 0.5, d: 6, ch: 'all', v: function () { return SIDESTEP_SPEED / TILE; } },
    { k: 'stat.water', l: 'Water Slowdown (% off her top speed, acceleration and gravity, and onto her friction, fully under; in proportion to depth)', u: '%', lo: 0, hi: 100, st: 1, d: 0, ch: 'all', v: function () { return WATER_SLOW * 100; } },
    // built-in dials (Dev Mode only)
    { k: 'phys.mudForce', l: 'Mud as a Force (1 = on: the mud ramp no longer spins her round; the fall line turns her)', u: '(1 = on)', lo: 0, hi: 1, st: 1, d: 0, ch: 'all', v: function () { return MUD_FORCE; }, set: function (x) { MUD_FORCE = x ? 1 : 0; } },
    { k: 'phys.styleBoost', l: 'Style Boost: speed a jump from the ramp\'s end adds', u: 'Zips', lo: 0, hi: 100, st: 1, d: 20, ch: 'all', v: function () { return STYLE_BOOST / TILE; }, set: function (x) { STYLE_BOOST = x * TILE; } },
    { k: 'phys.styleLift', l: 'Style Boost: the least she leaves the ramp with upward', u: 'Zips', lo: 0, hi: 100, st: 0.5, d: 22, ch: 'all', v: function () { return STYLE_LIFT / TILE; }, set: function (x) { STYLE_LIFT = x * TILE; } },
    { k: 'phys.mobBump', l: 'Mob Bump: share of her speed kept running into a mob', u: 'x', lo: 0, hi: 1, st: 0.01, d: 0.35, ch: 'all', v: function () { return MOB_BUMP; }, set: function (x) { MOB_BUMP = x; } },
    { k: 'phys.bumpLoss', l: 'Bump: speed lost hitting a solid or a ledge face', u: 'Zips', lo: 0, hi: 160, st: 1, d: 30, ch: 'all', v: function () { return BUMP_LOSS / TILE; }, set: function (x) { BUMP_LOSS = x * TILE; } },
    { k: 'phys.bumpHurt', l: 'Bump: speed straight into it that costs a heart (outside the Barrier)', u: 'Zips', lo: 0, hi: 200, st: 1, d: 50, ch: 'all', v: function () { return BUMP_HURT / TILE; }, set: function (x) { BUMP_HURT = x * TILE; } },
    { k: 'phys.bumpCool', l: 'Bump: seconds before another bump can cost anything', u: 's', lo: 0, hi: 5, st: 0.05, d: 1, ch: 'all', v: function () { return BUMP_COOL; }, set: function (x) { BUMP_COOL = x; } },
    { k: 'phys.climbSlope', l: 'Too Steep (rise per unit run; 1.05 is about 46°)', u: 'rise/run', lo: 0.2, hi: 4, st: 0.05, d: 1.05, ch: 'all', v: function () { return CLIMB_SLOPE; }, set: function (x) { CLIMB_SLOPE = x; } },
    { k: 'phys.steepRelMin', l: 'Relative Slope Check from this speed', u: 'Zips', lo: 0, hi: 80, st: 1, d: 10, ch: 'all', v: function () { return STEEP_REL_MIN / TILE; }, set: function (x) { STEEP_REL_MIN = x * TILE; } },
    { k: 'phys.launchAngle', l: 'Launch Angle (slope steepening this sharply throws her up; 0.4 is about 23°)', u: 'rad', lo: 0.05, hi: 1.5, st: 0.01, d: 0.4, ch: 'all', v: function () { return LAUNCH_ANGLE; }, set: function (x) { LAUNCH_ANGLE = x; } },
    { k: 'phys.dropSlope', l: 'Drop Slope (ground falling away faster leaves her in the air)', u: 'rise/run', lo: 0.05, hi: 2, st: 0.01, d: 0.35, ch: 'all', v: function () { return DROP_SLOPE; }, set: function (x) { DROP_SLOPE = x; } },
    { k: 'phys.stepUp', l: 'Step Up (a ledge she steps up with no speed loss)', u: 'units', lo: 0, hi: 4, st: 0.1, d: 1, ch: 'all', v: function () { return STEP_UP; }, set: function (x) { STEP_UP = x; } },
    { k: 'phys.maxTurn', l: 'Fastest Heading Swing', u: 'rad/s', lo: 1, hi: 20, st: 0.5, d: 7, ch: 'all', v: function () { return MAX_TURN; }, set: function (x) { MAX_TURN = x; } },
    { k: 'phys.scrub', l: 'Turn Scrub (share of speed lost per radian turned)', u: 'x', lo: 0, hi: 1, st: 0.01, d: 0.1, ch: 'all', v: function () { return SCRUB; }, set: function (x) { SCRUB = x; } },
    { k: 'phys.termSlope', l: 'Terminal Velocity on Slopes (1 = on: gravity\'s part along the ground is held to Terminal Velocity too, going downhill only)', u: '(1 = on)', lo: 0, hi: 1, st: 1, d: 0, ch: 'all', v: function () { return TERM_SLOPE; }, set: function (x) { TERM_SLOPE = Math.round(x); } },
    { k: 'phys.mudGrip', l: 'Mud Grip Speed (slower than this on the mud ramp she cannot grip)', u: 'Zips', lo: 0, hi: 80, st: 1, d: 30, ch: 'all', v: function () { return MUD_GRIP / TILE; }, set: function (x) { MUD_GRIP = x * TILE; } },
    { k: 'phys.gramp', l: 'Gravity Ramp (% more pull for every second gravity has pulled, no limit; starts over when gravity\'s part of her speed is back to 0)', u: '%/s', lo: 0, hi: 200, st: 1, d: 0, ch: 'all', v: function () { return GRAMP * 100; }, set: function (x) { GRAMP = x / 100; } },
    { k: 'phys.airGrip', l: 'Air Grip (share of steering left in the air)', u: 'x', lo: 0, hi: 1, st: 0.01, d: 0.35, ch: 'all', v: function () { return AIR_GRIP; }, set: function (x) { AIR_GRIP = x; } }
  ];
  ['yaw', 'pitch', 'roll'].forEach(function (ax) {                // Camera Follow (Surface Run, phase 6): four built-in dials per axis
    var N = ax.charAt(0).toUpperCase() + ax.slice(1), D = { yaw: [100, 4, 0, 0], pitch: [100, 3, 0, 60], roll: [100, 3, 0, 100] }[ax];
    DIALS.push({ k: 'cam.' + ax + 'Follow', l: 'Camera Follow, ' + N + ': how closely the camera turns with the surface (0 = stays with the world, 100 = locked to her)', u: '%', lo: 0, hi: 100, st: 1, d: D[0], ch: 'all', v: function () { return CAM_F[ax].k * 100; }, set: function (x) { CAM_F[ax].k = x / 100; } });
    DIALS.push({ k: 'cam.' + ax + 'Ease', l: 'Camera Follow, ' + N + ': how fast it catches up (per second)', u: '/s', lo: 0.2, hi: 30, st: 0.1, d: D[1], ch: 'all', v: function () { return CAM_F[ax].ease; }, set: function (x) { CAM_F[ax].ease = x; } });
    DIALS.push({ k: 'cam.' + ax + 'Speed', l: 'Camera Follow, ' + N + ': starts following from this speed', u: 'Zips', lo: 0, hi: 160, st: 1, d: D[2], ch: 'all', v: function () { return CAM_F[ax].spd; }, set: function (x) { CAM_F[ax].spd = x; } });
    DIALS.push({ k: 'cam.' + ax + 'Angle', l: 'Camera Follow, ' + N + ': starts following once the surface is this far ' + (ax === 'yaw' ? 'from level' : ax === 'pitch' ? 'pitched' : 'banked'), u: '°', lo: 0, hi: 180, st: 1, d: D[3], ch: 'all', v: function () { return CAM_F[ax].ang; }, set: function (x) { CAM_F[ax].ang = x; } });
  });
  var STAT_GROUPS = [                                            // the Stats tab's headings, in order, and the stats under each (names, keys and values as in DIALS)
    ['Running', ['stat.top', 'stat.accelT', 'stat.driveFade', 'stat.brake', 'stat.fric', 'stat.overDrag', 'stat.sidestep', 'stat.water']],
    ['Grip and Turning', ['stat.gripZ', 'stat.driftGrip', 'stat.wallGrip', 'stat.fadeWall']],
    ['Slopes', ['stat.fadeSlope', 'stat.fadeFric', 'stat.minUp']],
    ['Gravity and Air', ['stat.jumpH', 'stat.grav', 'stat.fall']],
    ['Body', ['stat.hearts', 'stat.colH', 'stat.colW', 'stat.fpDecel', 'stat.fpForce']],
    ["Molly's Moves", ['stat.strafe', 'stat.rpTime', 'stat.rpSpeed', 'stat.bounceKeep', 'stat.slamAcc', 'stat.slamMax', 'stat.dashRate', 'stat.dashMax', 'stat.fpMin']],
    ["Comet's Moves", ['stat.hovFp', 'stat.skim', 'stat.starForce']],
    ['Lock Heading (Molly and Comet)', ['stat.lhCool', 'stat.lhTripDeg', 'stat.lhTripZips']]
  ];
  function dialRow(k) { for (var i = 0; i < DIALS.length; i++) if (DIALS[i].k === k) return DIALS[i]; return null; }
  function dialDef(k) { var r = dialRow(k); return r ? r.d : undefined; }
  function statDialDefs() { var o = {}; DIALS.forEach(function (r) { if (!r.set) o[r.k] = r.d; }); return o; }   // the stat dials' defaults, for RIGCFG
  function dialSet(k, x) { var r = dialRow(k); if (!r || !r.set || !isFinite(x)) return false; r.set(Math.max(r.lo, Math.min(r.hi, +x))); return true; }   // a built-in dial, held to its range
  function dialsReset() { DIALS.forEach(function (r) { if (r.set) r.set(r.d); }); }
  // The rules, written out for the Physics panel, each with its value right now (display units). PHYS (physics.js) holds this step's results.
  var PHYS_RULES = [
    { l: 'Acceleration', f: 'ACCEL = top speed / time to top speed', u: 'Zips/s²', v: function () { return ACCEL / TILE; } },
    { l: 'Jump Speed', f: 'JUMP_V = √(2 × GRAV × JUMP_H)', u: 'Zips', v: function () { return JUMP_V / TILE; } },
    { l: 'Slope Pull', f: 'slA = GRAV × sin(slope), split along her heading (pull) and across it (fall line)', u: 'Zips/s²', v: function () { return PHYS.pull / TILE; } },
    { l: 'Friction Now', f: 'FRIC (× ½ in the Barrier) × (1 + Water Slowdown) (× cos(slope) with Friction Fades on Slopes); × Braking Strength holding S', u: 'Zips/s²', v: function () { return PHYS.fricN / TILE; } },
    { l: 'Braking', f: 'FRIC × BRAKE_MULT', u: 'Zips/s²', v: function () { return FRIC * BRAKE_MULT / TILE; } },
    { l: 'Turn Radius', f: 'speed² / GRIP (× Grip While Drifting, Air Grip, wall and slope fades)', u: 'units', v: function () { return speed * speed / GRIP; } },
    { l: 'Fastest Turn', f: 'min(MAX_TURN, GRIP / speed)', u: 'rad/s', v: function () { return Math.min(MAX_TURN, GRIP / Math.max(speed, 1)); } },
    { l: 'Fall', f: 'vy = pushes + gravity\'s part; gravity\'s part −= GRAV × dt, held to −Terminal Velocity', u: 'Zips', v: function () { return vy / TILE; } },
    { l: 'Uphill Floor', f: 'running uphill: speed ≥ MIN_UP (if she was at or above it)', u: 'Zips', v: function () { return MIN_UP / TILE; } },
    { l: 'Drive', f: 'ACCEL (× √(share left ÷ Fading Drive) over its last share of top speed), up to top speed', u: 'Zips/s²', v: function () { return ACCEL / TILE; } },
    { l: 'Stick', f: 'on Surface Run: the surface\'s push = speed along the path² × its curve + gravity\'s part into it; under 0 she leaves it (shown as a share of gravity)', u: '× GRAV', v: function () { return wallOn ? PHYS.stick : 1; } },
    { l: 'Overspeed Drag', f: 'past top speed while driving: OVER_DRAG (FRIC if below 0) × ½ in the Barrier × (1 + Water Slowdown), down to top speed', u: 'Zips/s²', v: function () { return (OVER_DRAG < 0 ? FRIC : OVER_DRAG) / TILE; } }
  ];
  function physLive() {                                         // the Physics Readout's numbers (display units)
    vpTo(speed); vpY(vy);                                       // settle the Velocity Parts first (books only: movement never reads them)
    return { speed: speed / TILE, slope: grounded ? slDeg : 0, pull: PHYS.pull / TILE, drive: keys.w ? ACCEL / TILE : 0, fric: PHYS.fricN / TILE,
      radius: speed * speed / GRIP, vy: vy / TILE, lim: PHYS.lim || '', grounded: !!grounded,
      vDrive: VP.drive / TILE, vGrav: VP.grav / TILE, vPush: VP.push / TILE, vyGrav: VP.gy / TILE, vyPush: VP.py / TILE, rampG: 1 + GRAMP * VP.tg, rampA: 1 + GRAMP * VP.ta, stick: wallOn ? PHYS.stick : null };   // Velocity Parts (Zips)
  }
  window.__physDials = { rows: DIALS, groups: STAT_GROUPS, rules: PHYS_RULES, def: dialDef, set: dialSet, reset: dialsReset, live: physLive };   // for the Rig Editor (its own script) and Dev Mode
