  // ---- Brass's moves (the Rig Editor's Brass page sets every number). She has no Strafe, Runner's Pose or Barrier. ----
  // Punch: Q or E. Held, it charges (the speedometer's charge bar): each whole second, up to brass.punch.cMax, adds cDmg hearts, cKnock Zips of knockback and a lunge.
  // Let go and she punches with that hand (E right, Q left): it lands on the nearest mob or Target within reach straight ahead (reach times her Overall scale). No Power cost.
  // A charged punch lunges her forward (her speed raised to lunge Zips times the charge). Knockback shoves a mob straight away from her (a shove of its own that dies away quickly, mobs.js KB_DEC; walls stop it).
  var punCharging = false, punKey = null, punT = 0, punLvl = 0, punCool = 0, punPh = 0, punPT = 0, punW = 0, punMir = false, punPend = null, punLast = null;
  function brassC(k) { return RIGCFG['brass.' + k]; }
  window.__brass = function () { return { char: CHAR, pyr: pyrOn, pyrN: pyrParts ? pyrParts.filter(function (m) { return m.visible; }).length : 0, top: +(RUN_SPEED / TILE).toFixed(2), pyrT: pyrT, pyrUsed: pyrUsed, charging: punCharging, lvl: punLvl, ph: punPh, cool: +punCool.toFixed(2), last: punLast, speed: +(speed / TILE).toFixed(2), H: +PLAYER_H.toFixed(2), R: +PLAYER_RADIUS.toFixed(2), rot: +player.rotation.y.toFixed(3) }; };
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
    if (punLvl > 0) { var lu = brassC('punch.lunge') * TILE * punLvl / mx; if (speed < lu) speed = lu; }   // a charged punch lunges her forward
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
    if (!isBrass()) { if (pyrOn) setPyr(false, true); punCharging = false; punPh = 0; punW = 0; return; }
    if (pyrOn && (!pyrParts || pyrRoot !== mollyRoot)) pyrArmor();   // a new model: the armor goes on it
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
  function pyrArmor() {                                          // build (once per model) and show or hide the armor pieces
    if (pyrParts && pyrRoot !== mollyRoot) { pyrParts.forEach(function (m) { if (m.parent) m.parent.remove(m); m.geometry.dispose(); }); pyrParts = null; }
    if (!pyrParts && pyrOn && mollyRoot) {
      pyrParts = []; pyrRoot = mollyRoot;
      var mat = new THREE.MeshStandardMaterial({ color: brassC('cArmor'), roughness: 0.3, metalness: 0.7, flatShading: true, emissive: brassC('cTheme'), emissiveIntensity: 0.25 }), sz = Math.max(0.05, brassC('pyr.size'));
      function put(bone, geo, y, sy, rz) { var b = mollyRoot.getObjectByName(bone); if (!b) return; var m = new THREE.Mesh(geo, mat); m.position.y = y; m.scale.set(1, sy, 1); m.rotation.z = rz || 0; m.castShadow = true; m.userData.pyr = 1; b.add(m); pyrParts.push(m); }
      ['L', 'R'].forEach(function (sd) {
        put('Elbow' + sd, new THREE.OctahedronGeometry(0.1 * sz), -0.115, 1.5);
        put('Knee' + sd, new THREE.OctahedronGeometry(0.11 * sz), -0.21, 1.9);
        var sh = mollyRoot.getObjectByName('Shoulder' + sd), sx = sh && sh.position.x < 0 ? -1 : 1;
        put('Shoulder' + sd, new THREE.ConeGeometry(0.12 * sz, 0.15 * sz, 4), 0.04, 1, -sx * 0.5);
      });
    }
    if (pyrParts) pyrParts.forEach(function (m) { m.visible = pyrOn && isBrass(); });
  }
  function brassCharge() { var mx = Math.max(1, Math.round(brassC('punch.cMax'))); return punCharging ? Math.min(1, punT / mx) : 0; }
  function brassPose() {                                         // her punch: drawn back while charging, then the strike (pose sets brass.pc / brass.ps over her upper body; Q mirrors them)
    if (!isBrass() || !punPh || !mollyOn || !mollyRoot || !cometRest) return;
    var bn = mollyRoot; cqBase(bn);
    var sw = punPh === 1 ? 0 : punPh === 2 ? smooth01(Math.min(1, punPT / Math.max(0.01, brassC('punch.swing')))) : 1;
    cqOver(bn, CQ_UB, cqVals('brass.pc.', punMir), punW, cqVals('brass.ps.', punMir), sw);
    cqDone(bn);
  }
