  // ---- The Path Editor, inside the game the same way: a full-screen panel in its own shadow tree. Play in Sandbox builds the layout it holds. ----
  var peHost = null, v3On = false;
  // ---- 3D View: the game paused beside the editor, Molly hidden, a free camera that the world is built round ----
  var V3 = { x: 0, y: 0, z: 0, yaw: 0, pitch: -0.35, sp: 40, keys: {}, ids: [], idKey: '', marks: [], selT: 0, hair: null, carry: null };
  function v3Split() { var c = {}; try { c = JSON.parse(localStorage.getItem('polyrunner-pe-cols') || '{}') || {}; } catch (e) {} return c.split >= 20 && c.split <= 80 ? c.split : 45; }
  function v3Layout(on) {                                         // the 3D View on the left, the editor on the right; the bar between them drags
    var sp = V3.split = v3Split();
    peHost.style.left = on ? sp + '%' : '0'; stage.style.width = on ? sp + '%' : '100%';
    resize(); if (peHost.__pe) peHost.__pe.size(); v3Hair(on); v3Grip(on);
  }
  function v3Hair(on) {                                           // the crosshair: the middle of the 3D View, what the camera points at
    if (!V3.hair) { V3.hair = document.createElement('div'); V3.hair.id = 'v3Hair'; V3.hair.style.cssText = 'position:fixed;top:50%;width:14px;height:14px;margin:-7px 0 0 -7px;pointer-events:none;z-index:9998;background:linear-gradient(#fff,#fff) center/2px 100% no-repeat,linear-gradient(#fff,#fff) center/100% 2px no-repeat;filter:drop-shadow(0 0 1px #000) drop-shadow(0 0 1px #000)'; document.body.appendChild(V3.hair); }
    V3.hair.style.left = (V3.split / 2) + '%'; V3.hair.hidden = !on;
  }
  function v3Where(on) {                                          // the camera readout, top left of the 3D View: where it is (map X, Z; Y as the editor measures it) and which way it faces
    if (!V3.where) { V3.where = document.createElement('div'); V3.where.id = 'v3Where'; V3.where.style.cssText = 'position:fixed;top:8px;left:8px;padding:3px 8px;border-radius:4px;background:rgba(0,0,0,.55);color:#fff;font:12px/1.4 ui-monospace,Menlo,Consolas,monospace;pointer-events:none;z-index:9998;white-space:pre'; document.body.appendChild(V3.where); }
    V3.where.hidden = !on; if (!on) return;
    var d = v3Dir(), face = Math.abs(d[0]) > Math.abs(d[2]) ? (d[0] > 0 ? 'X' : '-X') : (d[2] > 0 ? 'Z' : '-Z'), y0 = SB && isFinite(SB.y0) ? SB.y0 : 0;
    var t = 'X ' + Math.round(V3.x - L3_X) + '   Y ' + Math.round(V3.y - y0) + '   Z ' + Math.round(V3.z) + '   facing ' + face;
    if (t !== V3.whereT) { V3.whereT = t; V3.where.textContent = t; }
  }
  function v3Grip(on) {                                           // the bar between the 3D View and the editor: drag it to share the width
    if (!V3.grip) {
      var g = V3.grip = document.createElement('div'); g.id = 'v3Grip'; g.title = 'Drag to share the width between the 3D View and the editor';
      g.style.cssText = 'position:fixed;top:0;bottom:0;width:10px;margin-left:-5px;cursor:col-resize;z-index:10000;background:linear-gradient(#3a3226,#3a3226) center/2px 100% no-repeat';
      g.onmouseenter = function () { g.style.backgroundSize = '4px 100%'; g.style.backgroundImage = 'linear-gradient(#e0703f,#e0703f)'; };
      g.onmouseleave = function () { if (!g.drag) { g.style.backgroundSize = '2px 100%'; g.style.backgroundImage = 'linear-gradient(#3a3226,#3a3226)'; } };
      g.addEventListener('pointerdown', function (e) {
        e.preventDefault(); g.setPointerCapture(e.pointerId); g.drag = true; var raf = 0;
        function mv(ev) {
          V3.split = Math.max(20, Math.min(80, ev.clientX / window.innerWidth * 100));
          g.style.left = V3.split + '%'; V3.hair.style.left = (V3.split / 2) + '%';
          if (!raf) raf = requestAnimationFrame(function () { raf = 0; peHost.style.left = V3.split + '%'; stage.style.width = V3.split + '%'; resize(); if (peHost.__pe) peHost.__pe.size(); });
        }
        function up() {
          g.drag = false; g.onmouseleave(); g.removeEventListener('pointermove', mv); g.removeEventListener('pointerup', up); g.removeEventListener('pointercancel', up);
          var c = {}; try { c = JSON.parse(localStorage.getItem('polyrunner-pe-cols') || '{}') || {}; } catch (er) {}
          c.split = Math.round(V3.split * 10) / 10; try { localStorage.setItem('polyrunner-pe-cols', JSON.stringify(c)); } catch (er) {}
          v3Layout(true);
        }
        g.addEventListener('pointermove', mv); g.addEventListener('pointerup', up); g.addEventListener('pointercancel', up);
      });
      document.body.appendChild(g);
    }
    V3.grip.style.left = V3.split + '%'; V3.grip.hidden = !on;
  }
  function v3Msg() { if (peHost.__v3Msg) peHost.__v3Msg((document.pointerLockElement === canvas ? 'Flying: WASD, Q up, E down, wheel speed (' + Math.round(V3.sp / TILE) + ' Zips) · Space frees the mouse' : 'Space: fly (locks the mouse)') + ' · Click: select · F: fly to the selection · G: carry it'); }
  function v3Start(j) {
    v3On = true; if (document.pointerLockElement) document.exitPointerLock();
    playing = false; keys.w = false; keys.s = false; startEl.hidden = true; speedo.hidden = true; segsEl.hidden = true; seglineEl.hidden = true; hpEl.hidden = true;
    if (uwOn) { uwOn = false; uwEl.classList.remove('on'); }
    player.visible = false; V3.keys = {};
    VIEW_AHEAD = V3_VIEW; camera.up.set(0, 1, 0); camera.far = V3_FOG + 50; camera.updateProjectionMatrix();
    if (j) v3Build(j);
    var sp0 = SB && SB.startPt, sx = L3_X + (sp0 ? sp0.x : 0), sz = sp0 ? sp0.z : 0, th = sp0 ? -sp0.th : 0;   // start just behind the Player start (or the path's start), looking the way she would run
    V3.yaw = th; V3.pitch = -0.35; V3.x = sx + Math.sin(th) * 30; V3.z = sz + Math.cos(th) * 30; V3.y = (SB ? sbFoot(sx, sz) : 0) + 18;
    v3Layout(true); v3Msg(); v3Where(true);
  }
  function v3Stop() {
    if (!v3On) return; v3On = false; if (peHost.__v3Reset) peHost.__v3Reset();
    if (document.pointerLockElement) document.exitPointerLock();
    v3CarryEnd(); V3.keys = {}; V3.marks.forEach(function (m) { m.visible = false; });
    player.visible = true; VIEW_AHEAD = 680 * GFX.fog; camera.far = 700 * GFX.fog; camera.updateProjectionMatrix();
    v3Layout(false); v3Where(false); if (SB && level === 3) { spawnStart(''); pause(); }   // she comes back at the start, paused
  }
  function v3Build(j) {                                           // build the layout without spawning her or starting play
    sbDispose(); SB = sbBuild(j); sbCaveInit(); sbMoverInit(); gcI = 1e9; gcJ = 1e9;
    for (var key in chunks) { scene.remove(chunks[key]); chunks[key].geometry.dispose(); delete chunks[key]; }
    level = 3; TIME_LIMIT = SB.timeLimit > 0 ? SB.timeLimit : 300; sbMakeMeshes(); sbRampInit(); sbBoostZones();
    builtAtZ = 1e9; builtAtX = 1e9; segBuiltX = 1e9; segGot = {}; V3.idKey = '';
    if (mobsReady) resetMobs();                                   // this layout's mobs on their stamps (none left over from the last Sandbox run)
    updateChunks(V3.x, V3.z, 12); updateTrees(V3.x, V3.z); updateSegs(V3.x, V3.z);   // what's near the camera is there at once, so a click straight after an edit finds it
  }
  function v3Rebuild(j) {                                         // an edit: rebuild the layout round the camera, which stays where it is
    if (!v3On) return; var t0 = performance.now(), keepSB = SB, nb;
    try { SB = null; nb = sbBuild(j); SB = keepSB; } catch (er) { SB = keepSB; peHost.__v3Msg('Not rebuilt: the layout is mid-edit (' + (er && er.message || er) + ')'); return; }   // half-finished edits leave the 3D View as it was
    v3Build(j); peHost.__v3Msg('Rebuilt in ' + Math.round(performance.now() - t0) + ' ms');
    clearTimeout(V3.msgT); V3.msgT = setTimeout(v3Msg, 2500);
  }
  function v3Dir() { var cp = Math.cos(V3.pitch); return [-Math.sin(V3.yaw) * cp, Math.sin(V3.pitch), -Math.cos(V3.yaw) * cp]; }
  function v3Marks() {                                            // the selected stamps: a ring at each one's spot and height, with a beam up from it, seen through the ground
    var ids = peHost.__pe && peHost.__pe.selIds ? peHost.__pe.selIds() : [], key = ids.join(',') + '|' + (SB ? SB.objs.length : 0);
    if (key === V3.idKey) return; V3.idKey = key; V3.ids = ids;
    var objs = SB ? SB.objs.filter(function (o) { return ids.indexOf(o.id) >= 0; }).slice(0, 60) : [];
    while (V3.marks.length < objs.length) {
      var g = new THREE.Group(), mat = new THREE.MeshBasicMaterial({ color: 0xffd23a, transparent: true, opacity: 0.9, depthTest: false, depthWrite: false });
      var ring = new THREE.Mesh(new THREE.TorusGeometry(3, 0.25, 6, 32), mat); ring.rotation.x = Math.PI / 2; g.add(ring);
      var beam = new THREE.Mesh(new THREE.CylinderGeometry(0.15, 0.15, 40, 6), new THREE.MeshBasicMaterial({ color: 0xffd23a, transparent: true, opacity: 0.35, depthWrite: false })); beam.position.y = 20; g.add(beam);
      g.renderOrder = 999; ring.renderOrder = 999; g.visible = false; scene.add(g); V3.marks.push(g);
    }
    V3.marks.forEach(function (m, i) {
      var o = objs[i]; m.visible = !!o; if (!o) return;
      var x = L3_X + (o.ax || 0), z = o.az || 0, y = 0; try { y = sbShowY(SB, o); } catch (e) {} if (!isFinite(y)) y = sbFoot(x, z);
      m.position.set(x, y + 0.2, z);
    });
  }
  function v3Focus() {                                            // F: fly to the selection (its middle), stopping back from it and looking down at it
    v3Marks(); var ms = V3.marks.filter(function (m) { return m.visible; }); if (!ms.length) { if (peHost.__v3Msg) peHost.__v3Msg('F: select a stamp first'); return; }
    var cx = 0, cy = 0, cz = 0, r = 0; ms.forEach(function (m) { cx += m.position.x; cy += m.position.y; cz += m.position.z; }); cx /= ms.length; cy /= ms.length; cz /= ms.length;
    ms.forEach(function (m) { r = Math.max(r, Math.hypot(m.position.x - cx, m.position.z - cz)); });
    var d = Math.max(25, r * 1.6), d0 = v3Dir(), hl = Math.hypot(d0[0], d0[2]) || 1;
    V3.pitch = -0.5; var cp = Math.cos(V3.pitch);
    V3.x = cx + d0[0] / hl * -d * cp; V3.z = cz + d0[2] / hl * -d * cp; V3.y = cy + d * Math.sin(-V3.pitch);
  }
  // ---- carrying (G): the selection rides the crosshair line, a see-through copy only, until it is dropped (one edit, one rebuild) ----
  function v3GroundY(o, x, z) {                                   // where stamp o would sit if it stood on the ground at map spot x, z (world height)
    var c = {}, k; for (k in o) c[k] = o[k]; c.ax = x; c.az = z; c.T = undefined;
    var y; try { y = sbShowY(SB, c); } catch (e) { y = NaN; } return isFinite(y) ? y : sbFoot(L3_X + x, z);
  }
  function v3CarryStart() {
    var pe = peHost.__pe; if (!pe || !pe.carryShot || !SB) return;
    var shot = pe.carryShot(); if (!shot) { peHost.__v3Msg('G: select a stamp first'); return; }
    V3.idKey = ''; v3Marks(); var items = [], cx = 0, cy = 0, cz = 0;
    shot.items.forEach(function (it) {
      var o = SB.objs.filter(function (q) { return q.id === it.id; })[0], y = NaN; if (o) try { y = sbShowY(SB, o); } catch (e) {}
      if (!isFinite(y)) y = sbFoot(L3_X + it.x, it.z);
      items.push({ id: it.id, o: o || { t: '' }, x: it.x, z: it.z, y: y, ground: it.ya === undefined, gap: it.gap }); cx += it.x; cy += y; cz += it.z;
    });
    cx /= items.length; cy /= items.length; cz /= items.length;
    items.forEach(function (it) { it.dx = it.x - cx; it.dy = it.y - cy; it.dz = it.z - cz; });   // a group keeps its spacing
    var tex = new THREE.CanvasTexture(shot.canvas), mat = new THREE.MeshBasicMaterial({ map: tex, transparent: true, opacity: 0.6, depthTest: false, depthWrite: false, side: THREE.DoubleSide });
    var ghost = new THREE.Mesh(new THREE.PlaneGeometry(shot.w, shot.h), mat); ghost.rotation.x = -Math.PI / 2; ghost.renderOrder = 998; scene.add(ghost);
    var dist = Math.max(4, Math.min(600, Math.hypot(L3_X + cx - V3.x, cy - V3.y, cz - V3.z)));
    V3.carry = { items: items, ghost: ghost, gx: shot.cx - cx, gz: shot.cz - cz, dist: dist, ax: cx, ay: cy, az: cz, noteT: 0 };
    v3CarryPlace(); v3CarryNote();
  }
  function v3CarryPlace() {                                       // every frame: the group's middle on the crosshair line at the carry distance; turning the camera doesn't turn it
    var C = V3.carry, d = v3Dir();
    C.ax = V3.x + d[0] * C.dist - L3_X; C.ay = V3.y + d[1] * C.dist; C.az = V3.z + d[2] * C.dist;
    C.ghost.position.set(L3_X + C.ax + C.gx, C.ay, C.az + C.gz);
    C.items.forEach(function (it, i) { var m = V3.marks[i]; if (m) { m.visible = true; m.position.set(L3_X + C.ax + it.dx, C.ay + it.dy + 0.2, C.az + it.dz); } });
    for (var i = C.items.length; i < V3.marks.length; i++) V3.marks[i].visible = false;
  }
  function v3CarryFixed() {                                       // the ground-sitting stamps that would be saved at a fixed height if dropped here
    var C = V3.carry, n = 0;
    C.items.forEach(function (it) { if (it.ground && !it.gap && Math.abs(C.ay + it.dy - v3GroundY(it.o, C.ax + it.dx, C.az + it.dz)) > 0.75) n++; });
    return n;
  }
  function v3CarryNote() {
    var C = V3.carry, n = v3CarryFixed(); C.fixed = n;
    peHost.__v3Msg('Carrying ' + C.items.length + ' stamp' + (C.items.length > 1 ? 's' : '') + ' (' + Math.round(C.dist) + ' away): G drops · right-click: onto the ground · Shift+wheel: nearer / farther · Esc: cancel'
      + (n ? ' · ⚠ dropped here, ' + n + ' ground-sitting stamp' + (n > 1 ? 's' : '') + ' would be saved at a fixed height' : ''));
  }
  function v3CarryEnd() {
    var C = V3.carry; if (!C) return; V3.carry = null;
    scene.remove(C.ghost); C.ghost.geometry.dispose(); if (C.ghost.material.map) C.ghost.material.map.dispose(); C.ghost.material.dispose();
    V3.idKey = ''; V3.selT = 0; v3Msg();
  }
  function v3CarryDrop(toGround) {                                // G: drop it where it is; right-click: straight down onto the ground (the camera follows, so it stays in the crosshair)
    var C = V3.carry; if (!C) return; v3CarryPlace();
    var moves = [], gy = 0;
    C.items.forEach(function (it) {
      var x = C.ax + it.dx, z = C.az + it.dz, y = C.ay + it.dy, g = v3GroundY(it.o, x, z), ya;
      if (it.gap) ya = undefined;
      else if (toGround) ya = null;                               // on the ground: no true Y
      else if (it.ground && Math.abs(y - g) <= 0.75) ya = null;   // close enough to the ground: still sits on it
      else ya = y - SB.y0;
      gy += toGround ? g : y; moves.push({ id: it.id, x: x, z: z, ya: ya });
    });
    if (toGround) V3.y += gy / C.items.length - C.ay;
    var ok = peHost.__pe.carryDrop(moves); v3CarryEnd(); peHost.__pe.focus();
    if (ok) peHost.__v3Msg('Dropped ' + moves.length + ' stamp' + (moves.length > 1 ? 's' : '') + (toGround ? ' onto the ground' : '') + ' (Ctrl+Z undoes)');
  }
  function v3CarryCancel() { if (!V3.carry) return; v3CarryEnd(); peHost.__v3Msg('Carry cancelled: back where it was'); }
  function v3Frame(dt, now) {                                     // the game loop calls this instead of a game frame while the 3D View is on
    var locked = document.pointerLockElement === canvas, k = locked ? V3.keys : {}, d = v3Dir(), sp = V3.sp * dt;
    var fw = (k.w ? 1 : 0) - (k.s ? 1 : 0), st = (k.d ? 1 : 0) - (k.a ? 1 : 0), up = (k.q ? 1 : 0) - (k.e ? 1 : 0);
    V3.x += (d[0] * fw + Math.cos(V3.yaw) * st) * sp; V3.y += (d[1] * fw + up) * sp; V3.z += (d[2] * fw - Math.sin(V3.yaw) * st) * sp;
    camera.position.set(V3.x, V3.y, V3.z); camera.lookAt(V3.x + d[0], V3.y + d[1], V3.z + d[2]);
    var hl = Math.hypot(d[0], d[2]) || 1, fx = V3.x + d[0] / hl * 30, fz = V3.z + d[2] / hl * 30, fy = SB ? sbFoot(fx, fz) : 0;   // shadows fall round the ground just ahead of the camera
    if (!isFinite(fy)) fy = 0;
    sun.position.set(fx + 24, fy + 48, fz + 16); sun.target.position.set(fx, fy, fz);
    updateChunks(V3.x, V3.z, 3); updateTrees(V3.x, V3.z); updateSegs(V3.x, V3.z); tickSegs(now, 1e7, 1e7, 1e7, 1e7, -1e7);
    if (SB && SB.sea4) SB.sea4.position.x = Math.round(V3.x / 500) * 500;
    v3Where(true);
    if (V3.carry) { v3CarryPlace(); if ((V3.carry.noteT -= dt) <= 0) { V3.carry.noteT = 0.2; v3CarryNote(); } }
    else if ((V3.selT -= dt) <= 0) { V3.selT = 0.15; v3Marks(); }
    SEE.on.value = 0;
    var skyC = SB && SB.terrain === 'sunset' ? SUNSET_HZ : SKY; skyDome.visible = skyC !== SKY; if (skyDome.visible) skyDome.position.copy(camera.position);
    scene.fog.color.setHex(skyC); scene.background.setHex(skyC); scene.fog.near = V3_FOG * 0.4; scene.fog.far = V3_FOG; renderer.render(scene, camera);
  }
  var v3Ray = new THREE.Raycaster();
  function v3Shown(o) { for (; o; o = o.parent) if (!o.visible) return false; return true; }
  function v3Pick(nx, ny, add) {                                  // a click in the 3D View (nx, ny: -1..1 across it): select the stamp at the spot it hits
    if (!peHost.__pe || !peHost.__pe.pickAt) return;
    v3Ray.setFromCamera({ x: nx, y: ny }, camera); v3Ray.far = V3_FOG;
    var skip = [skyDome, player].concat(V3.marks), hits = v3Ray.intersectObjects(scene.children, true), p = null;
    for (var i = 0; i < hits.length; i++) {
      var o = hits[i].object, mine = false; for (var q = o; q; q = q.parent) if (skip.indexOf(q) >= 0) { mine = true; break; }
      if (!mine && v3Shown(o)) { p = hits[i].point; break; }
    }
    var ok = false; V3.hit = null;
    if (p) {
      var x = p.x - L3_X, z = p.z; ok = peHost.__pe.pickAt(x, z, add); V3.hit = [x, p.y, z];
      if (!ok && SB) {                                            // the hit was beside a stamp's footprint (a tree's crown, say): take the nearest stamp within 6
        var best = null, bd = 6; SB.objs.forEach(function (o) { var d = Math.hypot((o.ax || 0) - x, (o.az || 0) - z); if (d < bd && o.id !== undefined) { bd = d; best = o; } });
        if (best) ok = peHost.__pe.pickId(best.id, add);
      }
    }
    if (!ok && SB) {                                              // still nothing (inside rock, say): the stamp whose spot is nearest the line of sight
      var ro = v3Ray.ray.origin, rd = v3Ray.ray.direction, bb = null, bs = 1e9, tMax = p ? p.distanceTo(ro) + 25 : V3_FOG;   // not far behind what the click hit
      SB.objs.forEach(function (o) {
        if (o.id === undefined) return; var wx = L3_X + (o.ax || 0), wz = o.az || 0, wy; try { wy = sbShowY(SB, o); } catch (e) { return; } if (!isFinite(wy)) return;
        var vx = wx - ro.x, vy = wy - ro.y, vz = wz - ro.z, t = vx * rd.x + vy * rd.y + vz * rd.z; if (t <= 0 || t > tMax) return;
        var perp = Math.hypot(vx - rd.x * t, vy - rd.y * t, vz - rd.z * t); if (perp < Math.max(3, t * 0.04) && perp / t < bs) { bs = perp / t; bb = o; }
      });
      if (bb) ok = peHost.__pe.pickId(bb.id, add);
    }
    if (!ok && !add) peHost.__pe.clearSel();                      // clicking empty ground clears the selection, as on the map
    V3.selT = 0; peHost.__pe.focus();
  }
  canvas.addEventListener('mousedown', function (e) {
    if (!v3On) return;
    if (V3.carry) { if (e.button === 2) { e.preventDefault(); v3CarryDrop(true); } return; }   // while carrying, clicks don't pick: G drops, right-click drops onto the ground
    if (e.button !== 0) return;
    var locked = document.pointerLockElement === canvas, r = canvas.getBoundingClientRect();
    if (locked) v3Pick(0, 0, e.shiftKey);
    else v3Pick((e.clientX - r.left) / r.width * 2 - 1, -((e.clientY - r.top) / r.height * 2 - 1), e.shiftKey);
  });
  var V3_FOG = 800, V3_VIEW = 820;
  window.__v3dbg = function (set) {                               // test hook: the 3D View's state (set: values to put into it first)
    if (set) for (var sk in set) V3[sk] = set[sk];
    var nc = 0; for (var ck in chunks) nc++;
    return { on: v3On, x: V3.x, y: V3.y, z: V3.z, yaw: V3.yaw, pitch: V3.pitch, sp: V3.sp, playing: playing, molly: player.visible, chunks: nc, far: camera.far, view: VIEW_AHEAD, locked: document.pointerLockElement === canvas, cam: [camera.position.x, camera.position.y, camera.position.z], sun: [sun.target.position.x, sun.target.position.z], hair: !!(V3.hair && !V3.hair.hidden), stageW: stage.getBoundingClientRect().width, marks: V3.marks.filter(function (m) { return m.visible; }).map(function (m) { return [m.position.x, m.position.y, m.position.z]; }), ids: V3.ids.slice(), hit: V3.hit || null, where: V3.where && !V3.where.hidden ? V3.where.textContent : null, carry: V3.carry ? { n: V3.carry.items.length, dist: V3.carry.dist, at: [V3.carry.ax, V3.carry.ay, V3.carry.az], fixed: v3CarryFixed() } : null };
  };                                // the 3D View sees farther than play does
  document.addEventListener('mousemove', function (e) {
    if (!v3On || document.pointerLockElement !== canvas) return;
    V3.yaw -= (e.movementX || 0) * 0.0025; V3.pitch = Math.max(-1.5, Math.min(1.5, V3.pitch - (e.movementY || 0) * 0.0025));
  });
  canvas.addEventListener('wheel', function (e) {
    if (!v3On) return; e.preventDefault();
    if (V3.carry && e.shiftKey) { var dw = e.deltaY || e.deltaX; if (dw) { V3.carry.dist = Math.max(4, Math.min(600, V3.carry.dist * (dw < 0 ? 0.87 : 1.15))); V3.carry.noteT = 0; } return; }   // Shift+wheel: nearer / farther (Shift turns the wheel sideways in some browsers)
    V3.sp = Math.max(4, Math.min(400, V3.sp * (e.deltaY < 0 ? 1.25 : 0.8))); v3Msg();
  }, { passive: false });
  canvas.addEventListener('contextmenu', function (e) { if (v3On) e.preventDefault(); });
  document.addEventListener('pointerlockchange', function () { if (v3On) { if (document.pointerLockElement !== canvas) V3.keys = {}; v3Msg(); } });
  ['keydown', 'keyup'].forEach(function (t) {
    window.addEventListener(t, function (e) {                      // while the 3D View is on, its keys come first; the game never sees a key
      if (!v3On) return;
      var tg = e.composedPath()[0], tn = tg && tg.tagName, typing = tn === 'INPUT' || tn === 'TEXTAREA' || tn === 'SELECT' || (tg && tg.isContentEditable);
      var locked = document.pointerLockElement === canvas, k = (e.key || '').toLowerCase(), mods = e.ctrlKey || e.metaKey || e.altKey, inEd = e.composedPath().indexOf(peHost) >= 0;
      if (V3.carry && !typing && !mods && (k === 'g' || k === 'escape')) {   // carrying: G drops, Esc cancels (locked, the browser frees the mouse too)
        if (k !== 'escape') e.preventDefault(); e.stopPropagation(); if (t === 'keydown' && !e.repeat) { if (k === 'g') v3CarryDrop(false); else v3CarryCancel(); } return;   // a held G's repeats neither drop nor pick it up again
      }
      if (!V3.carry && !typing && !mods && k === 'g') { e.preventDefault(); e.stopPropagation(); if (t === 'keydown' && !e.repeat) v3CarryStart(); return; }
      if (locked) {
        if (k === 'escape') { e.stopPropagation(); return; }       // the browser frees the mouse itself; the editor and the game never see this Esc
        if (t === 'keydown' && k === ' ') document.exitPointerLock();
        else if (t === 'keydown' && k === 'f') v3Focus();
        else if ('wasdqe'.indexOf(k) >= 0 && k.length === 1) V3.keys[k] = t === 'keydown';
        else if (inEd) return;                                     // other keys (Delete, Ctrl+Z...) reach the editor, which has focus after a 3D pick
        e.preventDefault(); e.stopPropagation(); return;
      }
      if (!typing && !mods && t === 'keydown' && k === ' ') { e.preventDefault(); e.stopPropagation(); canvas.requestPointerLock(); return; }
      if (!typing && !mods && t === 'keydown' && k === 'f') { e.preventDefault(); e.stopPropagation(); v3Focus(); return; }
      if (!inEd) e.stopPropagation();                              // keys pressed over the 3D View stay out of the paused game
    }, true);
  });
  var yInfoKey = '', yInfoB = null;
  function sbShowY(B, o) {                                       // a stamp's Y as the game will place it, in world height (true Y if it has one; otherwise from the ground it sits on)
    if (o.T !== undefined) return o.T;
    var x = L3_X + (o.ax || 0), z = o.az || 0, f = function () { return sbFoot(x, z); };
    switch (o.t) {
      case 'tree': case 'sign': case 'goal': case 'checkpoint': case 'toxic': case 'tip': case 'ramp': return f() + (o.y || 0);
      case 'seg': return f() + (o.big ? 2.5 : 1.7) + Math.max(-1, o.h || 0);
      case 'segchain': return f() + (o.big ? 2.5 : 1.7) + Math.max(-1, o.h || 0);
      case 'cave': return level3H(x, z) + (o.y || 0);
      case 'ledge': return level3H(x, z) + (o.hgt || 0);
      case 'platform': return l3Top(x, z) + (o.hgt || 0);
      case 'door': return l3Top(x, z);
      case 'lake': var rim = [], rk; for (rk = 0; rk < 32; rk++) rim.push(groundH0(x + Math.cos(rk / 32 * 6.2832) * o.r * 1.03, z + Math.sin(rk / 32 * 6.2832) * o.r * 1.03)); rim.sort(function (u, v) { return u - v; }); return rim[16] - o.depth * 0.45 + (o.wl || 0);
      default: return f();
    }
  }
  function yInfo(j, ids) {                                       // for the Path Editor: each stamp's Y, measured from her feet at the start of the path (the layout is built aside; the level being played is not touched)
    var key = JSON.stringify(j), keepSB = SB, keepL = level, out = { y0: 0, ys: {} };
    try {
      if (key !== yInfoKey || !yInfoB) { SB = null; yInfoB = sbBuild(j); yInfoKey = key; }   // the same build serves groundY below
      SB = yInfoB; level = 3; gcI = 1e9; gcJ = 1e9; out.y0 = yInfoB.y0;
      yInfoB.objs.forEach(function (o) { if (ids && ids.indexOf(o.id) < 0) return; try { var v = sbShowY(yInfoB, o); if (isFinite(v)) out.ys[o.id] = Math.round((v - yInfoB.y0) * 100) / 100; } catch (e) {} });
    } catch (e) { out.err = String(e && e.message || e); }
    SB = keepSB; level = keepL; gcI = 1e9; gcJ = 1e9;
    return out;
  }
  function groundY(js, x, z) {                                   // for the Path Editor's cursor readout: the ground's Y at editor point x, z (what a stamp there would stand on), measured like yInfo; js is the layout's JSON text
    var keepSB = SB, keepL = level, v = null;
    try {
      if (js !== yInfoKey || !yInfoB) { SB = null; yInfoB = sbBuild(JSON.parse(js)); yInfoKey = js; }
      SB = yInfoB; level = 3; gcI = 1e9; gcJ = 1e9;
      var h = sbFoot(L3_X + x, z); if (isFinite(h)) v = Math.round((h - yInfoB.y0) * 100) / 100;
    } catch (e) { v = null; }
    SB = keepSB; level = keepL; gcI = 1e9; gcJ = 1e9;
    return v;
  }
  function openPE() {
    if (!peHost) {
      peHost = document.createElement('div'); peHost.id = 'peHost'; peHost.hidden = true;
      peHost.style.cssText = 'position:fixed;left:0;top:0;right:0;bottom:0;z-index:9999;overflow:hidden;background:#1d1812';
      document.body.appendChild(peHost);
      var sr = peHost.attachShadow({ mode: 'open' }); sr.appendChild(document.getElementById('pe-tpl').content.cloneNode(true));
      peHost.__close = function () { v3Stop(); peHost.hidden = true; };
      peHost.__play = function (j) { if (v3On) { v3On = false; if (peHost.__v3Reset) peHost.__v3Reset(); if (document.pointerLockElement) document.exitPointerLock(); v3CarryEnd(); V3.keys = {}; V3.marks.forEach(function (m) { m.visible = false; }); v3Where(false); player.visible = true; VIEW_AHEAD = 680 * GFX.fog; camera.far = 700 * GFX.fog; camera.updateProjectionMatrix(); v3Layout(false); } peHost.hidden = true; startSandbox(j); };
      peHost.__terrain = terrainProbe; peHost.__terrBase = function (kind, x, z) { return sbTerrBase(kind, x, z, true) - (deckGround(kind) ? L2_Y : 0); };
      peHost.__v3Toggle = function (on, j) { if (on) v3Start(j); else v3Stop(); };
      peHost.__v3 = function (j) { v3Rebuild(j); };
      peHost.__yInfo = function (j, ids) { return yInfo(j, ids); };
      peHost.__groundY = function (js, x, z) { return groundY(js, x, z); };
      peHost.__import = function (n) { var j = n === 1 ? JSON.parse(JSON.stringify(OFFICIAL_L1)) : n === 2 ? JSON.parse(JSON.stringify(OFFICIAL_L2)) : n === 3 ? JSON.parse(JSON.stringify(OFFICIAL_L3)) : null; if (j) peHost.__pe.load(j); };   // Grass Canyon: the official layout itself, every stamp included (not a rebuild of the old hand-made level)
      ['keydown', 'keyup', 'keypress'].forEach(function (t) {
        peHost.addEventListener(t, function (e) {
          e.stopPropagation();
        });
      });
      window.__peBoot(sr, peHost);
    }
    peHost.hidden = false; peHost.__pe.size();
  }
