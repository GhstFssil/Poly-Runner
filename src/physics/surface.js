  // ---- Surface Run (Physics Engine phase 6, PHYSICS-PHASE6-PLAN.md): running on a path's own surface at any angle: walls (a bank past 80 degrees),
  // 3D segments (loops, corkscrews, ceilings). She moves over the Path Frames (sbFrames: along, up, across at every sample) by where she is along the
  // path (srI, srT) and across it (srA). The engine's rules are the same as on the ground; only "down the surface" changes: gravity's part along the
  // surface speeds or slows her, its part into the surface goes to Stick. wallOn is true while she is on it (the name is older than loops).
  // Stick: the surface's push on her = speed along the path squared x its curve (kap) + gravity's part into the surface. Under zero she leaves it.
  var srI = 0, srT = 0, srA = 0, srStick = 1, srW = null;        // where she is on the surface, its push on her as a share of gravity (1 on level ground), the frame under her
  var CAM_F = {                                                // Camera Follow (built-in dials, Dev Mode): how closely the camera turns with the surface she runs on, on each axis
    yaw: { k: 1, ease: 4, spd: 0, ang: 0 },                    // k: share it follows (0 = stays with the world, 1 = locked to her); ease: how fast it gets there (per second);
    pitch: { k: 1, ease: 3, spd: 0, ang: 60 },                 // spd: her speed (Zips) and ang: the surface's angle on that axis (degrees) at which it starts following; under either it eases back
    roll: { k: 1, ease: 3, spd: 0, ang: 100 }
  };
  var camFP = 0, camFR = 0;                                    // the pitch and roll the camera is turned through now (radians)
  function srFrame(i, t) {                                     // the surface between samples i and i + 1, a share t of the way along
    var sm = SB.samples, a = sm[i], b = sm[i + 1] || a, u = 1 - t;
    var dx = b.x - a.x, dy = b.y - a.y, dz = b.z - a.z, L = Math.sqrt(dx * dx + dy * dy + dz * dz) || 1e-6;
    var tX = a.tX * u + b.tX * t, tY = a.tY * u + b.tY * t, tZ = a.tZ * u + b.tZ * t, tl = Math.sqrt(tX * tX + tY * tY + tZ * tZ) || 1; tX /= tl; tY /= tl; tZ /= tl;
    var uX = a.uX * u + b.uX * t, uY = a.uY * u + b.uY * t, uZ = a.uZ * u + b.uZ * t, d = uX * tX + uY * tY + uZ * tZ; uX -= d * tX; uY -= d * tY; uZ -= d * tZ;
    var ul = Math.sqrt(uX * uX + uY * uY + uZ * uZ) || 1; uX /= ul; uY /= ul; uZ /= ul;
    var aX = tY * uZ - tZ * uY, aY = tZ * uX - tX * uZ, aZ = tX * uY - tY * uX;
    var th = a.th * u + b.th * t, fl = Math.hypot(tX, tZ), cl = Math.hypot(aX, aZ);
    return { i: i, t: t, L: L, cx: a.x + dx * t, yc: a.y + dy * t, cz: a.z + dz * t, tX: tX, tY: tY, tZ: tZ, uX: uX, uY: uY, uZ: uZ, aX: aX, aY: aY, aZ: aZ,
      th: th, pch: (a.pch || 0) * u + (b.pch || 0) * t, rl: (a.roll || 0) * u + (b.roll || 0) * t, kap: (a.kap || 0) * u + (b.kap || 0) * t,
      hw: ((a.w || SB.width) * u + (b.w || SB.width) * t) / 2, r: Math.atan2(-aY, uY),
      fx: fl > 1e-3 ? tX / fl : Math.sin(th), fz: fl > 1e-3 ? tZ / fl : -Math.cos(th), lx: cl > 1e-3 ? aX / cl : Math.cos(th), lz: cl > 1e-3 ? aZ / cl : Math.sin(th), cr: cl, sr: -aY };   // fx..sr: the older flat-plan view (bumps, mobs)
  }
  function srAt(w, a) { return [w.cx + w.aX * a, w.yc + w.aY * a, w.cz + w.aZ * a]; }   // a point a across the surface from its centre line
  function srFind(ex, z, y) {                                   // the surface nearest (ex, y, z) (Sandbox x): with a (across) and d (out from the face)
    var best = null, sm = SB.samples;
    sbNear(SB.wallH, ex, z, SB.hwMax + 8, function (p0) {
      var i = p0.i, pa = sm[i], pb = sm[i + 1]; if (!pb) return;
      var vx = pb.x - pa.x, vy = pb.y - pa.y, vz = pb.z - pa.z, L2 = vx * vx + vy * vy + vz * vz; if (L2 < 1e-9) return;
      var L = Math.sqrt(L2), t = ((ex - pa.x) * vx + (y - pa.y) * vy + (z - pa.z) * vz) / L2, tc = Math.max(0, Math.min(1, t)), over = Math.abs(t - tc) * L; if (over > 0.8) return;
      var w = srFrame(i, tc), dx = ex - w.cx, dy = y - w.yc, dz = z - w.cz;
      w.a = dx * w.aX + dy * w.aY + dz * w.aZ; w.d = dx * w.uX + dy * w.uY + dz * w.uZ;
      w.sc = Math.abs(w.d) + over * 2 + Math.max(0, Math.abs(w.a) - w.hw) * 2;
      if (!best || w.sc < best.sc) best = w;
    });
    return best;
  }
  function srAdvance(i, t, L, ds) {                             // move ds along the surface from (i, t) over joined surface samples: {i, t, L, end}
    var sm = SB.samples, end = 0; t += ds / L;
    function len(k) { var p = sm[k], q = sm[k + 1]; return Math.sqrt((q.x - p.x) * (q.x - p.x) + (q.y - p.y) * (q.y - p.y) + (q.z - p.z) * (q.z - p.z)) || 1e-6; }
    while (t > 1) { var nx = sm[i + 2]; if (nx && sm[i + 1].wl && nx.wl && !nx.brk) { var L2 = len(i + 1); t = (t - 1) * L / L2; L = L2; i++; } else { t = 1; end = 1; break; } }
    while (t < 0) { var pv = sm[i - 1]; if (pv && pv.wl && sm[i].wl && !sm[i].brk) { var L3 = len(i - 1); t = 1 + t * L / L3; L = L3; i--; } else { t = 0; end = -1; break; } }
    return { i: i, t: t, L: L, end: end };
  }
  function srSet(w, a) {                                       // she is on surface w, a across it
    srW = w; srI = w.i; srT = w.t; srA = a; wallR = w.r; wallNx = w.uX; wallNz = w.uZ;
    var p = srAt(w, a); player.position.set(L3_X + p[0], p[1], p[2]);
  }
  function srPush(w, vf) { return (w.kap * vf * vf) / GRAV + w.uY; }   // Stick, as a share of gravity: the curve's push plus gravity's part into the surface
  function srLeave(w, vf, vl, kn, now) {                       // off the surface: her velocity along it, across it and the kick out from it become an ordinary flight
    var vx = vf * w.tX - vl * w.aX + kn * w.uX, vyy = vf * w.tY - vl * w.aY + kn * w.uY, vz = vf * w.tZ - vl * w.aZ + kn * w.uZ, hs = Math.hypot(vx, vz), h0 = heading;
    if (hs > 0.5) heading = Math.atan2(-vx, -vz);
    speed = hs; vy = vyy; grounded = false; wallOn = false; srW = null; wallCool = now + 250; yaw += wrapA(heading - h0); fallTop = player.position.y; vpTo(speed); vpY(vy);
  }
  var wallPY = 0, wallPN = 0, wallQX = 0, wallQY = 0, wallQZ = 0, WALL_STEEP = 60;   // WALL_STEEP: she cannot run into a surface this many degrees steeper than the one she is on (it stops her like a wall)
  function srBump(w, qx, qz, qy, now) {                         // too steep to run into: put her back where she was, keep only what runs along the face, and treat the hit like any other collision
    var pp = player.position, Hx = -Math.sin(heading), Hz = -Math.cos(heading), along = Hx * w.fx + Hz * w.fz, hn = Math.abs(Hx * w.lx + Hz * w.lz), h0 = heading, sg = along >= 0 ? 1 : -1;
    pp.set(qx, qy, qz);
    var endOn = Math.abs(along) > hn, into = speed * (endOn ? Math.abs(along) : hn);
    if (endOn) speed = 0;                                         // running straight at the foot of the wall along the path: it stops her dead
    else { heading = Math.atan2(-sg * w.fx, -sg * w.fz); speed *= Math.abs(along); yaw += Math.max(-0.8, Math.min(0.8, wrapA(heading - h0))); }   // coming at it from the side: she glances off along it
    if (now >= bumpUntil && into > 0.5) { bumpUntil = now + BUMP_COOL * 1000; if (into >= BUMP_HURT && !ballOn && !invulnMode && hp > 0 && pyrDmg(1) > 0) { hp = Math.max(0, hp - pyrDmg(1)); drawHearts(); flashHurt(); } else shake(0.28); }
  }
  function srEnter(now) {                                       // onto a surface: from the ground beside it, or landing on it
    var pp0 = player.position, qx = wallQX, qy = wallQY, qz = wallQZ; wallQX = pp0.x; wallQY = pp0.y; wallQZ = pp0.z;
    var rise = (now > wallPN && now - wallPN < 200) ? (pp0.y - wallPY) / ((now - wallPN) / 1000) : 0; wallPY = pp0.y; wallPN = now;   // how fast she was rising or falling a moment ago
    if (!SB || !SB.wallH || level !== 3 || wallOn || !playing || now < wallCool) return;
    var pp = player.position, w = srFind(pp.x - L3_X, pp.z, pp.y); if (!w) return;
    var tilt = Math.acos(Math.max(-1, Math.min(1, w.uY))) * 57.29578;
    if (grounded && Math.abs(w.a) <= w.hw + 0.5 && tilt - slDeg > WALL_STEEP) {   // a much steeper face than the ground she is on: she hits it instead of running up it
      var dQ = (qx - L3_X - w.cx) * w.uX + (qy - w.yc) * w.uY + (qz - w.cz) * w.uZ, vIn = -(Math.sin(heading) * w.uX + Math.cos(heading) * w.uZ) * speed;   // where she was a step ago, out from the face; how fast she runs into it
      if ((Math.abs(w.d) < 1.5 && vIn < -0.5) || (dQ * w.d < 0 && Math.abs(w.a) <= w.hw)) { srBump(w, qx, qz, qy, now); return; }   // into it, or through it since the last step (running along beside it is not a hit)
    }
    if (Math.abs(w.a) > w.hw || w.d < (grounded && tilt < 45 ? -2 : -0.8) || w.d > (grounded ? 1.0 : 0.7)) return;   // running on, she steps up onto a gentle start (a loop's foot rises fast: she may be a little under it by the next step)
    var Hx = -Math.sin(heading), Hz = -Math.cos(heading);
    var vyE = grounded ? Math.max(-speed, Math.min(speed, rise)) : vy, hsE = grounded ? Math.sqrt(Math.max(0, speed * speed - vyE * vyE)) : speed;   // her real velocity: the run on the ground, and however fast she was climbing
    var vx = Hx * hsE, vz = Hz * hsE;
    if (vx * w.uX + vyE * w.uY + vz * w.uZ > 2) return;          // moving away from its face
    var vf = vx * w.tX + vyE * w.tY + vz * w.tZ, vl = -(vx * w.aX + vyE * w.aY + vz * w.aZ);   // her velocity on the surface: the part into it is taken away (phase 6a: the surface removes what pushes into it)
    if (srPush(w, vf) < -0.02) return;                            // Stick: it could not hold her (an overhang, or too slow under a curve)
    var h0 = heading; speed = Math.hypot(vf, vl); heading = wrapA(Math.atan2(vl, vf) - w.th); yaw += wrapA(heading - h0);
    wallOn = true; grounded = true; vy = 0; vpY(0); vpTo(speed); sgx = sgz = 0; srStick = srPush(w, vf);
    srSet(w, Math.max(-w.hw, Math.min(w.hw, w.a)));
  }
  function srMove(sdt, now, wSlow) {                            // a step on the surface (loop.js, after steering and her speed)
    var w = srW || srFrame(srI, srT);
    var ps = wrapA(heading + w.th), vf = speed * Math.cos(ps), vl = speed * Math.sin(ps), s0 = speed, g0 = VP.grav;
    var g = GRAV * (1 - (wSlow || 0)) * (1 + GRAMP * VP.tg), gT = -g * w.tY, gA = g * w.aY;   // gravity on the surface: along it (a climb costs speed, a descent adds it) and across it (toward the lower side); Gravity Ramp as on slopes
    vf += gT * sdt; vl += gA * sdt; speed = Math.hypot(vf, vl);
    VP.grav += speed - s0; vpTermGround(vf * gT + vl * gA); vpRampGround(g0, Math.abs(gT) + Math.abs(gA) > 1e-3, sdt);   // gravity's part takes what it gave or took
    if (speed > 0.5) heading += wrapA(Math.atan2(vl, vf) - ps); else { vf = speed * Math.cos(ps); vl = speed * Math.sin(ps); }
    ps = wrapA(heading + w.th); vf = speed * Math.cos(ps); vl = speed * Math.sin(ps);
    srStick = srPush(w, vf); PHYS.stick = srStick;
    if (jumpBuf > 0) { jumpBuf = 0; var kn = (spaceDown ? JUMP_V : JUMP_V * 0.35) * (ballOn ? 0.7071 : 1); srLeave(w, vf, vl, kn, now); return; }   // a jump goes straight out from the surface
    if (srStick < -0.02) { PHYS.lim = 'Stick'; srLeave(w, vf, vl, 0, now); return; }   // Stick: the surface no longer holds her
    var mv = srAdvance(w.i, w.t, w.L, vf * sdt), a2 = srA - vl * sdt;
    var wn = srFrame(mv.i, mv.t), dH = wrapA(w.th - wn.th);       // the surface bends: her heading turns with it, so her angle on it is kept; the camera takes the Camera Follow's share
    heading += dH; if (camFollowOn('yaw', wn)) yaw += dH * CAM_F.yaw.k; else yaw += 0;
    var side = Math.abs(a2) > wn.hw, ac = Math.max(-wn.hw, Math.min(wn.hw, a2));
    srSet(wn, ac);
    if (side || mv.end) {
      var ps2 = wrapA(heading + wn.th), sp0 = speed, pp = player.position;
      srLeave(wn, speed * Math.cos(ps2), speed * Math.sin(ps2), 0, now);
      var gH = groundH(pp.x, pp.z);
      if ((mv.end && !side && Math.abs(pp.y - gH) < 0.8) || (pp.y < gH + 0.3 && pp.y > gH - 6)) { grounded = true; vy = 0; vpY(0); if (mv.end && !side) speed = sp0; pp.y = gH; fallTop = gH; }   // the surface runs out onto the ground (she carries on along it), or she slid off its edge where it meets the ground
    }
  }
  function camFollowOn(ax, w) {                                 // Camera Follow: is this axis following now (her speed and the surface's angle on that axis past their starts)?
    var c = CAM_F[ax]; if (!wallOn || !w || c.k <= 0 || Math.abs(speed) / TILE < c.spd) return false;
    var ang = ax === 'pitch' ? Math.abs(wrapA(w.pch * Math.PI / 180)) : ax === 'roll' ? Math.abs(wrapA(w.rl * Math.PI / 180)) : Math.acos(Math.max(-1, Math.min(1, w.uY)));
    return ang * 57.29578 >= c.ang - 1e-6;
  }
  var camQ = new THREE.Quaternion(), camQ1 = new THREE.Quaternion(), camQ2 = new THREE.Quaternion(), camAx = new THREE.Vector3(), camUp0 = new THREE.Vector3(0, 1, 0);
  function camFollowQ(dt) {                                     // the turn the camera takes about her this frame: the surface's pitch and bank, each eased toward its share (or back to none), about the path's own heading
    var w = wallOn ? srW : null, tp = 0, tr = 0;
    if (w && camFollowOn('pitch', w)) tp = CAM_F.pitch.k * w.pch * Math.PI / 180;
    if (w && camFollowOn('roll', w)) tr = CAM_F.roll.k * w.rl * Math.PI / 180;
    camFP += wrapA(tp - camFP) * Math.min(1, dt * CAM_F.pitch.ease); camFR += wrapA(tr - camFR) * Math.min(1, dt * CAM_F.roll.ease);
    if (Math.abs(camFP) < 1e-4 && Math.abs(camFR) < 1e-4) { camQ.identity(); return null; }
    var th = w ? w.th : (camQ.th || 0); camQ.th = th;
    camQ1.setFromAxisAngle(camAx.set(0, 1, 0), -th);              // the path's heading (three.js turns the other way)
    camQ.copy(camQ1).multiply(camQ2.setFromAxisAngle(camAx.set(1, 0, 0), camFP)).multiply(camQ2.setFromAxisAngle(camAx.set(0, 0, 1), -camFR)).multiply(camQ2.copy(camQ1).invert());
    return camQ;
  }
  var srM = new THREE.Matrix4(), srV1 = new THREE.Vector3(), srV2 = new THREE.Vector3(), srV3 = new THREE.Vector3();
  function srPose() {                                          // her body on the surface: its up is the surface's up, she faces the way she moves along it
    var w = srW; if (!w) return;
    var ps = wrapA(heading + w.th), c = Math.cos(ps), s = Math.sin(ps);
    var fX = w.tX * c - w.aX * s, fY = w.tY * c - w.aY * s, fZ = w.tZ * c - w.aZ * s;
    var rX = fY * w.uZ - fZ * w.uY, rY = fZ * w.uX - fX * w.uZ, rZ = fX * w.uY - fY * w.uX;
    srM.makeBasis(srV1.set(rX, rY, rZ), srV2.set(w.uX, w.uY, w.uZ), srV3.set(-fX, -fY, -fZ)); player.quaternion.setFromRotationMatrix(srM);
  }
  window.__sr = function () { return { i: srI, t: srT, a: srA, stick: srStick, on: wallOn, hw: srW ? srW.hw : null, pch: srW ? srW.pch : null, rl: srW ? srW.rl : null, cool: wallCool, lim: PHYS.lim }; };   // (tests: where she is on Surface Run)
  window.__camUp = function () { return [camera.up.x, camera.up.y, camera.up.z, camFP, camFR]; };   // (tests: Camera Follow)
