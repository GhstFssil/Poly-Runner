  // ---- Dash Line: while a Dodecadash charges, a dotted line on the ground shows where she will go, 200 units straight ahead along her heading.
  // It follows the ground height (groundH), so it dips into a gap and climbs a slope the way the ground does, and each dot lies flat on the surface under it
  // (tipped to a slope or bank). On a wall (a path banked past 80 degrees) it runs along the wall's face, turning with its bends, until it leaves the wall's
  // side or end, then carries on over the ground. Look only: it never changes where she goes.
  var DASH_LINE_LEN = 200, DASH_LINE_STEP = 4, DASH_LINE_N = Math.floor(DASH_LINE_LEN / DASH_LINE_STEP);
  var dashLine = (function () {
    var geo = new THREE.CircleGeometry(0.28, 10); geo.rotateX(-Math.PI / 2);   // a flat dot lying on the ground
    var mat = new THREE.MeshBasicMaterial({ color: 0xff3a30, transparent: true, opacity: 0.85, depthWrite: false });
    var m = new THREE.InstancedMesh(geo, mat, DASH_LINE_N);
    m.frustumCulled = false; m.visible = false; m.renderOrder = 5; scene.add(m);
    return m;
  })();
  var dashLineDummy = new THREE.Object3D(), DL_UP = new THREE.Vector3(0, 1, 0), DL_N = new THREE.Vector3(), DL_E = 0.35;
  function dashLineSlope(x, z, h0, dx, dz) {                     // the ground's rise per unit one way: of the two sides, the gentler (so the edge of a gap or a step does not stand a dot on end)
    var a = (groundH(x + dx * DL_E, z + dz * DL_E) - h0) / DL_E, b = (h0 - groundH(x - dx * DL_E, z - dz * DL_E)) / DL_E;
    return Math.abs(a) < Math.abs(b) ? a : b;
  }
  function dashLineDot(i, x, y, z, nx, ny, nz) {                // one dot at (x, y, z), lying flat on a surface facing (nx, ny, nz), just off it
    DL_N.set(nx, ny, nz).normalize();
    dashLineDummy.position.set(x + DL_N.x * 0.08, y + DL_N.y * 0.08, z + DL_N.z * 0.08);
    dashLineDummy.quaternion.setFromUnitVectors(DL_UP, DL_N);
    var s = i > DASH_LINE_N - 8 ? (DASH_LINE_N - i) / 8 : 1;     // the last few dots shrink away, so the line ends softly
    dashLineDummy.scale.set(s, 1, s); dashLineDummy.updateMatrix();
    dashLine.setMatrixAt(i, dashLineDummy.matrix);
  }
  // Along a surface from the frame w (Surface Run's steps, with no pull), heading DL_H, from dot n (now: the first dot goes right at w).
  // Returns the next dot to lay; if it leaves the surface's side or end, DL_X, DL_Z and DL_H say where and which way the line carries on over the ground
  function dashLineWall(w, n, now) {
    var ps = wrapA(DL_H + w.th), cf = Math.cos(ps), cl = Math.sin(ps), a = w.a, wn = w, end = 0;
    while (n < DASH_LINE_N) {
      if (!now) { var mv = srAdvance(wn.i, wn.t, wn.L, cf * DASH_LINE_STEP); a += -cl * DASH_LINE_STEP; end = mv.end; wn = srFrame(mv.i, mv.t); }
      now = false;
      var ac = Math.max(-wn.hw, Math.min(wn.hw, a)), q = srAt(wn, ac);
      if (end || Math.abs(a) > wn.hw) { DL_X = L3_X + q[0]; DL_Z = q[2]; DL_H = wrapA(ps - wn.th); return n; }   // off its side or end: the rest goes over the ground from here
      dashLineDot(n, L3_X + q[0], q[1], q[2], wn.uX, wn.uY, wn.uZ); n++;
    }
    return n;
  }
  var DL_X = 0, DL_Z = 0, DL_H = 0;                              // where the line is and which way it runs (over the ground)
  var DL_KEPT = false, DL_AT = [0, 0, 0, 0, false];             // the dots as laid are kept while she stands and faces the same way (where she stood: x, y, z, heading, on a wall)
  function dashLineMoving() {                                    // is a platform or door within the line's reach? Then the ground under it can change, so it is laid again every frame
    if (level !== 3 || !SB) return false;
    var ex = player.position.x - L3_X, z = player.position.z, R = DASH_LINE_LEN + 40;
    for (var i = 0; i < SB.movers.length; i++) { var m = SB.movers[i]; if (ex + R >= m.minx + m.off[0] && ex - R <= m.maxx + m.off[0] && z + R >= m.minz + m.off[1] && z - R <= m.maxz + m.off[1]) return true; }
    return false;
  }
  function dashLineTick(on) {                                   // called every frame from loop.js with dashNow
    dashLine.visible = !!on;
    if (!on) { DL_KEPT = false; return; }                       // every new charge (and every return from a menu) lays it afresh
    var p = player.position, a = DL_AT;
    if (DL_KEPT && p.x === a[0] && p.y === a[1] && p.z === a[2] && heading === a[3] && wallOn === a[4]) return;
    a[0] = p.x; a[1] = p.y; a[2] = p.z; a[3] = heading; a[4] = wallOn; DL_KEPT = !dashLineMoving();
    var walls = level === 3 && SB && SB.wallH, n = 0, k = 0, ny = 1;
    DL_X = player.position.x; DL_Z = player.position.z; DL_H = heading;
    if (walls && wallOn) { var w0 = srFind(DL_X - L3_X, DL_Z, player.position.y); if (w0) n = dashLineWall(w0, 0, false); }
    var yPrev = player.position.y;
    while (n < DASH_LINE_N) {
      k++; var x = DL_X - Math.sin(DL_H) * DASH_LINE_STEP * k, z = DL_Z - Math.cos(DL_H) * DASH_LINE_STEP * k, y = groundH(x, z);
      if (walls) {                                                 // running onto a wall from a bank no more than WALL_STEEP gentler than it (as she would; a much steeper one she hits instead)
        var w = srFind(x - L3_X, z, yPrev);
        if (w && Math.abs(w.a) <= w.hw && Math.abs(w.d) < 1.5 && Math.acos(Math.max(-1, Math.min(1, w.uY))) * 57.29578 - Math.acos(Math.min(1, ny)) * 57.29578 <= WALL_STEEP) {
          var n2 = dashLineWall(w, n, true); if (n2 > n) { n = n2; k = 0; yPrev = groundH(DL_X, DL_Z); ny = 1; continue; }
        }
      }
      var nx = -dashLineSlope(x, z, y, 1, 0), nz = -dashLineSlope(x, z, y, 0, 1); ny = 1 / Math.sqrt(1 + nx * nx + nz * nz);
      dashLineDot(n, x, y, z, nx, 1, nz); n++; yPrev = y;
    }
    dashLine.instanceMatrix.needsUpdate = true;
  }
  window.__dashLine = function () { var a = new THREE.Matrix4(), b = new THREE.Matrix4(); dashLine.getMatrixAt(0, a); dashLine.getMatrixAt(DASH_LINE_N - 1, b); return [dashLine.visible, [a.elements[12], a.elements[13], a.elements[14]], [b.elements[12], b.elements[13], b.elements[14]]]; };   // (tests: shown?, first dot, last dot)
  window.__dashDots = function () { var M = new THREE.Matrix4(), r = []; for (var i = 0; i < DASH_LINE_N; i++) { dashLine.getMatrixAt(i, M); var e = M.elements, l = Math.hypot(e[4], e[5], e[6]) || 1; r.push([e[12], e[13], e[14], e[4] / l, e[5] / l, e[6] / l]); } return r; };   // (tests: every dot, and the way it faces)
  window.__wallAt = function (x, z, y) { if (!SB || !SB.wallH) return null; var w = srFind(x - L3_X, z, y); return w && Math.abs(w.a) <= w.hw ? w.d : null; };   // (tests: how far a point is out from the nearest wall's face)
