  // ---- Brass's moves (the Rig Editor's Brass page sets every number). She has no Strafe, Runner's Pose or Barrier. ----
  // Punch: Q or E. Held, it charges (the speedometer's charge bar): each whole second, up to brass.punch.cMax, adds cDmg hearts, cKnock Zips of knockback and a lunge.
  // Let go and she punches with that hand (E right, Q left): it lands on the nearest mob or Target within reach straight ahead (reach times her Overall scale). No Power cost.
  // A charged punch lunges her forward (her speed raised to lunge Zips times the charge). Knockback shoves a mob straight away from her (a shove of its own that dies away quickly, mobs.js KB_DEC; walls stop it).
  var punCharging = false, punKey = null, punT = 0, punLvl = 0, punCool = 0, punPh = 0, punPT = 0, punW = 0, punMir = false, punPend = null, punLast = null;
  function brassC(k) { return RIGCFG['brass.' + k]; }
  window.__brass = function () { return { char: CHAR, pyr: pyrOn, pyrN: pyrParts ? pyrParts.filter(function (m) { return m.visible; }).length : 0, top: +(RUN_SPEED / TILE).toFixed(2), clm: clmOn, pull: !!clmPull, clmV: [+(clmVU / TILE).toFixed(2), +(clmVS / TILE).toFixed(2)], nrm: [+clmNX.toFixed(2), +clmNZ.toFixed(2)], pyrT: pyrT, pyrUsed: pyrUsed, pyrB: +pyrBlend.toFixed(3), clmB: +clmBlend.toFixed(3), clmPh: +clmPh.toFixed(3), armSig: pyrSig, armN: pyrParts ? pyrParts.length : 0, charging: punCharging, lvl: punLvl, ph: punPh, cool: +punCool.toFixed(2), last: punLast, speed: +(speed / TILE).toFixed(2), H: +PLAYER_H.toFixed(2), R: +PLAYER_RADIUS.toFixed(2), rot: +player.rotation.y.toFixed(3) }; };
  window.__brassBone = function (n) { var b = mollyRoot && mollyRoot.getObjectByName(n); return b ? b.quaternion.toArray().map(function (v) { return +v.toFixed(4); }) : null; };   // (tests)
  function punchPress(code) {
    if (!playing || punCharging || fpOn || punCool > 0 || punPh > 1) return;
    punCharging = true; punKey = code; punT = 0; punLvl = 0;
    punPh = 1; punPT = 0; punW = 0; punMir = code === 'KeyQ'; punPend = null;
  }
  function punchParams(lvl) { var m = pyrOn ? brassC('pyr.punch') : 1; return { dmg: (brassC('punch.dmg') + brassC('punch.cDmg') * lvl) * m, knock: brassC('punch.knock') + brassC('punch.cKnock') * lvl, lvl: lvl }; }
  function punchRelease() {                                      // let go (or fully charged and let go): the strike starts; it lands at the end of the swing
    if (!punCharging) return; punCharging = false; punKey = null;
    punPend = punchParams(punLvl); punPh = 2; punPT = 0; punW = 1;
    punCool = brassC('punch.cool');
    var mx = Math.max(1, Math.round(brassC('punch.cMax')));
    if (punLvl > 0) { var lu = brassC('punch.lunge') * TILE * punLvl / mx; if (speed < lu) physSpeedTo(lu); }   // a charged punch lunges her forward
  }
  function punchLand(pr, now) {                                  // the strike: the nearest mob or Target straight ahead, within reach
    var rot = player.rotation.y, fx = -Math.sin(rot), fz = -Math.cos(rot), pp = player.position, reach = Math.max(0.1, brassC('punch.reach')) * Math.max(0.05, mollyScale);
    var y0 = pp.y, y1 = pp.y + PLAYER_H, side = PLAYER_RADIUS + 0.6 * mollyScale, best = null, bd = 1e9, j;
    for (j = 0; j < MOBS.length; j++) {
      var e = MOBS[j]; if (e.dead || level !== 3 || !e.act) continue;
      var dx = e.x - pp.x, dz = e.z - pp.z, al = dx * fx + dz * fz, sd = Math.abs(dx * fz - dz * fx);
      if (al < -e.R || al > reach + PLAYER_RADIUS + e.R || sd > side + e.R) continue;
      if (e.fy > y1 || e.fy + e.H < y0) continue;
      if (al < bd) { bd = al; best = { e: e }; }
    }
    if (level === 3 && SB && SB.targets) {
      var hy = pp.y + PLAYER_H * 0.62;
      for (j = 0; j < SB.targets.length; j++) {
        var tg = SB.targets[j]; if (tg.on || !tg.mv) continue;
        for (var s = 0; s <= reach + PLAYER_RADIUS + 1e-6; s += 0.25) {
          if (s >= bd) break;
          if (sbTargetDist(tg, pp.x + fx * s, hy, pp.z + fz * s).d < 0.4 * mollyScale) { bd = s; best = { tg: tg }; break; }
        }
      }
    }
    punLast = best ? (best.e ? 'mob' : 'target') : 'miss';
    if (!best) return;
    shake(0.15 + 0.1 * pr.lvl);
    if (best.tg) { if (!best.tg.on) { best.tg.hp = (best.tg.hp === undefined ? 1 : best.tg.hp) - pr.dmg; if (best.tg.hp <= 1e-6) sbTargetBreak(best.tg, now); } return; }
    var m = best.e; m.hearts -= pr.dmg; if (m.big) m.restUntil = now + BIG_REST; m.pulse = now; m.flashUntil = now + 1000;
    if (m.hearts <= 1e-6) { killMob(m, now); return; }
    var kx = m.x - pp.x, kz = m.z - pp.z, kl = Math.hypot(kx, kz); if (kl < 1e-6) { kx = fx; kz = fz; kl = 1; }
    m.kbx = kx / kl * pr.knock * TILE; m.kbz = kz / kl * pr.knock * TILE;   // knocked straight away from her (mobs.js: the knockback dies away at KB_DEC)
  }
  function brassInput(dt) {                                      // per step: the charge, the punch's timeline and the Power Pyrarmor uses
    if (!isBrass()) { if (pyrOn) setPyr(false, true); if (clmOn && !clmPull) clmLetGo(); punCharging = false; punPh = 0; punW = 0; return; }
    if (pyrOn && (!pyrParts || pyrRoot !== mollyRoot || window.__brassArmorSig(brassC) !== pyrSig)) pyrArmor();   // a new model, or new armor stats: the armor goes on again
    if (pyrOn && playing) { var pd = Math.min(segCount, brassC('pyr.drain') * dt); pyrT += dt; pyrUsed += pd; setPower(segCount - pd); if (segCount <= 0) setPyr(false); }
    if (playing) punCool = Math.max(0, punCool - dt);
    if (punCharging) {
      if (!playing || fpOn) { punCharging = false; punPh = 0; punW = 0; }
      else { punT += dt; var mx = Math.max(0, Math.round(brassC('punch.cMax'))); if (punLvl < mx && punT >= punLvl + 1) punLvl++; }   // fully charged, she holds it until let go
    }
    if (punPh && playing) {
      punPT += dt;
      if (punPh === 1) punW = Math.min(1, punPT / Math.max(0.01, brassC('punch.in')));
      else if (punPh === 2 && punPT >= brassC('punch.swing')) { if (punPend) { punchLand(punPend, performance.now()); punPend = null; } punPh = 3; punPT = 0; }
      else if (punPh === 3 && punPT >= brassC('punch.hold')) { punPh = 4; punPT = 0; }
      else if (punPh === 4) { punW = 1 - punPT / Math.max(0.01, brassC('punch.out')); if (punW <= 0) { punW = 0; punPh = 0; } }
    }
    if (!playing && punPh === 1) { punPh = 0; punW = 0; }
  }
  // Pyrarmor: 2 toggles it. It costs pyr.cost Power to put on, then pyr.drain a second, and comes off at 0. Top speed pyr.top Zips (her acceleration is unchanged, so she gets there sooner).
  // Damage she takes is times pyr.taken, rounded down to the half heart (so at a half, a half-heart hit does nothing); toxic ground does nothing. Her punch does pyr.punch times the damage.
  // The armor (its own colour, brass.cArmor, lit a little in her colour): octahedrons on her forearms and calves, square pyramids on her shoulders, on her bones (sizes in her bones' own units, so they grow with her Overall scale).
  var pyrOn = false, pyrParts = null, pyrRoot = null, pyrT = 0, pyrUsed = 0;   // pyrT, pyrUsed: game seconds in it and Power it has drained this time (for tests)
  function pyrDmg(d) { if (!pyrOn || !(d > 0)) return d; return Math.floor(d * Math.max(0, brassC('pyr.taken')) * 2 + 1e-9) / 2; }
  window.__pyrDmg = function (d) { return pyrDmg(d); };
  function setPyr(on, quiet) {
    if (on === pyrOn) return;
    if (on) { if (!isBrass()) return; var c = brassC('pyr.cost'); if (segCount < c || segCount <= 0) { powerDeny(); return; } setPower(segCount - c); }
    pyrOn = on; if (on) { pyrT = 0; pyrUsed = 0; } applyStats(); pyrArmor();
  }
  // The armor's pieces on a model's bones (shared with the Rig Editor's preview): C(k) reads brass.k. Returns the meshes (each a child of its bone)
  window.__brassArmor = function (root, C) {
    var out = [], mat = new THREE.MeshStandardMaterial({ color: C('cArmor'), roughness: 0.3, metalness: 0.7, flatShading: true, emissive: C('cTheme'), emissiveIntensity: 0.25 }), sz = Math.max(0.05, C('pyr.size'));
    function a(p, f) { var v = +C('arm.' + p + '.' + f); return isFinite(v) ? v : 0; }
    function put(bone, p, sx) {
      var b = root.getObjectByName(bone); if (!b) return;
      var r = Math.max(0.005, a(p, 's')) * sz, l = Math.max(0.05, a(p, 'l')), geo = p === 'sh' ? new THREE.ConeGeometry(r, r * l, 4) : new THREE.OctahedronGeometry(r);
      var m = new THREE.Mesh(geo, mat); m.position.set(sx * a(p, 'o') * sz, a(p, 'y'), 0); if (p !== 'sh') m.scale.set(1, l, 1); m.rotation.z = -sx * a(p, 't') * Math.PI / 180;
      m.castShadow = true; m.userData.pyr = 1; b.add(m); out.push(m);
    }
    ['L', 'R'].forEach(function (sd) { var sh = root.getObjectByName('Shoulder' + sd), sx = sh && sh.position.x < 0 ? -1 : 1; put('Elbow' + sd, 'fa', sx); put('Knee' + sd, 'cf', sx); put('Shoulder' + sd, 'sh', sx); });
    return out;
  };
  window.__brassArmorSig = function (C) { var a = [C('cArmor'), C('cTheme'), C('pyr.size')]; ['fa', 'cf', 'sh'].forEach(function (p) { ['s', 'l', 'y', 'o', 't'].forEach(function (f) { a.push(C('arm.' + p + '.' + f)); }); }); return a.join(','); };
  var pyrSig = '';
  function pyrArmor() {                                          // build (once per model, and again when the armor's stats change) and show or hide the armor pieces
    var sig = window.__brassArmorSig(brassC);
    if (pyrParts && (pyrRoot !== mollyRoot || sig !== pyrSig)) { pyrParts.forEach(function (m) { if (m.parent) m.parent.remove(m); m.geometry.dispose(); }); if (pyrParts[0]) pyrParts[0].material.dispose(); pyrParts = null; }
    if (!pyrParts && pyrOn && mollyRoot) { pyrRoot = mollyRoot; pyrSig = sig; pyrParts = window.__brassArmor(mollyRoot, brassC); }
    if (pyrParts) pyrParts.forEach(function (m) { m.visible = pyrOn && isBrass(); });
  }
  // Wall climb (in Pyrarmor): hold W into ground too steep to walk (a cliff, a ledge face, a wall) and press Space, on the ground or in the air, and she grabs it.
  // W climbs, S climbs down, A / D go sideways, up to climb.top Zips (reached in climb.accelT s); no time limit. Space jumps her off it (climb.jump Zips away, the camera turns with her).
  // At a top she can stand on, she pulls herself up (climb.pull s). Climbing down onto ground she can stand on, she lets go; so does running out of Power (Pyrarmor comes off).
  // She goes round outside corners (the face turns with her). The ground is a height field, so the face at any height is where the ground first rises to that height: each step she is kept her own radius out from it. (Tree trunks are not climbable.)
  var clmOn = false, clmNX = 0, clmNZ = 1, clmVU = 0, clmVS = 0, clmPull = null;
  function clmFace(x, z, y, nx, nz, s0, s1) {                     // where the ground first rises to height y, walking from (x, z) into the face (along -n) from s0 to s1
    for (var s = s0; s <= s1; s += 0.1) { var px = x - nx * s, pz = z - nz * s; if (groundH(px, pz) >= y) return { x: px, z: pz, s: s }; }
    return null;
  }
  function clmNorm(F, fx, fz) {                                  // the face's outward normal (level) at a face point; facing straight at it if the ground there gives none
    var d = 0.75, gx = groundH(F.x - d, F.z) - groundH(F.x + d, F.z), gz = groundH(F.x, F.z - d) - groundH(F.x, F.z + d), l = Math.hypot(gx, gz);
    return l > 0.2 ? { x: gx / l, z: gz / l } : { x: -fx, z: -fz };
  }
  function clmSteep(F, nx, nz) { var d = 0.5; return (groundH(F.x - nx * d, F.z - nz * d) - groundH(F.x + nx * d, F.z + nz * d)) / (2 * d) > CLIMB_SLOPE; }
  function clmFaceH(h) { physHeadingTo(Math.atan2(clmNX, clmNZ)); player.rotation.y = heading; if (h) yaw = heading; }
  function brassClimbTry() {                                     // Space with W held, in Pyrarmor, facing a face: grab it
    if (clmOn || !isBrass() || !pyrOn || !playing || !(jumpBuf > 0) || !keys.w || fpOn || wallOn) return false;
    var pp = player.position, fx = -Math.sin(heading), fz = -Math.cos(heading), y = pp.y + 0.6 * Math.max(0.5, mollyScale);
    var F = clmFace(pp.x, pp.z, y, -fx, -fz, 0, PLAYER_RADIUS + 1.5 * Math.max(0.5, mollyScale)); if (!F) return false;
    var n = clmNorm(F, fx, fz); if (n.x * -fx + n.z * -fz < 0.5 || !clmSteep(F, n.x, n.z)) return false;   // she must be facing it, and it must be too steep to walk
    clmOn = true; clmNX = n.x; clmNZ = n.z; clmVU = 0; clmVS = 0; clmPull = null; jumpBuf = 0;
    pp.x = F.x + clmNX * PLAYER_RADIUS; pp.z = F.z + clmNZ * PLAYER_RADIUS; pp.y = Math.max(pp.y, groundH(pp.x, pp.z));
    grounded = false; physVyTo(0); physSpeedTo(0); fallTop = pp.y; clmFaceH(false);
    return true;
  }
  function clmLetGo() { clmOn = false; clmPull = null; clmVU = clmVS = 0; }
  function brassClimb(dt) {                                      // one step on the face (the loop skips her usual movement while she climbs)
    var pp = player.position, R = PLAYER_RADIUS;
    physSpeedTo(0); physVyTo(0); grounded = false; fallTop = pp.y;
    if (clmPull) {                                               // pulling up: up to the lip first, then over it
      var P = clmPull; P.t += dt; var u = Math.min(1, P.t / Math.max(0.05, brassC('climb.pull'))), uy = Math.min(1, u / 0.6), ux = Math.max(0, (u - 0.6) / 0.4);
      pp.y = P.y0 + (P.y1 - P.y0) * smooth01(uy); pp.x = P.x0 + (P.x1 - P.x0) * smooth01(ux); pp.z = P.z0 + (P.z1 - P.z0) * smooth01(ux);
      clmFaceH(false);
      if (u >= 1) { pp.y = groundH(pp.x, pp.z); grounded = true; clmLetGo(); }
      return;
    }
    if (!pyrOn || !isBrass() || !playing || fpOn || wallOn) { clmLetGo(); return; }
    if (jumpBuf > 0) {                                           // Space: jump off, away from the face
      jumpBuf = 0; clmLetGo(); physHeadingTo(Math.atan2(-clmNX, -clmNZ)); yaw = heading; player.rotation.y = heading;
      physSpeedTo(Math.max(0, brassC('climb.jump')) * TILE); physVyTo(JUMP_V); pp.x += clmNX * 0.1; pp.z += clmNZ * 0.1; pp.y += 0.02; return;
    }
    var top = Math.max(0, brassC('climb.top')) * TILE, ac = top / Math.max(0.01, brassC('climb.accelT')) * dt;
    var wu = (keys.w ? 1 : 0) - (keys.s ? 1 : 0), ws = (keys.d ? 1 : 0) - (keys.a ? 1 : 0), wl = Math.hypot(wu, ws) || 1;
    var tu = wu / wl * top, ts = ws / wl * top;
    clmVU += Math.max(-ac, Math.min(ac, tu - clmVU)); clmVS += Math.max(-ac, Math.min(ac, ts - clmVS));
    var rx = clmNZ, rz = -clmNX;                                 // her right, facing the face (forward is -n)
    var y1 = pp.y + clmVU * dt, x1 = pp.x + rx * clmVS * dt, z1 = pp.z + rz * clmVS * dt;
    var reach = 2 * R + 4 * Math.max(0.5, mollyScale), F = clmFace(x1, z1, y1, clmNX, clmNZ, -R - 1, reach);
    if (!F && Math.abs(clmVS) > 0.1) {                             // round an outside corner: the face turns toward the side she is going
      var sg = clmVS > 0 ? 1 : -1;
      for (var ai = 1; ai <= 3 && !F; ai++) {
        var an = ai * Math.PI / 6 * sg, ca = Math.cos(an), sa = Math.sin(an), qx = clmNX * ca + rx * sa, qz = clmNZ * ca + rz * sa;
        F = clmFace(x1, z1, y1, qx, qz, -R - 1, reach); if (F) { clmNX = qx; clmNZ = qz; rx = clmNZ; rz = -clmNX; }
      }
    }
    var Fh = clmFace(x1, z1, y1 + 0.35 * PLAYER_H, clmNX, clmNZ, -R - 1, reach);   // the face at her chest
    if (!Fh) {                                                   // nothing that high in front of her: the top. Pull up if it can be stood on and is up about where she is (not the ground past the side of it)
      var B0 = F || { x: x1 - clmNX * R, z: z1 - clmNZ * R }, tx = B0.x - clmNX * (R + 0.5), tz = B0.z - clmNZ * (R + 0.5), th = groundH(tx, tz);
      if (th <= y1 + 0.5 * PLAYER_H && th >= y1 - 0.25 * PLAYER_H && !tooSteep(tx, tz)) { clmPull = { t: 0, x0: pp.x, y0: pp.y, z0: pp.z, x1: tx, y1: th, z1: tz }; return; }
      if (!F) { clmLetGo(); pp.x = x1; pp.z = z1; return; }   // gone past the side of it: she lets go and falls
      y1 = pp.y; clmVU = Math.min(0, clmVU);                     // a top she cannot stand on: she holds at it
    }
    if (!F) { clmLetGo(); return; }
    var g1 = groundH(x1, z1);
    if (clmVU <= 0 && g1 >= y1 - 0.05 && !tooSteep(x1, z1)) { pp.x = x1; pp.z = z1; pp.y = g1; grounded = true; clmLetGo(); return; }   // climbed down onto ground she can stand on
    var n = clmNorm(F, -clmNX, -clmNZ), k = Math.min(1, dt * 10), nx = clmNX + (n.x - clmNX) * k, nz = clmNZ + (n.z - clmNZ) * k, nl = Math.hypot(nx, nz) || 1;
    clmNX = nx / nl; clmNZ = nz / nl;
    pp.x = F.x + clmNX * R; pp.z = F.z + clmNZ * R; pp.y = Math.max(y1, groundH(pp.x, pp.z));
    fallTop = pp.y; clmFaceH(false);
  }
  function brassCharge() { var mx = Math.max(1, Math.round(brassC('punch.cMax'))); return punCharging ? Math.min(1, punT / mx) : 0; }
  // Her poses over the clips: Pyrarmor's changes to her idle / run (ai to ar by her speed, 0 to pyr.top), then the punch (E: pc / ps, Q: qc / qs, over her upper body),
  // and climbing over all of it (her Climb Pose cl and its mirror take turns as she climbs; cu as she pulls up over a top)
  var pyrBlend = 0, clmBlend = 0, clmPh = 0;
  function brassPose(dt) {
    dt = dt || 0;
    var br = isBrass(), cl = br && clmOn;
    pyrBlend += ((br && pyrOn ? 1 : 0) - pyrBlend) * Math.min(1, dt * 8); clmBlend += ((cl ? 1 : 0) - clmBlend) * Math.min(1, dt * 12);
    if (cl && !clmPull) { var ct = Math.max(0.01, brassC('climb.top')) * TILE; clmPh = (clmPh + dt * Math.max(0, brassC('climb.cyc')) * Math.min(1, Math.hypot(clmVU, clmVS) / ct)) % 1; }
    if (!br || !mollyOn || !mollyRoot || !cometRest || (!punPh && pyrBlend < 0.001 && clmBlend < 0.001)) return;
    var bn = mollyRoot; cqBase(bn);
    if (pyrBlend > 0.001) {
      var f = Math.min(1, Math.abs(speed) / (Math.max(1, brassC('pyr.top')) * TILE)), va = cqVals('brass.ai.'), vr = cqVals('brass.ar.'), v = {};
      CQ_KEYS.forEach(function (k) { v[k] = va[k] * (1 - f) + vr[k] * f; });
      cqAdd(bn, CQ_ALL, v, pyrBlend); var hb = bn.getObjectByName('Hips'); if (hb && cometRestPos) { hb.position.y += cometRestPos.y * v.hyf * pyrBlend; hb.position.z += v.hz * pyrBlend; }
    }
    if (punPh) {
      var sw = punPh === 1 ? 0 : punPh === 2 ? smooth01(Math.min(1, punPT / Math.max(0.01, brassC('punch.swing')))) : 1;
      cqOver(bn, CQ_UB, cqVals(punMir ? 'brass.qc.' : 'brass.pc.'), punW, cqVals(punMir ? 'brass.qs.' : 'brass.ps.'), sw);
    }
    if (clmBlend > 0.001) {
      var vc = cqVals('brass.cl.'), s = 0.5 - 0.5 * Math.cos(2 * Math.PI * clmPh), names = ['Hips'].concat(CQ_UB, CQ_LEGS);
      cqOver(bn, names, vc, clmBlend, window.__cometMirror(vc), s);
      if (clmPull) cqOver(bn, names, cqVals('brass.cu.'), clmBlend * smooth01(Math.min(1, clmPull.t / Math.max(0.05, brassC('climb.pull')))));
    }
    cqDone(bn);
  }
