  // ---- Physics Engine (PHYSICS.md): how she moves. The constants and the variables the character stats set, the slope under her,
  // and the rules loop.js calls each step: physSlope, physSpeed, physFallLine, physSteer, physAir. Phase 2 moved these here unchanged.
  var RUN_SPEED = 160;     // top speed in world units per second (80 Zips)
  var ACCEL_TIME = 7;      // seconds to go from 0 to top speed, and back to 0
  var ACCEL = RUN_SPEED / ACCEL_TIME;
  var BRAKE_MULT = 3;      // holding S slides her to a stop 3 times faster than coasting: top speed to standing in about 2.3 seconds
  var GRIP = 40;           // most sideways acceleration her feet can give (units/s^2): turn radius = speed^2 / GRIP. Set by the Sideways grip stat (kept in Zips/s^2: 20)
  var MAX_TURN = 7;        // fastest she can swing her direction (rad/s), which is what limits turns at low speed
  var SCRUB = 0.1;         // fraction of her speed lost per radian she turns
  var JUMP_H = 7.2;        // jump apex above her feet: twice her 3.6-unit height
  var GRAV = 40;           // downward acceleration (units/s^2), so the jump takes about 1.2 s. Set by the Gravity stat (kept in Zips/s^2: 20)
  var JUMP_V = Math.sqrt(2 * GRAV * JUMP_H);
  var WALL_GRIP = 1;       // how much of her grip survives on a wall: her grip times this times the cosine of the wall's angle, so a vertical wall gives none at all
  var WALL_FADE = 1;       // that cosine can be switched off (the 'Wall Grip Fades With the Bank' stat): then a wall of any angle leaves her grip x Wall grip
  var SLOPE_FADE = 0;      // the same fade on ordinary ground (the 'Grip Fades on Slopes' stat): off, her grip is the same on any slope; on, it is her grip x the cosine of the slope under her
  var DRIFT_GRIP = 1;      // her grip while a Drift is held, as a multiple of her grip (the 'Grip While Drifting' stat): 1 = the same as always
  var AIR_GRIP = 0.35;     // how much of her steering is left once her feet are off the ground
  var STEP_UP = 1;          // a ledge this small or smaller she just steps up, with no loss of speed
  var CLIMB_SLOPE = 1.05;   // ground steeper than this (rise per unit run, a little over 45 degrees) stops her like a wall
  var DROP_SLOPE = 0.35;   // ground that falls away faster than this leaves her in the air
  var TERM_V = 100;        // Terminal Velocity: the most gravity's own part of her velocity can reach, 50 Zips (units/s); her pushes add on top. Set by the stat (saved as stat.fall)
  var GRAMP = 0;           // Gravity Ramp (share per second): gravity's pull grows by this much for every second it has pulled, without limit, until gravity's part of her velocity is back to 0. A built-in dial (phys.gramp, Dev Mode), one value for every character; was the stat stat.gramp (saved values are dropped). 0: off
  var TERM_SLOPE = 0;      // Terminal Velocity on Slopes (built-in dial, off): when 1, gravity's part along the ground is held to TERM_V too
  var MIN_UP = 60;         // Uphill Floor: running uphill, the slope bleeds her speed down to 30 Zips and no further. Set by the stat (stat.minUp)
  var MUD_GRIP = 60;       // Mud Grip Speed: slower than this on the mud ramp she cannot grip (30 Zips). A built-in dial (phys.mudGrip, Dev Mode)
  var FRIC = 160 / 7;       // friction (units/s^2): her slowdown whenever she is not driving herself (coasting, braking, and past her own top speed unless Overspeed Drag is set). Set by the Friction stat
  var DRIVE_FADE = 0;      // Fading Drive (share of top speed): 0 = her drive is full strength right up to top speed; above 0 it fades to nothing over that last share (x the square root of the share left), so she eases into top speed
  var OVER_DRAG = -1;      // Overspeed Drag (units/s^2): driving past her top speed (downhill, after a push), how fast she bleeds back to it. Below 0: her Friction, as before. Set by the stat
  var FRIC_FADE = 0;       // Friction Fades on Slopes (stat): on, her friction on the ground is x the cosine of the slope (less weight on her feet)
  // Surface-plane movement: on a slope she moves, turns and takes the slope's pull as if the surface were a flat plane. plOn/plHu/plTh describe that plane (downhill heading, tilt)
  var plOn = false, plHu = 0, plTh = 0;
  var wallOn = false, wallCool = 0, wallR = 0, wallNx = 0, wallNz = 0;                   // on a true wall (a path banked past 80 degrees): her bank angle, and a short pause before she can catch a wall again after leaving one
  function wrapA(a) { return Math.atan2(Math.sin(a), Math.cos(a)); }
  function toPl(a) { return Math.atan2(Math.sin(a) * Math.cos(plTh), Math.cos(a)); }      // a horizontal bearing (from downhill) -> the angle it makes along the surface
  function fromPl(p) { return Math.atan2(Math.sin(p), Math.cos(p) * Math.cos(plTh)); }    // and back
  var slA = 0, slDx = 0, slDz = 0, slDeg = 0;        // set by slopeAt: gravity's pull along the surface (units/s^2), the downhill direction, the angle
  function slopeAt(x, z) {
    groundGrad(x, z); var gx = ggx, gz = ggz, m = Math.sqrt(gx * gx + gz * gz);
    if (m < 1e-4) { slA = 0; slDeg = 0; return; }
    slDx = -gx / m; slDz = -gz / m; slDeg = Math.atan(m) * 57.29578;
    slA = GRAV * m / Math.sqrt(1 + m * m);                       // gravity (straight down) projected on the surface: GRAV x sin(angle) along the fall line
  }
  var MUD_FORCE = 0;       // Mud as a Force (built-in dial, off): on, the mud ramp no longer spins her round to face downhill; the fall line's pull turns her, as on any slope
  var FP_FORCE = 0, STAR_FORCE = 0;   // stats, off: Faceplant Skid as a Force (her skid is a friction, so a slope can keep her sliding), Star Charge as a Force (charging a Star Throw brakes her; the slope still pulls)
  var STYLE_BOOST = 20 * TILE, STYLE_LIFT = 44, MOB_BUMP = 0.35;   // built-in dials: a Style Boost jump adds STYLE_BOOST and leaves at STYLE_LIFT up or more; running into a mob keeps MOB_BUMP of her speed
  var LAUNCH_ANGLE = 0.4;  // how sharply the slope under her must steepen (radians, about 23 degrees) to throw her into the air
  var sgx = 0, sgz = 0;    // the ground's gradient as she has been running over it (smoothed over a few units), so turning does not look like a change in slope
  function gradAt(x, z) { groundGrad(x, z); }
  var STEEP_REL_MIN = 10 * TILE;   // Relative Slope Check: at this speed (10 Zips) or more, "too steep" is judged against the slope she is running on; slower, or landing, against level ground
  function tooSteep(x, z, rx, rz) {                             // open ground too steep to stand on: more than CLIMB_SLOPE's angle steeper than the slope (gradient rx, rz) she is on, level ground if none is given. Paths keep their banks and slopes, as do decks, platforms and lanes; she can always stand on those
    gradAt(x, z); if (ggx * ggx + ggz * ggz <= CLIMB_SLOPE * CLIMB_SLOPE || ggPath) return false;
    if (level === 3 && SB) { worldH0(x, z); if (wL2 === 1) return false; }
    if ((rx || rz) && slopeWide(x, z, ggx, ggz)) {                // the angle between the two surfaces (their normals), not the ground's own steepness; a steep blip under a unit wide does not count
      var cs = (1 + ggx * rx + ggz * rz) / Math.sqrt((1 + ggx * ggx + ggz * ggz) * (1 + rx * rx + rz * rz));
      if (cs >= 1 / Math.sqrt(1 + CLIMB_SLOPE * CLIMB_SLOPE)) return false;
    }
    return true;
  }
  function slopeWide(x, z, dx, dz) {                            // Relative Slope Check: is there a steep surface (steeper than CLIMB_SLOPE) at least a unit wide, measured along it, within 0.45 of (x, z) on the line (dx, dz) through it? A micro-slope (a lip, a step) is not
    var dl = Math.sqrt(dx * dx + dz * dz); if (dl < 1e-9) return false; dx /= dl; dz /= dl;
    var k, t, h, hp = groundH(x - dx, z - dz), L = 0, near = false;
    for (k = 1; k <= 40; k++) { t = -1 + k * 0.05; h = groundH(x + dx * t, z + dz * t);
      if (Math.abs(h - hp) > CLIMB_SLOPE * 0.05) { L += Math.sqrt(0.0025 + (h - hp) * (h - hp)); if (Math.abs(t - 0.025) <= 0.475) near = true; if (near && L >= 1) return true; }
      else { L = 0; near = false; }
      hp = h; }
    return false;
  }
  function lowPoint(x, z) {                                     // the bottom of a cone or V too narrow for the ground grid to have a flat spot: steep wherever she stands, but nothing within 1.2 is lower, so there is nowhere to slide to and she can stand
    var g0 = groundH(x, z), r, a;
    for (r = 0.6; r < 1.3; r += 0.6) for (a = 0; a < 8; a++) if (groundH(x + Math.cos(a * Math.PI / 4) * r, z + Math.sin(a * Math.PI / 4) * r) < g0 - 0.05) return false;
    return true;
  }

  // Velocity Parts (phase 4a): her velocity split by what made it. Along her heading the parts drive, grav and push add up to speed; up and down, gy and py add up to vy.
  // Phase 4a only keeps these books: movement still reads speed and vy alone, so nothing moves differently (physics_same.py). The rules below credit their own
  // changes; any change made elsewhere (a dash, a boost, wind, a bump, turn scrub, landing) is settled by vpTo / vpY the next time the engine looks.
  var VP = { drive: 0, grav: 0, push: 0, gy: 0, py: 0, tg: 0, ta: 0 };   // tg, ta: seconds gravity has pulled on the ground and in the air (Gravity Ramp)
  function vpTo(t) {                                           // her speed is now t: a loss comes off every part in proportion, a gain is a push, a stop clears them all
    var s = VP.drive + VP.grav + VP.push, d = t - s;
    if (t === 0) { VP.drive = VP.grav = VP.push = VP.tg = 0; return; }
    if (Math.abs(d) < 1e-6) return;
    if (d < 0 && s > 0 && t > 0) { var k = t / s; VP.drive *= k; VP.grav *= k; VP.push *= k; } else VP.push += d;
  }
  function vpY(v) { if (v === 0) { VP.gy = VP.py = VP.ta = 0; return; } var d = v - VP.gy - VP.py; if (Math.abs(d) >= 1e-6) VP.py += d; }   // her vy is now v: a jump, a launch or wind is a push; landing clears both
  function vpTermGround(down) {                                // Terminal Velocity on Slopes (off by default): gravity's part along the ground held to TERM_V, only while her velocity plus gravity's push points downhill (down > 0); a climb is never held, so gravity always slows it. A stop (that sum 0) clears the parts, so the held amount starts over
    if (!TERM_SLOPE || !(down > 0)) return;
    var x = VP.grav > TERM_V ? VP.grav - TERM_V : 0;
    if (!x) return;
    VP.grav -= x; speed = Math.max(0, speed - x); if (speed === 0) vpTo(0); PHYS.lim = 'Terminal Velocity';
  }
  function vpRampGround(g0, pull, sdt) {                      // Gravity Ramp on the ground: the clock runs while the slope pulls; it starts over when gravity's part reaches 0 or changes sign
    if (g0 * VP.grav < 0 || Math.abs(VP.grav) < 1e-3) VP.tg = 0; else if (pull) VP.tg += sdt;
  }
  function vpPush(t) {                                         // her speed becomes t because something pushed her (wind): the change, gain or loss, is a push
    vpTo(speed); if (t <= 0) { vpTo(0); return; }
    VP.push += t - (VP.drive + VP.grav + VP.push);
  }
  // Engine calls (phase 7a): the one way anything outside src/physics/ changes her speed, vy or heading (tests/core/physics_engine.py checks it).
  // The parts still settle at the engine's next step (vpTo / vpY), exactly as before, so these change nothing in how she moves.
  function physSpeedTo(t) { speed = t; }
  function physVyTo(v) { vy = v; }
  function physHeadingTo(h) { heading = h; }
  // Pushes across the ground (phase 7c): wind and a moving platform's velocity add to hers as a true vector sum, so her speed and heading both change
  function physAddVel(dx, dz, asPush) {
    var vx = -Math.sin(heading) * speed + dx, vz = -Math.cos(heading) * speed + dz, sp = Math.hypot(vx, vz);
    if (sp > 1e-4) { var nh = Math.atan2(-vx, -vz); if (fpOn) fpHead = nh; heading = nh; }
    if (asPush) vpPush(sp); speed = sp; if (fpOn) fpSpeed = Math.max(fpSpeed, sp);
  }
  function physWind(sdt) {                                    // Wind (sandbox's sbWindAt / sbWindDv say where and how hard): returns true when it lifts her off the ground
    var wnd = sbWindAt(player.position.x, player.position.y + 1, player.position.z);
    if (!wnd) return false;
    var wdv = sbWindDv(wnd, -Math.sin(heading) * speed, grounded ? 0 : vy, -Math.cos(heading) * speed, sdt);
    if (wdv <= 0) return false;
    physAddVel(wnd.dx * wdv, wnd.dz * wdv, true);
    if (!grounded) vy += wnd.dy * wdv;
    else if (wnd.dy * wnd.acc > GRAV) { grounded = false; vy = wnd.dy * wdv; player.position.y += 0.02; return true; }   // an upward push that beats gravity lifts her
    return false;
  }
  function physCarry(c) { physAddVel(c[0], c[2], false); vy += c[1]; }   // Platform momentum: leaving a moving platform in the air, its velocity adds to hers
  function physFaceplant(sdt) {                               // Faceplant: she skids at FP_DECEL until she stops, heading locked
    if (FP_FORCE) { speed = Math.max(0, speed - FP_DECEL * TILE * sdt); fpSpeed = speed; }   // as a force: the skid is a friction on her speed, so the slope's pull still acts
    else { fpSpeed = Math.max(0, fpSpeed - FP_DECEL * TILE * sdt); speed = Math.min(speed, fpSpeed); }   // a cap that falls at FP_DECEL
    heading = fpHead;
    if (fpSpeed <= 0.01 && speed <= 0.01) { fpOn = false; speed = 0; }
  }
  function physMudTurn(sdt) {                                 // the mud ramp: she is spun round to face downhill (6 rad/s), unless Mud as a Force is on
    if (MUD_FORCE) return;
    var tg = Math.atan2(-slDx, -slDz), dg = Math.atan2(Math.sin(tg - heading), Math.cos(tg - heading));
    heading = heading + (Math.max(-6 * sdt, Math.min(6 * sdt, dg)));
  }
  function fricCos() { return FRIC_FADE && playing && grounded ? (wallOn ? Math.max(0, srStick) : Math.cos(Math.min(slDeg, 89) * Math.PI / 180)) : 1; }   // Friction Fades on Slopes; on Surface Run x Stick (the surface's push on her as a share of gravity: its general form)
  var PHYS = { pull: 0, sliding: false, perpD: 0, sl: 0, fricN: 0, lim: '', stick: 1 };   // physSlope's results for this step; physSpeed's friction and the limit holding her (for the Physics Readout)
  function physSlope(wSlow) {                                 // Slopes: on the ground, the slope pushes her along its fall line. pull is that push along her heading (+ downhill)
    var pull = 0, sliding = false, perpD = 0, sl = 0;
    if (playing && grounded && !wallOn) {
      slopeAt(player.position.x, player.position.z);
      slA *= (1 - wSlow) * (1 + GRAMP * VP.tg);              // gravity's pull along the slope, less in water, more with Gravity Ramp
      if (slA > 0 && lowPoint(player.position.x, player.position.z)) slA = 0;   // the very bottom of a cone or bowl counts as flat: nowhere within 1.2 is lower, so no pull
      if (slA > 0) {
        sl = slDx * -Math.sin(heading) + slDz * -Math.cos(heading);
        perpD = slDx * -Math.cos(heading) + slDz * Math.sin(heading);
        if (slDeg > 0.5) { plOn = true; plTh = Math.min(slDeg, 80) * Math.PI / 180; plHu = Math.atan2(-slDx, -slDz); var pa0 = toPl(wrapA(heading - plHu)); sl = Math.cos(pa0); perpD = -Math.sin(pa0); }   // measured along the surface
        pull = slA * sl;
        sliding = !keys.w && !keys.s && !starCharging && slA > FRIC * (ballOn ? 0.5 : 1) * (1 + wSlow) * fricCos();   // only where gravity beats friction (charging a Star Throw, friction always holds)
      }
    }
    PHYS.pull = pull; PHYS.sliding = sliding; PHYS.perpD = perpD; PHYS.sl = sl;
  }
  // Speed along her heading: her drive + gravity along the surface - friction. Her drive only works up to her top speed; whenever she is not driving
  // (coasting, braking, or already past her top speed) friction acts instead. Two rules sit on top: running uphill never drops her below 30 Zips, and the mud ramp.
  function physSpeed(pull, sl, acc, wTop, wSlow, mudStall, chg, sdt) {   // returns her friction this step (fricN)
    var fricN = FRIC * (ballOn ? 0.5 : 1);                   // half in the Barrier, like its acceleration
    fricN *= 1 + wSlow;                                      // Water Slowdown: friction x (1 + share)
    var overN = OVER_DRAG < 0 ? fricN : OVER_DRAG * (ballOn ? 0.5 : 1) * (1 + wSlow);   // Overspeed Drag (its own stat, or her friction), before the slope takes any weight off her feet
    if (FRIC_FADE) fricN *= fricCos();                       // Friction Fades on Slopes
    PHYS.fricN = fricN; PHYS.lim = '';
    vpTo(speed); vpY(vy);                                    // Velocity Parts: settle what changed her speed and vy since the last step
    var g0 = VP.grav;
    if (keys.w && !mudStall && !chg) {
      var s0 = speed;
      speed += pull * sdt; VP.grav += pull * sdt;            // gravity along the surface, up or down
      if (speed < wTop) {                                    // her drive, up to her top speed (both less in water)
        var sA = speed, aD = acc * (1 - wSlow), fz = DRIVE_FADE * wTop;
        if (fz > 0 && wTop - speed < fz) { aD *= Math.sqrt((wTop - speed) / fz); PHYS.lim = 'Fading Drive'; }   // Fading Drive: over the last share it eases off to nothing at top speed
        speed = Math.min(wTop, speed + aD * sdt); VP.drive += speed - sA; if (speed >= wTop) PHYS.lim = 'Top Speed';
      }
      else { speed = Math.max(wTop, speed - overN * sdt); vpTo(speed); PHYS.lim = speed > wTop ? 'Past Top Speed' : 'Top Speed'; }  // past it she is not driving: Overspeed Drag (her friction unless set) acts, but cannot take her below what she can hold
      if (pull < 0) { var s1 = speed; speed = s0 >= MIN_UP ? Math.max(speed, MIN_UP) : Math.max(speed, s0); VP.grav += speed - s1; if (speed > s1) PHYS.lim = 'Uphill Floor'; }   // the 30-Zip uphill floor (below it she never loses ground while running): it holds back gravity's part
    } else {
      var fric = keys.s ? fricN * BRAKE_MULT : fricN;
      if (ballOn && playing && !grounded && keys.s) fric = 0;   // S in the air drives the Barrier down, it does not brake it
      if (mudStall) fric = sl < 0 ? fricN * BRAKE_MULT : 0;     // the mud grabs her going up; once she faces down it lets her slide
      if (chg && grounded) fric = STAR_FORCE ? Math.max(fric, fricN * BRAKE_MULT) : Math.max(fric, pull);   // charging a Star Throw: friction holds her against the slope (or, as a force, she brakes)
      speed = Math.max(0, speed + (pull - fric) * sdt);
      VP.grav += pull * sdt; vpTo(speed);                    // gravity's part takes the pull; friction comes off every part in proportion
    }
    vpTermGround(speed * pull); vpRampGround(g0, pull, sdt);
    return fricN;
  }
  function physFallLine(perpD, fricN, chg, mudStall, sdt) {
    if (grounded && !wallOn && slA > 0 && !keys.s && playing && !fpOn) {   // the fall line drags her heading round toward downhill, whether she runs or stands. Running across a slope (along a banked path, say) the pull is stronger still, so it takes real steering to hold a line and from about 55 degrees it cannot be held
      var aP = perpD * slA;   // the part of the slope's pull across her heading (units/s^2): a pure vector sum, no multipliers
      var dpsi;
      if (speed >= 8) { var vP = aP * sdt, sF = speed; dpsi = Math.atan2(vP, speed); speed = Math.hypot(speed, vP); VP.grav += speed - sF; var hd = -Math.sin(heading) * slDx - Math.cos(heading) * slDz; vpTermGround(sF * hd + Math.abs(vP) * Math.sqrt(Math.max(0, 1 - hd * hd))); }   // a true vector sum: her velocity plus the pull, so her direction turns and her speed follows from the new velocity
      else if ((slA > fricN && !chg) || mudStall) dpsi = Math.max(-MAX_TURN * sdt, Math.min(MAX_TURN * sdt, aP / Math.max(speed, 8) * sdt));   // at a crawl or standing a true sum would swing her round at once
      else dpsi = 0;                                           // standing on a slope friction can hold: it does not turn her
      if (plOn) heading = plHu + fromPl(toPl(wrapA(heading - plHu)) + dpsi); else heading += dpsi;
    }
  }
  function physSteer(sdt) {                                   // returns how far her heading turned this step
    var turnStep;
    var maxStep = Math.min(MAX_TURN, GRIP * (driftHeld ? DRIFT_GRIP : 1) / Math.max(speed, 1)) * sdt * (grounded ? 1 : AIR_GRIP) * (wallOn ? WALL_GRIP * (WALL_FADE ? Math.max(0, Math.min(1, srStick)) : 1) : SLOPE_FADE && grounded ? Math.cos(Math.min(slDeg, 89) * Math.PI / 180) : 1);   // on a wall, and (if that stat is on) on a slope, her grip fades with the cosine of the angle
    if (plOn && grounded) {                                // on a slope the turn is made along the surface, exactly as it would be on flat ground
      var phA = toPl(wrapA(heading - plHu)), pyA = toPl(wrapA(yaw - plHu)), stP = Math.max(-maxStep, Math.min(maxStep, wrapA(pyA - phA)));
      var nhA = plHu + fromPl(phA + stP); turnStep = wrapA(nhA - heading); heading = nhA;
      speed *= Math.max(0, 1 - SCRUB * Math.abs(stP));
    } else {
      var want = Math.atan2(Math.sin(yaw - heading), Math.cos(yaw - heading));
      turnStep = Math.max(-maxStep, Math.min(maxStep, want));
      heading += turnStep;
      speed *= Math.max(0, 1 - SCRUB * Math.abs(turnStep));
    }
    return turnStep;
  }
  function physAir(hdt, wSlow) {                              // in the air: gravity (less Fly's lift and water) builds gravity's part of vy until it has cancelled any upward push and she falls at Terminal Velocity (a downward push adds on top); the Barrier's slam instead while S is held
    vpY(vy);
    var slam = ballOn && playing && keys.s, dG = -GRAV * (flyOn ? 1 - cometC('fly.lift') : 1) * (1 - wSlow) * (1 + GRAMP * VP.ta) * hdt, nvy;   // Gravity Ramp: x (1 + ramp x seconds gravity has pulled)
    if (slam) { nvy = Math.max(-SLAM_MAX, vy - SLAM_ACC * hdt); VP.py += nvy - vy; }   // the slam is a push
    else { var tf = -TERM_V - Math.max(0, VP.py), g0 = VP.gy + dG, g1 = Math.max(tf, g0); if (g0 <= tf) PHYS.lim = 'Terminal Velocity'; nvy = vy + (g1 - VP.gy); VP.gy = g1; if (dG) VP.ta += hdt; }
    player.position.y += (vy + nvy) * 0.5 * hdt; vy = nvy;
  }
