  // ---- Physics Engine, ground (phase 7b): her move along the ground in small sub-steps, moved here from loop.js unchanged. Each sub-step runs gravity in the air,
  // the wall check (Relative Slope Check), bumps, following the ground, launches off lips, losing her footing on ground too steep, and landing or the Barrier bounce.
  var BUMP_LOSS = 30 * TILE, BUMP_HURT = 50 * TILE, BUMP_COOL = 1;   // bumps (built-in dials): speed lost hitting a solid or a ledge face, the speed into it that costs a heart, seconds before the next can cost anything
  function lowTop(x, z, fx, fz, feet) {   // the ledge or steep face she hit: [x, z, height] where it tops out, within 4 units ahead, on ground she can stand on no more than half her Collision Box Height above her feet; else null
    var max = feet + PLAYER_H / 2, d, px, pz, h, h2;
    for (d = 0; d <= 4; d += 0.25) {
      px = x + fx * d; pz = z + fz * d; h = groundH(px, pz); if (h > max) return null;
      h2 = groundH(px + fx, pz + fz);
      if (h2 <= max && h2 - h <= CLIMB_SLOPE && !tooSteep(px, pz)) return [px, pz, h];
    }
    return null;
  }
  function physMove(sdt, now, wSlow, cfac) {
    var fx = -Math.sin(heading), fz = -Math.cos(heading);
    var moveDist = speed * cfac * sdt;
    var steps = wallOn || clmOn ? 0 : Math.max(1, Math.ceil(moveDist / 0.4), Math.ceil(sdt / 0.017));
    var stepLen = moveDist / steps, hdt = sdt / steps;
    var pp = player.position, blocked = false, bumpTurned = false;
    // Relative Slope Check: running (10 Zips or more) she can climb ground up to CLIMB_SLOPE's angle steeper than the slope she is on
    // along her heading, never less than she could from level ground, and only onto a steep surface at least a unit wide (slopeWide)
    var climbRise = CLIMB_SLOPE;
    if (grounded && Math.abs(speed) >= STEEP_REL_MIN) { var crA = Math.atan(sgx * fx + sgz * fz) + Math.atan(CLIMB_SLOPE); if (crA > Math.atan(CLIMB_SLOPE)) climbRise = crA >= Math.PI / 2 ? Infinity : Math.tan(crA); }
    for (var si = 0; si < steps; si++) {
      var bumpedStep = false;
      if (grounded || ballOn) fallTop = pp.y; else if (pp.y > fallTop) fallTop = pp.y;
      if (!grounded) physAir(hdt, wSlow);                    // the Physics Engine: gravity in the air
      if (!blocked) {
        var ox = pp.x, oz = pp.z;
        pp.x += fx * stepLen;
        pp.z += fz * stepLen;
        var c0x = pp.x, c0z = pp.z;
        var hitSolid = collide();
        var gH = groundH(pp.x, pp.z);
        var bumpNX = 0, bumpNZ = 0, bumped = false, ledgeHit = false;
        if (hitSolid) {
          bumpNX = pp.x - c0x; bumpNZ = pp.z - c0z; bumped = true;          // pushed out of a trunk or wall: the way she was pushed is its surface normal
        } else if (gH > pp.y + CLIMB_SLOPE * stepLen + 0.03 && !(gH <= pp.y + climbRise * stepLen + 0.03 && slopeWide((ox + c0x) / 2, (oz + c0z) / 2, fx, fz))) {
          bumpNX = groundH(c0x - 1.25, c0z) - groundH(c0x + 1.25, c0z) + 0.5 * (groundH(c0x - 3.5, c0z) - groundH(c0x + 3.5, c0z));     // a ledge face: it faces downhill (sampled wide, so a rough rock face cannot send her off at an odd angle)
          bumpNZ = groundH(c0x, c0z - 1.25) - groundH(c0x, c0z + 1.25) + 0.5 * (groundH(c0x, c0z - 3.5) - groundH(c0x, c0z + 3.5));
          pp.x = ox; pp.z = oz; bumped = true; ledgeHit = true;
        }
        if (bumped) {
          bumpedStep = true;
          var slidingOn = now - bumpTouchAt < 150; bumpTouchAt = now;   // in contact on the step before too: an unbroken slide along the face, not a new hit
          // A collision no longer stops her: she glances off along the surface (a head-on hit goes whichever way the camera favours),
          // and, once every quarter second, loses 30 Zips and shakes the camera. At 50 Zips or more, outside the Barrier, it costs a heart.
          var bl = Math.sqrt(bumpNX * bumpNX + bumpNZ * bumpNZ);
          if (bl < 1e-6) { bumpNX = -fx; bumpNZ = -fz; bl = 1; }
          bumpNX /= bl; bumpNZ /= bl;
          var bdn = fx * bumpNX + fz * bumpNZ, btx = fx - bdn * bumpNX, btz = fz - bdn * bumpNZ, btl = Math.sqrt(btx * btx + btz * btz);
          var headOn = btl < 0.3;                                  // within about 17 degrees of head-on: it stops her instead of spinning her off
          if (btl < 0.15) {
            var cfx = -Math.sin(yaw), cfz = -Math.cos(yaw), sgn = (cfx * -bumpNZ + cfz * bumpNX) >= 0 ? 1 : -1;
            btx = -bumpNZ * sgn; btz = bumpNX * sgn; btl = 1;
          }
          var low = ledgeHit && bdn < 0 && now >= bumpUntil && speed * -bdn >= BUMP_HURT && !ballOn && !invulnMode && hp > 0 && pyrDmg(1) > 0 && lowTop(c0x, c0z, fx, fz, pp.y);
          if (low) {   // Faceplant instead of damage: a hit that would cost a heart, on her lower half, trips her up onto it instead, keeping her speed and heading
            if (hovOn) setHover(false, true);
            fpOn = true; fpSpeed = speed; fpHead = heading; shake(0.5);
            var drop = grounded ? 0 : Math.max(0, fallTop - low[2]);
            pp.x = low[0]; pp.z = low[1]; pp.y = fallTop = low[2]; grounded = true; physVyTo(0); gradAt(pp.x, pp.z); sgx = ggx; sgz = ggz;
            if (drop) landFall(drop);
          } else if (bdn < 0 && now >= bumpUntil && speed > 0.5 && !(slidingOn && speed * -bdn < BUMP_HURT)) {   // only a real hit, heading into it, and at most once a second; not a glancing slide she has been in all along (it just goes on sliding)
            btx /= btl; btz /= btl;
            if (!headOn) {
              fx = btx; fz = btz;
              var newH = Math.atan2(-fx, -fz), dH = Math.atan2(Math.sin(newH - heading), Math.cos(newH - heading));
              physHeadingTo(newH);
              yaw += Math.max(-0.8, Math.min(0.8, dH));
              bumpTurned = true;
            }       // the camera swings round with her (by up to about 45 degrees), so she does not just steer back into it
            bumpUntil = now + BUMP_COOL * 1000;                          // a full second before another collision can cost her anything. In between she is only pushed clear, never turned, so she cannot circle a trunk
            var wasFast = speed * -bdn >= BUMP_HURT;           // a heart goes only if the part of her speed driving straight into the surface is 50 Zips or more, so a glancing blow is safe
            physSpeedTo(headOn ? 0 : Math.max(0, speed - BUMP_LOSS));
            if (wasFast && !ballOn && !invulnMode && hp > 0 && pyrDmg(1) > 0) { hp = Math.max(0, hp - pyrDmg(1)); drawHearts(); flashHurt(); } else shake(0.28);
            stepLen = speed * cfac * hdt;
            if (speed <= 0.01) blocked = true;
          } else if (ledgeHit && bdn < 0 && -Math.sin(yaw) * bumpNX - Math.cos(yaw) * bumpNZ < -0.954) {   // held against it, the camera within about 17 degrees of straight into the face: she stands there, her speed 0
            physSpeedTo(0); stepLen = 0; blocked = true;
          } else if (ledgeHit && bdn < 0 && btl > 1e-6) {    // a ledge face again within the second: no penalty, she just slides along it (a straight face cannot spin her round)
            fx = btx / btl; fz = btz / btl; physHeadingTo(Math.atan2(-fx, -fz)); stepLen = speed * cfac * hdt;
            var ax = ox + fx * stepLen + bumpNX * 0.02, az = oz + fz * stepLen + bumpNZ * 0.02;   // and this step is taken along it: held at a slant, every step runs into the face, so turning her alone left her pinned there
            if (groundH(ax, az) <= pp.y + CLIMB_SLOPE * stepLen + 0.03) { pp.x = ax; pp.z = az; collide(); }
          } else if (ledgeHit) {                              // a ledge face that stopped the step but is not being run into (along it, or its sampled face points away): she cannot move, so her speed goes too, instead of staying on while she stands pinned
            physSpeedTo(0); stepLen = 0; blocked = true;
          }
        }
      }
      var g = groundH(pp.x, pp.z);
      if (grounded) {
        // She follows the ground at whatever angle it runs, carrying her speed along it. Only a sudden change in the angle (a lip,
        // a cliff, the top of a ramp) throws her into the air, and then she leaves at the angle she was running.
        gradAt(pp.x, pp.z);
        if (bumpTurned || bumpedStep) { bumpTurned = false; sgx = ggx; sgz = ggz; if (pp.y - g < 3) pp.y = Math.min(pp.y, g + 0.05); }   // she has just hit something and been pushed clear: the ground under her is not a lip, so it never throws her into the air
        var dNow = -(ggx * fx + ggz * fz), runDrop = -(sgx * fx + sgz * fz);
        if (pp.y - g > 0.05 && (Math.atan(dNow) - Math.atan(runDrop) > LAUNCH_ANGLE || pp.y - g > 0.35 + Math.max(0, dNow, runDrop) * Math.max(stepLen, 0.4))) {
          grounded = false; physSpeedTo(speed * (1 / Math.sqrt(1 + runDrop * runDrop))); cfac = 1; physVyTo(Math.max(-TERM_V, Math.min(40, -speed * runDrop)));
        } else if (!ballOn && (Math.abs(speed) >= STEEP_REL_MIN ? tooSteep(pp.x, pp.z, sgx, sgz) : tooSteep(pp.x, pp.z)) && !lowPoint(pp.x, pp.z)) {   // Relative Slope Check: running, judged against the slope she is on (sgx, sgz); slow, against level ground
          pp.y = g; grounded = false; physVyTo(Math.min(vy, 0)); cfac = 1;   // ground this steep is not somewhere to stand: she loses her footing and slides down it
        } else {
          pp.y = g;
          var kq = Math.min(1, Math.max(stepLen, 0.4) / 6);
          sgx += (ggx - sgx) * kq; sgz += (ggz - sgz) * kq;
        }
      }
      var slidSteep = false;
      if (!grounded && pp.y <= g && !ballOn && vy <= 0 && tooSteep(pp.x, pp.z)) {   // come down on ground too steep to stand on: no landing. She slides down it, moved downhill as far as she sank, so she stays on its face and falls along it
        var sgl = Math.sqrt(ggx * ggx + ggz * ggz), sink = g - pp.y, smv = Math.min(2, sink / sgl + 0.02), sux = ggx / sgl, suz = ggz / sgl, sn0 = Math.max(1, Math.ceil(smv / 0.2)), sbt = smv, sbg = 1e9, sk;
        for (sk = 1; sk <= sn0; sk++) { var st1 = smv * sk / sn0, sg1 = groundH(pp.x - sux * st1, pp.z - suz * st1); if (sg1 < sbg) { sbg = sg1; sbt = st1; } else if (sg1 > sbg + 0.05) break; }   // no further than the lowest point on the way: in a narrow cone or V the bottom is closer than that, and going past it put her on the far face, sliding back and forth for ever
        pp.x -= sux * sbt; pp.z -= suz * sbt;
        var g2 = groundH(pp.x, pp.z); if (pp.y < g2) pp.y = g2;
        g = g2; slidSteep = tooSteep(pp.x, pp.z) && !lowPoint(pp.x, pp.z);   // still on the face: no landing this step (at the bottom of a cone or V, with nowhere lower to go, she lands)
      }
      if (!grounded && pp.y <= g && !slidSteep) {
        pp.y = g;
        if (vy <= 0 && ballOn && playing && Math.floor(-vy * BOUNCE_KEEP / TILE) >= 1) { physVyTo(Math.floor(-vy * BOUNCE_KEEP / TILE) * TILE); shake(Math.min(0.3, vy * 0.004)); }   // the Barrier does not land: it bounces back up at half the speed it came down at, keeping its run along the ground
        else if (vy <= 0) { grounded = true; physVyTo(0); gradAt(pp.x, pp.z); sgx = ggx; sgz = ggz; landFall(fallTop - pp.y); }
      }
    }
  }
