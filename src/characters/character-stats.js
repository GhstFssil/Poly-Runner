  // ---- Characters: her player group, the Rig Editor stats (RIGCFG), which character she plays as, and the stat cards ----
  var player = new THREE.Group();
  player.position.y = groundH(0, 0);
  scene.add(player);
  var body = new THREE.Group();
  player.add(body);
  // Barrier: a dodecahedron of solid glowing red energy that she rolls along the ground inside. Hidden until the 2 key.
  var BALL_R = 1.76, ballOn = false, ballAngle = 0;
  // The tunable parts of Molly's moves and the Barrier. The Rig Editor keeps its stats in this browser (runnerRig2); RIGCFG reads them again whenever the editor is closed or saved.
  var RIGCFG = {
    'barrier.radius': 1.76, 'barrier.height': 1.64, 'barrier.spin': 1, 'barrier.sphereAt': 40, 'barrier.squeezeAt': 75, 'barrier.squeezeLen': 5, 'barrier.squeeze': 0.2, 'barrier.stretch': 0.12,
    'barrier.chargeSphere': 2, 'barrier.chargeSqueeze': 3.5, 'barrier.glow': 0.2, 'barrier.glowSize': 1.14, 'barrier.dashLen': 0.32, 'barrier.dashGap': 0.22,
    'barrier.cBody': '#ff2a1f', 'barrier.cEmis': '#b3140c', 'barrier.cEdge': '#ffc7b8', 'barrier.cDash': '#ff9a88', 'barrier.cGlow': '#ff3a2a',
    'm.drift.lean': 28.6, 'm.drift.angle': 15, 'm.drift.time': 0.15, 'm.drift.minZips': 30, 'm.drift.cool': 1, 'm.drift.rate': 9, 'slope.side': 0.85
  };
  var sdd = statDialDefs(); for (var sdk in sdd) RIGCFG[sdk] = sdd[sdk];   // the stats' defaults: the Physics Engine's Dial Table (src/physics/dials.js)
  var MAXHP = 3, WATER_SLOW = 0;   // WATER_SLOW: Water Slowdown, the share water takes off her top speed, acceleration and gravity (and adds to her friction) once she is fully under; in proportion to how deep
  var mollyScale = 1, SLIDE_H = 1, mollyDriftRun = false;   // mollyScale: the Overall scale the model in use was saved with (the Rig Editor's stat). She stands 3.6 units x this, and her collision box (standing and sliding) is multiplied by it too
  // Minions and Big Minions are set in the Rig Editor's Minions panel: their blocks, colours, walk and stats. [Minion, Big Minion]. Speeds in Zips; swing angles in degrees; a damage speed of 0 means never
  var MN_DEF = { scale: [1, 5], radius: [1, 3], headW: [0.9, 0.9], headH: [0.9, 0.9], headD: [0.9, 0.9], torsoW: [0.7, 0.7], torsoH: [1.35, 1.35], torsoD: [0.45, 0.45], armW: [0.3, 0.3], armL: [1.35, 1.35], legW: [0.33, 0.33, .15], legD: [0.4, 0.4, .2], legL: [1.35, 1.35, .4],
    cHead: ['#45484e', '#45484e', '#5b4b73'], cBody: ['#2f3237', '#2f3237'], cLimb: ['#26282c', '#26282c', '#3a3148'], cEye: ['#ff2a1a', '#ff2a1a', '#e8a020'],
    stride: [0.9, 0.9], legSwing: [45.8, 45.8, 20], armSwing: [13.8, 13.8], armRaise: [83.1, 83.1], bob: [0, 0, .12],
    top: [10, 10, 14], acc: [5, 5, 10], see: [100, 100], hearts: [1, 3], dmg: [1, 2], cool: [1.2, 1.2], k1: [20, 20], k2: [0, 0], k3: [0, 0], stomp: [8, 17], cWing: ['#808080', '#808080', '#b8aed0'], wing: [1.5, 1.5, 1.5], flap: [5, 5, 5], orbit: [10, 10, 10], range: [30, 30, 30], fire: [2, 2, 2], bolt: [40, 40, 40], bdmg: [0.5, 0.5, 0.5] };
  for (var mnk in MN_DEF) { RIGCFG['mn.min.' + mnk] = MN_DEF[mnk][0]; RIGCFG['mn.big.' + mnk] = MN_DEF[mnk][1]; RIGCFG['mn.gaz.' + mnk] = MN_DEF[mnk].length > 2 ? MN_DEF[mnk][2] : MN_DEF[mnk][0]; }
  // Comet's moves (the Rig Editor's Comet page). Hover: its own movement stats while it is on. Star Throw: Q or E, held to charge (each second costs power and adds size, damage and range). Speeds in Zips
  var COMET_DEF = { 'comet.hov.cost': 6, 'comet.hov.drain': 1, 'comet.hov.height': 0.5, 'comet.hov.top': 80, 'comet.hov.accelT': 7, 'comet.hov.brake': 3, 'comet.hov.fric': 11.4, 'comet.hov.gripZ': 20, 'comet.hov.jumpH': 7.2,
    'comet.hov.ankle': 0.35, 'comet.hov.back': 0.75, 'comet.hov.spinS': 1.5, 'comet.hov.lean': 12,   // spinS and lean are retired (v208): only cometUpgrade reads them, to fill the per-animation star speeds and the 20 and 40 Zip Hover poses
    'comet.hov.zip0': 0, 'comet.hov.zip1': 20, 'comet.hov.zip2': 40, 'comet.hov.spinA0': 1.5, 'comet.hov.spinA1': 1.5, 'comet.hov.spinA2': 1.5, 'comet.hov.spinB0': 1.05, 'comet.hov.spinB1': 1.05, 'comet.hov.spinB2': 1.05, 'comet.fly.spinA': 1.5, 'comet.fly.spinB': 1.05,   // Hover's three speeds (Zips) and, for each Hover speed and Fly, the ankle stars' (A) and back star's (B) turns a second
    'comet.fly.drain': 4, 'comet.fly.lift': 1, 'comet.fly.arms': 8,
    'comet.star.cost': 1, 'comet.star.range': 50, 'comet.star.dmg': 0.5, 'comet.star.cool': 2, 'comet.star.speed': 100, 'comet.star.size': 1.2, 'comet.star.spin': 4,
    'comet.star.cMax': 3, 'comet.star.cCost': 2, 'comet.star.cSize': 0.5, 'comet.star.cDmg': 0.5, 'comet.star.cRange': 50, 'comet.cStar': '#4fc3ff', 'comet.cGlow': '#a8e6ff',
    // her animations (the Rig Editor's Star throw, Hover and Fly modes), with the Rig Editor's key stats in degrees. Groups: pc the charging pose (right hand; Q mirrors it), pt the follow-through, pf Fly's arms and body, ho the changes while hovering at Hover's first speed (zip0), h2 and h3 at its second and third (zip1, zip2), fl Fly's changes to her legs
    'comet.throw.in': 0.15, 'comet.throw.swing': 0.14, 'comet.throw.rel': 0.6, 'comet.throw.hold': 0.12, 'comet.throw.out': 0.3, 'comet.hold.scale': 0.8, 'comet.hold.out': 0.15,
    'comet.hov.bob': 0.08, 'comet.hov.bobT': 1.6, 'comet.hov.ankleY': 0, 'comet.hov.ankleTilt': 0, 'comet.hov.backD': 0.55, 'comet.hov.backY': 0.15, 'comet.hov.backTilt': 0, 'comet.fly.starY': 0.25, 'comet.fly.starS': 1, 'comet.fly.starTilt': 90 };
  var CQ_KEYS = ['hyf', 'hz', 'hp', 'sp', 'hd', 'aLp', 'aLr', 'aLe', 'aRp', 'aRr', 'aRe', 'hL', 'kL', 'dL', 'hR', 'kR', 'dR', 'p1', 'p2', 'p3', 'tL', 'tR'];   // tL, tR: Leg Twist, round the thigh's own length at the hip (+ toes out)
  (function () {
    var P0 = { pc: { sp: 24, hd: -14, aLp: 45, aLr: 18, aLe: 35, aRp: -55, aRr: 25, aRe: 75 }, pt: { sp: 32, hd: -10, aLp: -25, aLr: 12, aLe: 30, aRp: 115, aRr: 8, aRe: 12 }, pf: { sp: 0, hd: 0, aLp: 170, aLr: 8, aLe: 8, aRp: 170, aRr: 8, aRe: 8 } };
    ['pc', 'pt', 'pf', 'ho', 'h2', 'h3', 'fl'].forEach(function (g) { CQ_KEYS.forEach(function (k) { COMET_DEF['comet.' + g + '.' + k] = (P0[g] && P0[g][k]) || 0; }); });
    COMET_DEF['comet.h2.hp'] = 3; COMET_DEF['comet.h3.hp'] = 6;   // the old lean (12 degrees at Hover's top speed, 80 Zips) at 20 and 40 Zips
  })();
  // Settings saved before v208 had one Hover pose with a lean that grew with her speed, and one star speed (the back star at 0.7 of it): fill the new stats from those, so she looks the same.
  // Only for settings that carry Comet's stats but not the new ones; shared with the Rig Editor (its upgrade)
  function cometUpgrade(o) {
    if (!o || typeof o !== 'object') return o;
    var has = function (k) { return typeof o[k] === 'number'; }, g = function (k) { return has(k) ? o[k] : COMET_DEF[k]; }, any = false, k;
    for (k in o) if (/^comet\.(ho\.|hov\.(lean|spinS)$)/.test(k)) { any = true; break; }
    if (!any) return o;
    if (!has('comet.h2.hp') && !has('comet.h3.hp')) {
      var lean = g('comet.hov.lean'), top = Math.max(1, g('comet.hov.top'));
      [['h2', g('comet.hov.zip1')], ['h3', g('comet.hov.zip2')]].forEach(function (t) { CQ_KEYS.forEach(function (q) { o['comet.' + t[0] + '.' + q] = g('comet.ho.' + q); }); o['comet.' + t[0] + '.hp'] += lean * Math.min(1, Math.max(0, t[1]) / top); });
    }
    if (!has('comet.hov.spinA0') && has('comet.hov.spinS')) { var sp = o['comet.hov.spinS']; [0, 1, 2].forEach(function (i) { o['comet.hov.spinA' + i] = sp; o['comet.hov.spinB' + i] = sp * 0.7; }); o['comet.fly.spinA'] = sp; o['comet.fly.spinB'] = sp * 0.7; }
    return o;
  }
  window.__cometUpgrade = cometUpgrade;
  // A pose stat set's turn for one bone (the Rig Editor's key-pose rules), shared by the game and the Rig Editor's preview
  window.__cometQ = (function () {
    var D = Math.PI / 180, X = new THREE.Vector3(1, 0, 0), Y = new THREE.Vector3(0, 1, 0), Z = new THREE.Vector3(0, 0, 1), qx = function (a) { return new THREE.Quaternion().setFromAxisAngle(X, a * D); }, qy = function (a) { return new THREE.Quaternion().setFromAxisAngle(Y, a * D); }, qz = function (a) { return new THREE.Quaternion().setFromAxisAngle(Z, a * D); };   // made once: it runs for every posed bone, every frame
    return function (n, v) {
      switch (n) {
        case 'Hips': return qx(v.hp); case 'Spine': return qx(v.sp); case 'Head': return qx(v.hd);
        case 'ShoulderL': return qx(-v.aLp).multiply(qz(v.aLr)); case 'ShoulderR': return qx(-v.aRp).multiply(qz(-v.aRr));
        case 'ElbowL': return qx(-v.aLe); case 'ElbowR': return qx(-v.aRe);
        case 'HipL': return qx(-v.hL).multiply(qy(v.tL || 0)); case 'HipR': return qx(-v.hR).multiply(qy(-(v.tR || 0))); case 'KneeL': return qx(v.kL); case 'KneeR': return qx(v.kR); case 'AnkleL': return qx(-v.dL); case 'AnkleR': return qx(-v.dR);
        case 'Pony1': return qx(v.p1); case 'Pony2': return qx(v.p2); case 'Pony3': return qx(v.p3);
      }
      return new THREE.Quaternion();
    };
  })();
  window.__cometMirror = function (v) { var o = {}, k; for (k in v) o[k] = v[k]; [['aLp', 'aRp'], ['aLr', 'aRr'], ['aLe', 'aRe'], ['hL', 'hR'], ['kL', 'kR'], ['dL', 'dR'], ['tL', 'tR']].forEach(function (p) { o[p[0]] = v[p[1]]; o[p[1]] = v[p[0]]; }); return o; };
  for (var ck in COMET_DEF) RIGCFG[ck] = COMET_DEF[ck];
  window.__COMET_DEF = COMET_DEF;
  // Brass's own stats (the Rig Editor's Brass page): her colour, which her Power Line, charge bar, Segs and spawn glow take, the way Comet's take her stars'
  // Punch: Q or E, held to charge (each whole second, up to cMax, adds damage, knockback and the lunge), let go to punch with that hand (E right, Q left). Reach in units at Molly's size (times Brass's Overall scale). Knockback and lunge in Zips
  var BRASS_DEF = { 'brass.cTheme': '#ffc21a',
    'brass.punch.reach': 2, 'brass.punch.dmg': 0.5, 'brass.punch.knock': 15, 'brass.punch.cool': 0.35,
    'brass.punch.cMax': 2, 'brass.punch.cDmg': 0.5, 'brass.punch.cKnock': 15, 'brass.punch.lunge': 15,
    'brass.punch.in': 0.15, 'brass.punch.swing': 0.08, 'brass.punch.hold': 0.12, 'brass.punch.out': 0.25,
    'brass.pyr.cost': 6, 'brass.pyr.drain': 2, 'brass.pyr.top': 40, 'brass.pyr.taken': 0.5, 'brass.pyr.punch': 2, 'brass.pyr.size': 1, 'brass.cArmor': '#8a5a14',
    'brass.climb.top': 20, 'brass.climb.accelT': 0.3, 'brass.climb.jump': 15, 'brass.climb.pull': 0.4,
    'brass.climb.cyc': 2.5 };                                    // climbing: her Climb Pose and its mirror take turns, cyc whole cycles a second at climb.top (slower as she slows; still, she holds where she is)
  // The armor's shapes (v210 stage 4): for each piece, size (s, in her bones' units), stretch along the bone (l, x), place along the bone (y), out to her side (o) and tilt (t, degrees; outward)
  // fa forearm octahedrons (on ElbowL/R), cf calf octahedrons (KneeL/R), sh shoulder square pyramids (ShoulderL/R). All times brass.pyr.size
  var BRASS_ARM = { fa: [0.1, 1.5, -0.115, 0, 0], cf: [0.11, 1.9, -0.21, 0, 0], sh: [0.12, 1.25, 0.04, 0, 29] };
  for (var ap in BRASS_ARM) ['s', 'l', 'y', 'o', 't'].forEach(function (f, i) { BRASS_DEF['brass.arm.' + ap + '.' + f] = BRASS_ARM[ap][i]; });
  (function () {                                                 // her punch's two poses (right hand; Q mirrors them): pc drawn back while charging, ps the strike. The same stat sets as Comet's throw
    // Each hand has its own two (pc / ps: E, her right hand; qc / qs: Q, her left), so Q starts as E's mirrored.
    // Climbing: cl her Climb Pose (it and its mirror take turns), cu her Pull-Up Pose (over a top). Pyrarmor: ai / ar changes to her idle / run (by her speed: 0 to pyr.top).
    var P0 = { pc: { sp: 10, hd: -6, aLp: 50, aLr: 20, aLe: 110, aRp: -45, aRr: 30, aRe: 120 }, ps: { sp: -8, hd: -4, aLp: 45, aLr: 18, aLe: 115, aRp: 88, aRr: 6, aRe: 4 },
      cl: { hp: -8, sp: -6, hd: -20, aLp: 150, aLr: 25, aLe: 40, aRp: 105, aRr: 30, aRe: 95, hL: 55, kL: 95, dL: 10, hR: 10, kR: 35, dR: 10 },
      cu: { hp: 35, sp: 20, hd: -10, aLp: 40, aLr: 30, aLe: 100, aRp: 40, aRr: 30, aRe: 100, hL: 80, kL: 110, hR: 20, kR: 40 },
      ai: { sp: 4, hd: -3, aLr: 10, aRr: 10, aLe: 12, aRe: 12 }, ar: { sp: 6, hd: -4, aLr: 8, aRr: 8 } };
    P0.qc = window.__cometMirror(P0.pc); P0.qs = window.__cometMirror(P0.ps);
    ['pc', 'ps', 'qc', 'qs', 'cl', 'cu', 'ai', 'ar'].forEach(function (g) { CQ_KEYS.forEach(function (k) { BRASS_DEF['brass.' + g + '.' + k] = (P0[g] && P0[g][k]) || 0; }); });
  })();
  for (var bk in BRASS_DEF) RIGCFG[bk] = BRASS_DEF[bk];
  window.__BRASS_DEF = BRASS_DEF;
  var RIGDEF = JSON.parse(JSON.stringify(RIGCFG));
  // Which runner she plays as: 'molly' or 'comet' (the Characters page). Each keeps her own Rig Editor stats (runnerRig2, cometRig) and her own saved model (mollyGlb, cometGlb); Comet starts as a copy of Molly. Mobs' stats always come from Molly's.
  // Brass (v210) is the third: her stats are kept in brassRig, her model under brassGlb.
  var CHARS = ['molly', 'comet', 'brass'], CHAR_NAME = { molly: 'Molly', comet: 'Comet', brass: 'Brass' }, CHAR_KEY = { molly: 'runnerRig2', comet: 'cometRig', brass: 'brassRig' };
  var CHAR = 'molly'; try { var pc0 = localStorage.getItem('pr_char'); if (pc0 === 'comet' || pc0 === 'brass') CHAR = pc0; } catch (e) {}
  function isComet() { return CHAR === 'comet'; }
  function isBrass() { return CHAR === 'brass'; }
  function isMolly() { return CHAR === 'molly'; }
  // The settings each runner ships with (what a fresh browser plays): under whatever this browser has saved, over the built-in numbers above
  var SHIPPED = { molly: {}, comet: {}, brass: {} }; try { SHIPPED.brass = JSON.parse(document.getElementById('brass-settings').textContent); } catch (e) {} try { SHIPPED.molly = JSON.parse(document.getElementById('molly-settings').textContent); } catch (e) {} try { SHIPPED.comet = cometUpgrade(JSON.parse(document.getElementById('comet-settings').textContent)); } catch (e) {}
  function rigStored(ch) {
    var om = null, o = null; try { om = JSON.parse(localStorage.getItem('runnerRig2') || 'null'); o = ch === 'comet' ? cometUpgrade(JSON.parse(localStorage.getItem('cometRig') || 'null')) : ch === 'brass' ? JSON.parse(localStorage.getItem('brassRig') || 'null') : om; } catch (e) {}
    return [o, om];
  }
  function rigOk(v, d) { return v !== undefined && v !== null && typeof v === typeof d && (typeof v !== 'string' || /^#[0-9a-f]{6}$/i.test(v)); }
  function rigPick(k, ch, o, om) { var mn = k.indexOf('mn.') === 0, src = mn ? om : o, sh = mn ? SHIPPED.molly : SHIPPED[ch]; return src && rigOk(src[k], RIGDEF[k]) ? src[k] : sh && rigOk(sh[k], RIGDEF[k]) ? sh[k] : RIGDEF[k]; }
  function rigCfgFor(ch) {                                       // a runner's stats, read fresh (for the Characters page's cards)
    var so = rigStored(ch), o = so[0], c = {};
    for (var k in RIGDEF) c[k] = rigPick(k, ch, o, so[1]);
    c.scale = o && typeof o.scale === 'number' ? o.scale : typeof SHIPPED[ch].scale === 'number' ? SHIPPED[ch].scale : 1; c.__who = ch; return c;
  }
  function rigRead() {
    var so = rigStored(CHAR), o = so[0], om = so[1];
    if (o && o['stat.gripZ'] === undefined && typeof o['stat.grip'] === 'number') o['stat.gripZ'] = o['stat.grip'] / 2;   // stats saved by an older build kept her grip in units/s^2 (1 Zip = 2 units)
    for (var k in RIGDEF) RIGCFG[k] = rigPick(k, CHAR, o, om);
    RIGCFG['barrier.radius'] = Math.max(0.2, RIGCFG['barrier.radius']); RIGCFG['m.drift.rate'] = Math.max(0.1, RIGCFG['m.drift.rate']);   // a Barrier with no size or a drift that never settles would break her spin and her lean
    applyStats(); if (typeof enRestyle === 'function') enRestyle(); applyCharColors();
  }
  function charTheme() { return CHAR === 'comet' ? RIGCFG['comet.cStar'] : CHAR === 'brass' ? RIGCFG['brass.cTheme'] : null; }   // a runner's own colour (Molly's is the built-in red: null)
  function applyCharColors() {                                   // playing as Comet or Brass: her Power line, charge bar and every Seg take her colour (Comet's stars', Brass's own; the Segs keep their brightness, only the hue moves)
    var com = !!charTheme(), cs = charTheme() || '#ff2a1f', c = new THREE.Color(cs), rgb = function (a) { return 'rgba(' + Math.round(c.r * 255) + ',' + Math.round(c.g * 255) + ',' + Math.round(c.b * 255) + ',' + a + ')'; };
    var sl = document.getElementById('segline'); if (sl) { sl.style.background = com ? cs : ''; sl.style.boxShadow = com ? '0 0 8px 2px ' + rgb(0.9) + ', 0 0 24px 7px ' + rgb(0.5) : ''; }
    var cf = document.getElementById('chfill'), ct = document.getElementById('chtrack'); if (cf) { cf.style.stroke = com ? cs : ''; cf.style.filter = com ? 'drop-shadow(0 0 2px ' + rgb(0.8) + ')' : ''; } if (ct) ct.style.stroke = com ? cs : '';
    var gm = document.querySelector('#segs .gem'); if (gm) { gm.style.background = com ? cs : ''; gm.style.boxShadow = com ? '0 0 6px ' + rgb(0.9) : ''; }
    var hue = function (orig) { var o = new THREE.Color(orig); if (!com) return o; var h1 = {}, h2 = {}; o.getHSL(h1); c.getHSL(h2); return o.setHSL(h2.h, h1.s, h1.l); };
    if (typeof segMesh !== 'undefined' && segMesh) { segMesh.material.color.copy(hue(0xff2a1f)); segGlow.material.color.copy(hue(0xff3a2a)); }
  }
  function applyStats() {                                        // Molly's stat card: the numbers the Rig Editor's Stats tab sets. They replace the built-in values for running, braking, jumping, turning, falling and hearts
    var C = RIGCFG;
    // any number can be typed into a stat, so the ones that would break the game (a negative jump, no grip at all, a top speed below nothing) are held to the nearest value that still works
    RUN_SPEED = Math.max(1, C['stat.top']) * TILE; ACCEL_TIME = Math.max(0.5, C['stat.accelT']); ACCEL = RUN_SPEED / ACCEL_TIME; BRAKE_MULT = Math.max(0, C['stat.brake']);
    GRAV = Math.max(1, C['stat.grav']) * TILE; GRIP = Math.max(0.5, C['stat.gripZ']) * TILE; JUMP_H = Math.max(0, C['stat.jumpH']); JUMP_V = Math.sqrt(2 * GRAV * JUMP_H); TERM_V = Math.max(1, C['stat.fall']) * TILE; SLAM_ACC = Math.max(1, C['stat.slamAcc']) * TILE; SLAM_MAX = Math.max(1, C['stat.slamMax']) * TILE; STRAFE_DIST = Math.max(0.25, C['stat.strafe']); SIDESTEP_SPEED = Math.max(0.5, C['stat.sidestep']) * TILE;   // (Grass Canyon's big curve keeps the radius it was built with, TURN_R: it is part of the level, not of her stats)
    WALL_FADE = C['stat.fadeWall'] ? 1 : 0; SLOPE_FADE = C['stat.fadeSlope'] ? 1 : 0; DRIFT_GRIP = C['stat.driftGrip'] === undefined ? 1 : Math.max(0, C['stat.driftGrip']);
    WATER_SLOW = Math.max(0, Math.min(100, C['stat.water'] || 0)) / 100;
    GRAMP = Math.max(0, C['stat.gramp'] || 0) / 100;          // Gravity Ramp (%/s)
    DRIVE_FADE = Math.max(0, Math.min(100, C['stat.driveFade'] || 0)) / 100;   // Fading Drive (% of top speed)
    OVER_DRAG = typeof C['stat.overDrag'] === 'number' && C['stat.overDrag'] >= 0 ? C['stat.overDrag'] * TILE : -1;   // Overspeed Drag (below 0: her Friction)
    BOUNCE_KEEP = Math.max(0, Math.min(100, typeof C['stat.bounceKeep'] === 'number' ? C['stat.bounceKeep'] : 50)) / 100;   // Barrier Bounce (%)
    function st(k) { var v = C[k]; return typeof v === 'number' && isFinite(v) ? v : dialDef(k); }   // a move stat, or its default
    DASH_RATE = Math.max(0, st('stat.dashRate')); DASH_MAX = Math.max(0, st('stat.dashMax'));               // Dodecadash (Zips per second held; Zips)
    RP_TIME = Math.max(0, st('stat.rpTime')); RP_SPEED = Math.max(0, st('stat.rpSpeed')) * TILE;           // Runner's Pose
    FP_MIN = Math.max(0, st('stat.fpMin')); FP_DECEL = Math.max(0.1, st('stat.fpDecel'));                   // Faceplant (Zips; Zips/s)
    HOV_SKIM = Math.max(0, st('stat.skim')); HOV_FP = Math.max(0, st('stat.hovFp'));                        // Comet: Water Skim, Hover Faceplant (Zips)
    LH_COOL = Math.max(0, st('stat.lhCool')) * 1000; LH_TRIP_DEG = Math.max(0, st('stat.lhTripDeg')); LH_TRIP_ZIPS = Math.max(0, st('stat.lhTripZips'));   // Lock Heading
    FP_FORCE = C['stat.fpForce'] ? 1 : 0; STAR_FORCE = C['stat.starForce'] ? 1 : 0;   // Faceplant Skid and Star Charge as forces (off)
    FRIC_FADE = C['stat.fadeFric'] ? 1 : 0; MIN_UP = Math.max(0, typeof C['stat.minUp'] === 'number' ? C['stat.minUp'] : 30) * TILE;   // Friction Fades on Slopes; Uphill Floor
    MAXHP = Math.max(1, Math.min(12, Math.round(C['stat.hearts']))); WALL_GRIP = Math.max(0, C['stat.wallGrip']); FRIC = Math.max(0, C['stat.fric']) * TILE;
    PLAYER_H = Math.max(1.2, C['stat.colH']) * mollyScale; PLAYER_RADIUS = Math.max(0.1, C['stat.colW'] / 2) * mollyScale; SLIDE_H = mollyScale;   // her collision box: how tall standing (a slide squeezes it to 1) and how wide, all times the model's Overall scale
    if (typeof hovOn !== 'undefined' && hovOn) {                   // Comet's Hover: its own movement stats while it is on
      RUN_SPEED = Math.max(1, C['comet.hov.top']) * TILE; ACCEL_TIME = Math.max(0.5, C['comet.hov.accelT']); ACCEL = RUN_SPEED / ACCEL_TIME; BRAKE_MULT = Math.max(0, C['comet.hov.brake']);
      GRIP = Math.max(0.5, C['comet.hov.gripZ']) * TILE; JUMP_H = Math.max(0, C['comet.hov.jumpH']); JUMP_V = Math.sqrt(2 * GRAV * JUMP_H); FRIC = Math.max(0, C['comet.hov.fric']) * TILE;
    }
    if (typeof pyrOn !== 'undefined' && pyrOn) RUN_SPEED = Math.max(1, C['brass.pyr.top']) * TILE;   // Brass's Pyrarmor: a lower top speed, the same acceleration
    if (typeof ballOn !== 'undefined' && ballOn) PLAYER_RADIUS = Math.max(0.2, C['barrier.radius']);   // Molly's Barrier: its collision width follows its Radius in the Rig Editor (comet.js setBall)
    if (typeof heartsEl !== 'undefined' && heartsEl) { if (hp > MAXHP) hp = MAXHP; drawHearts(); }
  }
  window.__statCardHTML = function (c, compact) {                // one card for the Characters page, the pause menu and the Rig Editor (inline styles, so it looks the same in all three)
    function g(k, d) { return typeof c[k] === 'number' ? c[k] : d; }
    var top = Math.max(1, g('stat.top', dialDef('stat.top'))), aT = Math.max(0.5, g('stat.accelT', dialDef('stat.accelT'))), br = Math.max(0, g('stat.brake', dialDef('stat.brake'))), jh = Math.max(0, g('stat.jumpH', dialDef('stat.jumpH'))), gz = Math.max(0.5, g('stat.gripZ', dialDef('stat.gripZ'))), gv = Math.max(1, g('stat.grav', dialDef('stat.grav'))), fl = Math.max(1, g('stat.fall', dialDef('stat.fall'))), hh = Math.max(1, Math.min(12, Math.round(g('stat.hearts', dialDef('stat.hearts')))));   // the same limits the game applies (grip and gravity are kept in Zips/s²: 1 Zip = 2 units)
    var acc = top / aT, fr = Math.max(0, g('stat.fric', dialDef('stat.fric'))), wgp = Math.max(0, g('stat.wallGrip', dialDef('stat.wallGrip'))), air = 2 * Math.sqrt(2 * gv * 2 * jh) / (gv * 2), brk = fr * br, f1 = function (v) { return isFinite(v) ? (Math.round(v * 10) / 10).toString() : '—'; };
    var scl = Math.max(0.05, Math.min(20, g('scale', 1)));       // her Overall scale: the collision box is the two stats times this
    var tiles = [['Height', f1(Math.max(1.2, g('stat.colH', dialDef('stat.colH'))) * scl), 'units'], ['Width', f1(Math.max(0.2, g('stat.colW', dialDef('stat.colW'))) * scl), 'units'], ['Hearts', String(hh), ''], ['Top speed', f1(top), 'Zips'], ['Acceleration', f1(acc), 'Zips/s²'], ['Braking', f1(brk), 'Zips/s²'], ['Jump Height', f1(jh), 'units'], ['Gravity', f1(gv), 'Zips/s²'], ['Terminal Velocity', f1(fl), 'Zips'], ['Sideways Grip', f1(gz), 'Zips/s²'], ['Wall Grip', '×' + f1(wgp), g('stat.fadeWall', dialDef('stat.fadeWall')) ? 'fades with the bank' : 'at any bank'], ['Friction', f1(fr), 'Zips/s²']];
    var h = '<div style="background:#f6ecdd;color:#3a2616;border-radius:14px;padding:12px 14px;font-family:inherit;text-align:left;box-sizing:border-box">';
    h += '<div style="display:flex;justify-content:space-between;align-items:baseline;border-bottom:3px solid #3a2616;padding-bottom:4px;margin-bottom:8px"><b style="font-size:' + (compact ? 17 : 22) + 'px;letter-spacing:.08em">' + (CHAR_NAME[c.__who] || 'Molly').toUpperCase() + '</b><span style="font-size:11px;letter-spacing:.12em;text-transform:uppercase;opacity:.7">Runner</span></div>';
    h += '<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px">';
    tiles.forEach(function (t) { h += '<div style="background:#ecdcc3;border-radius:8px;padding:5px 7px;min-width:0"><div style="font-size:9.5px;letter-spacing:.08em;text-transform:uppercase;opacity:.7">' + t[0] + '</div><div style="font:600 ' + (compact ? 15 : 19) + 'px/1.15 monospace">' + t[1] + '</div><div style="font-size:10px;opacity:.7">' + t[2] + '</div></div>'; });
    h += '</div>';
    if (!compact) {
      var rows = [['Time to Top Speed', f1(aT) + ' s over ' + f1(top * 2 * aT / 2) + ' units'], ['Top Speed to a Stop (braking)', f1(top / brk) + ' s over ' + f1(top * 2 * (top / brk) / 2) + ' units'], ['Water Slowdown', f1(Math.max(0, Math.min(100, g('stat.water', dialDef('stat.water'))))) + '% off top speed, acceleration and gravity, + that % friction, fully under; less as it gets shallower'], ['Friction', f1(fr) + ' Zips/s² · hills steeper than ' + f1(Math.asin(Math.min(1, fr / gv)) * 57.29578) + '° speed her up'], ['Turn Radius at Top Speed', f1(top * 2 * top / gz) + ' units'], ['Grip on Slopes', g('stat.fadeSlope', dialDef('stat.fadeSlope')) ? 'fades with the slope (× its cosine)' : 'the same on any slope'], ['Jump', f1(air) + ' s in the air · ' + f1(top * 2 * air) + ' units at top speed'],
        ['Drift', f1(g('m.drift.angle', 15)) + '° shift · needs ' + f1(g('m.drift.minZips', 30)) + ' Zips · ' + f1(g('m.drift.cool', 1)) + ' s cooldown'], ['Barrier', 'costs 12 Power to start · half acceleration · no strafe or drift']];
      if (c.__who === 'brass') rows.splice(rows.length - 1, 1, ['Punch (Q / E)', f1(g('brass.punch.dmg', 0.5)) + ' heart · reaches ' + f1(g('brass.punch.reach', 2) * scl) + ' units · hold to charge: +' + f1(g('brass.punch.cDmg', 0.5)) + ' heart a second, up to ' + f1(g('brass.punch.cMax', 2)) + ' s'], ['Pyrarmor (2)', f1(g('brass.pyr.cost', 6)) + ' Power, then ' + f1(g('brass.pyr.drain', 2)) + ' a second · top speed ' + f1(g('brass.pyr.top', 40)) + ' Zips · half damage, double Punch · W + Space at a wall: climb it'], ['No Strafe, Runner\'s Pose or Barrier', '']);
      if (c.__who === 'brass') rows.push(['Birthday', 'February 10 (in honor of v210, the version she joined in)']);   // Ricky, 2026-11-29
      if (c.__who === 'comet') rows.splice(rows.length - 1, 1, ['Star Throw (Q / E)', f1(g('comet.star.dmg', 0.5)) + ' heart · ' + f1(g('comet.star.range', 50)) + ' units · ' + f1(g('comet.star.cool', 2)) + ' s cooldown · costs ' + f1(g('comet.star.cost', 1)) + ' Power; hold to charge'],
        ['Hover (2)', 'costs ' + f1(g('comet.hov.cost', 6)) + ' Power to start, ' + f1(g('comet.hov.drain', 1)) + ' a second · top speed ' + f1(g('comet.hov.top', 80)) + ' Zips'], ['Fly (Space, hovering)', f1(g('comet.fly.drain', 4)) + ' more Power a second'], ['No Strafe or Barrier', '']);
      h += '<table style="width:100%;border-collapse:collapse;margin-top:8px;font-size:12px">';
      rows.forEach(function (r) { h += '<tr><td style="padding:3px 4px 3px 0;border-top:1px solid #d9c7a8;opacity:.75">' + r[0] + '</td><td style="padding:3px 0;border-top:1px solid #d9c7a8;text-align:right;font-family:monospace">' + r[1] + '</td></tr>'; });
      h += '</table>';
    }
    return h + '</div>';
  };
  function refreshStatCards() {
    var a = document.getElementById('charStats'), b = document.getElementById('pauseStats'), c = {}; for (var k in RIGCFG) c[k] = RIGCFG[k]; c.scale = mollyScale; c.__who = CHAR;
    if (b) b.innerHTML = window.__statCardHTML(c, true);
    var pk = document.getElementById('pickCards');
    var cfgOf = function (ch) { return ch === CHAR ? c : rigCfgFor(ch); }, nm = function (ch) { return CHAR_NAME[ch]; };
    if (a) a.innerHTML = CHARS.map(function (ch) { return '<div style="margin:0 0 14px">' + window.__statCardHTML(cfgOf(ch), false) + '</div>'; }).join('');   // the Characters page: both runners' full cards (who runs is picked after choosing a level)
    if (pk) {                                                   // Character Select: both runners' short cards, each with its Play button; the last pick is marked and gets the focus
      pk.innerHTML = CHARS.map(function (ch) {
        var last = ch === CHAR;
        return '<div style="margin:0 0 14px">' + window.__statCardHTML(cfgOf(ch), true) + '<button class="' + (last ? 'go' : 'go2') + ' pickChar" type="button" data-ch="' + ch + '"' + (last ? ' data-last id="pcLast"' : '') + ' style="margin-top:6px;width:100%">Play as ' + nm(ch) + (last ? ' (last time)' : '') + '</button></div>';
      }).join('');
      pk.querySelectorAll('.pickChar').forEach(function (bt) { bt.onclick = function (e) { e.stopPropagation(); window.__pickChar(bt.getAttribute('data-ch')); }; });
    }
  }  // (the cards show her collision box as it really is: times the Overall scale of the model in use)
