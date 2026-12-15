  // ---- Where she starts: the start meadow or the checkpoint ----
  var cleared = false, clearEl = document.getElementById('clear'), rpHold = 0, rpReady = false, rpFlash = 0, rpGlowNow = 0, rpBlend = 0, mudWas = false;
  var hintEl = document.getElementById('hint'), hintUntil = 0;
  function newRun() { if (level !== 3) TIME_LIMIT = 300; toxUntil = 0; cpTime = []; cpBest = 0; hintEl.hidden = true; }
  var hintFull = '', hintTyped = 0, HINT_CPS = 50;
  function showHint(txt, ms, now, force) {               // the levels have no built-in tips now (only tips placed in the Path Editor show: force); a tip types itself into the box; one that arrives while another is up types in below it, and the two durations add
    if (!force) return;
    if (!hintEl.hidden) { hintFull += '\n' + txt; hintUntil += ms; }
    else { hintFull = txt; hintTyped = 0; hintEl.textContent = ''; hintEl.hidden = false; hintUntil = now + ms; }
  }
  var RP_FLASH_T = 0.9, glowMats = null;
  function setGlow(v) {                                  // a soft red wash over all of Molly's materials
    if (!glowMats) { glowMats = []; body.traverse(function (o) { if (o.isMesh && o.material && o.material.emissive && glowMats.indexOf(o.material) < 0) glowMats.push(o.material); }); }
    for (var gi = 0; gi < glowMats.length; gi++) glowMats[gi].emissive.setRGB(v, v * 0.12, v * 0.1);
  }
  var spawn = { x: 0, z: 0, cp: 0, yaw: 0 }, started = false;   // cp: 0 the start, 1 or 2 a checkpoint
  // Spawn effect: about a second. Her silhouette glows up as light (red for Molly, blue for Comet), then fades as she materialises.
  var SPAWN_FX = 1.0, spawnT = -1, spawnMats = [], spawnOver = [], spawnRed = new THREE.MeshBasicMaterial({ color: 0xff2a22, transparent: true, opacity: 0, depthWrite: false, skinning: true });
  function endSpawnFx() {
    for (var i = 0; i < spawnMats.length; i++) { spawnMats[i].m.transparent = spawnMats[i].t; spawnMats[i].m.opacity = spawnMats[i].o; }
    for (var j = 0; j < spawnOver.length; j++) if (spawnOver[j].parent) spawnOver[j].parent.remove(spawnOver[j]);
    spawnMats = []; spawnOver = []; spawnT = -1; spawnRed.opacity = 0;
  }
  function startSpawnFx() {
    endSpawnFx();
    spawnRed.color.setHex(isComet() ? 0x2a7dff : 0xff2a22);          // Comet's glow is blue
    if (isBrass()) spawnRed.color.set(RIGCFG['brass.cTheme']);         // Brass's is her own colour (yellow)
    var seen = [];
    player.traverse(function (o) {
      if (!o.isMesh || o.userData.spawnOverlay) return;
      for (var p = o; p; p = p.parent) if (!p.visible) return;           // only what is on show (not the hidden ball)
      var ms = Array.isArray(o.material) ? o.material : [o.material];
      ms.forEach(function (m) { if (seen.indexOf(m) < 0) { seen.push(m); spawnMats.push({ m: m, t: m.transparent, o: m.opacity }); } });
      var ov = o.isSkinnedMesh ? new THREE.SkinnedMesh(o.geometry, spawnRed) : new THREE.Mesh(o.geometry, spawnRed); if (o.isSkinnedMesh) { ov.frustumCulled = false; } ov.userData.spawnOverlay = true; ov.castShadow = false; ov.receiveShadow = false; ov.renderOrder = 2; spawnOver.push(ov);
    });
    spawnOver.forEach(function (ov) { ov.userData.host = null; });
    // attach each overlay to the mesh it copies (same order as the traversal above)
    var k = 0;
    player.traverse(function (o) {
      if (!o.isMesh || o.userData.spawnOverlay) return;
      for (var p = o; p; p = p.parent) if (!p.visible) return;
      if (k < spawnOver.length && o.geometry === spawnOver[k].geometry) { o.add(spawnOver[k]); if (o.isSkinnedMesh) spawnOver[k].bind(o.skeleton, o.bindMatrix); k++; }
    });
    for (var i = 0; i < spawnMats.length; i++) { spawnMats[i].m.transparent = true; spawnMats[i].m.opacity = 0; }
    spawnT = 0;
  }
  function updateSpawnFx(dt) {
    if (spawnT < 0) return;
    spawnT += dt;
    if (spawnT >= SPAWN_FX) { endSpawnFx(); return; }
    var f = spawnT / SPAWN_FX, a, r;
    if (f < 0.4) { a = 0; r = 0.95 * smooth01(f / 0.4); }                          // the red silhouette glows up
    else { var u = smooth01((f - 0.4) / 0.6); a = u; r = 0.95 * (1 - u); }         // then she fades in as the red fades out
    for (var i = 0; i < spawnMats.length; i++) spawnMats[i].m.opacity = spawnMats[i].o * a;
    spawnRed.opacity = r;
  }
  // ---- Level Intro: at an official level's start (and Restart) the camera sweeps from low in front of her round to its place while "3, 2, 1, Go!" counts down; she and the clock wait for Go! ----
  var INTRO_SECS; if (INTRO_SECS === undefined) INTRO_SECS = 3;   // (the test copy sets 0: no intro)
  var introT = 0, introGoT = 0, introEl = document.getElementById('intro');
  var introRun = false;   // a Runner's Pose start (the layout's Start Animation; Molly only, as the pose is hers): she waits in the pose and leaves it at Runner's Pose speed on Go!
  function introStart() {
    introT = INTRO_SECS; introGoT = 0; introRun = introT > 0 && isMolly() && SB.startAnim === 'runner';
    if (introRun) rpBlend = 1;                                   // in the pose from the first frame
    introTick(0);
  }
  function introStop() { introT = 0; introGoT = 0; introRun = false; introEl.hidden = true; }
  function introEase() { var k = introT > 0 ? introT / INTRO_SECS : 0; return k * k * (3 - 2 * k); }   // 1 at the start of the sweep, 0 once the camera is in its place
  function introTick(dt) {                                       // dt: 0 while the game is paused
    if (introT > 0) { jumpBuf = 0; introT -= dt; if (introT <= 0) { introT = 0; introGoT = 0.8; if (introRun) { introRun = false; physSpeedTo(RP_SPEED); } } } else if (introGoT > 0) introGoT -= dt;
    var txt = introT > 0 ? String(Math.ceil(introT * 3 / INTRO_SECS)) : introGoT > 0 ? 'Go!' : '';
    introEl.hidden = !txt || !playing;
    if (txt && introEl.textContent !== txt) { introEl.textContent = txt; introEl.style.animation = 'none'; void introEl.offsetWidth; introEl.style.animation = ''; }   // each one slashes in afresh
  }
  function spawnAt(sx, sz, cpNo, face) {
    face = face || 0; introStop();
    spawn.x = sx; spawn.z = sz; spawn.cp = cpNo; spawn.yaw = face;
    timeLeft = (cpNo > 0 && cpTime[cpNo] !== undefined) ? cpTime[cpNo] : TIME_LIMIT; shownSec = -1; showTime();   // from a checkpoint the clock goes back to what it read when she reached it
    setBall(false, true); setPyr(false, true); clmLetGo(); fpOn = false; freeLook = false; lookBack = false;   // every spawn and reset ends Free Look: the camera starts behind her
    wallOn = false; srW = null; physSpeedTo(0); physHeadingTo(face); yaw = face; pitch = 0.35; physVyTo(0); sgx = 0; sgz = 0; grounded = true; turnRate = 0; leanZ = 0; jumpBuf = 0;
    player.position.set(sx, sbFoot(sx, sz), sz);                 // the ground there whatever her old height (her feet would hide a deck above them)
    player.rotation.y = face;
    updateChunks(sx, sz, 99);
    builtAtZ = 1e9; builtAtX = 1e9; updateTrees(sx, sz);
    segCount = 0; segTotal = 0; segGot = {}; segValEl.textContent = '0'; setSegLine(0); segBuiltX = 1e9; updateSegs(sx, sz);
    if (level === 3) sbLight(cpNo);
    hp = MAXHP; drawHearts(); breathReset(); fallTop = player.position.y; drownT = 0; styleStacks = 0; styleUntil = 0; confLife = 0; confetti.visible = false;
    cleared = false; clearEl.hidden = true; clearEl.classList.remove('scoring'); clearInterval(scoreTimer); clearTimeout(clearTimer); rpHold = 0; rpReady = false; rpFlash = 0;
    if (typeof mobsReady !== 'undefined' && mobsReady) resetMobs();
    startSpawnFx();
    
  }

  // Dying sends her back to the last checkpoint she reached (or the chosen start if she has reached none).
  function outOfHearts() {
    spawnAt(spawn.x, spawn.z, spawn.cp, spawn.yaw);
  }

