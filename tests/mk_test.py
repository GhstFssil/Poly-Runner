# make a test copy of the game with extra hooks (never shipped)
import sys
import os
src=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'poly-runner.html')
dst=sys.argv[2] if len(sys.argv)>2 else '/tmp/polyrun-work/t/aud.html'
s=open(src).read()
a="  window.__tp = function (x, z) {"
assert s.count(a)==1
hooks=r"""
  window.__ends = function (j, pts) { var old = SB; SB = sbBuild(j); var B = SB, out = pts.map(function (p) { var g = false, m = false, l = false; sbNear(B.gapH, p[0], p[1], B.maxG, function (e) { if (!g && sbIn(e, p[0], p[1], 0)) g = true; }); sbNear(B.mudH, p[0], p[1], B.hw + 2, function (e) { if (!m && sbIn(e, p[0], p[1], 0)) m = true; }); sbNear(B.ledgeH, p[0], p[1], B.maxL, function (e) { if (!l && sbIn(e, p[0], p[1], 0)) l = true; }); return [g ? 1 : 0, m ? 1 : 0, l ? 1 : 0]; }); SB = old; return out; };
  window.__sbStart = function (j) { startSandbox(j); };
  try { INTRO_SECS = 0; } catch (e) {}   // the Level Intro is off in tests; __intro(3) turns it on. __intro() reads [seconds left, its text, hidden]
  window.__startPose = function () { return mollyW.RunnersPose || 0; };   // the weight of her Runner's Pose clip
  window.__intro = function (s) { if (s !== undefined) INTRO_SECS = s; return [introT, introEl.textContent, introEl.hidden]; };
  window.__phys2 = function () { var o = {}, f = { GRAV: function () { return GRAV; }, GRIP: function () { return GRIP; }, WALL_GRIP: function () { return WALL_GRIP; }, JUMP_V: function () { return JUMP_V; }, JUMP_H: function () { return JUMP_H; }, TURN_R: function () { return TURN_R; }, ARC_CX: function () { return ARC_CX; }, PLAYER_H: function () { return PLAYER_H; }, PLAYER_RADIUS: function () { return PLAYER_RADIUS; }, MAX_TURN: function () { return MAX_TURN; }, SLAM_ACC: function () { return SLAM_ACC; }, SLAM_MAX: function () { return SLAM_MAX; }, AIR_GRIP: function () { return AIR_GRIP; } }; Object.keys(f).forEach(function (k) { try { o[k] = f[k](); } catch (e) { o[k] = 'n/a'; } }); return o; };
  window.__mudAt = function (x, z) { return sbMudAt(x, z); };
  window.__put = function (x, y, z) { player.position.set(x, y, z); fallTop = y; vy = 0; grounded = true; speed = 0; wallOn = false; srW = null; };
  window.__gH = function (x, z) { return groundH(x, z); };
  window.__ens = function () { return MOBS.map(function (e, i) { return { i: i, x: e.x, z: e.z, fy: e.fy, H: e.H, R: e.R, sc: e.sc, dead: e.dead, act: e.act, hearts: e.hearts, big: e.big, sbp: !!e.sbp, top: e.c.top, stomp: e.c.stomp, vis: e.g.visible, gz: !!e.gz, ay: e.ay, gm: e.gm, vx: e.vx, vz: e.vz }; }); };
  window.__vy = function (v) { if (v !== undefined) { vy = v; grounded = false; } return vy; };
  window.__ball = function () { return ballOn; };
  window.__bodyFwd = function () { player.updateMatrixWorld(true); var v = new THREE.Vector3(0, 0, -1).applyQuaternion(body.getWorldQuaternion(new THREE.Quaternion())); return [v.x, v.y, v.z]; };   // (tests: which way her frame points, so Pitch shows as y)
  window.__spd = function (v) { if (v !== undefined) speed = v; return speed; };
  window.__setHd = function (v) { heading = v; yaw = v; return heading; };   // her heading (and the camera's): the game's own __hd() is a reader and replaces any __hd set here
  window.__yaw = function (v, p) { yaw = v; if (p !== undefined) pitch = p; return yaw; };   // the camera only (she keeps her heading while moving)
  window.__gr = function () { return grounded; };
  window.__grad = function (x, z) { gradAt(x, z); return [ggx, ggz, typeof ggPath === 'undefined' ? null : ggPath, typeof tooSteep === 'function' ? tooSteep(x, z) : null]; };
  window.__chunks = function (x, z) { updateChunks(x, z, 99); scene.updateMatrixWorld(true); };
  window.__ray = function (x, z, y0) { var r = new THREE.Raycaster(new THREE.Vector3(x, y0 === undefined ? 2000 : y0, z), new THREE.Vector3(0, -1, 0)); r.camera = camera; return r.intersectObjects(scene.children, true).filter(function (h) { var o = h.object; while (o) { if (o === player) return false; o = o.parent; } return h.object.visible !== false; }).slice(0, 4).map(function (h) { var o = h.object, kind = o.userData && o.userData.ci !== undefined ? 'chunk' : (o.geometry && o.geometry.type === 'PlaneGeometry' && o.material === waterMesh.material) ? 'water' : (SB && SB.meshes.indexOf(o) >= 0) ? 'sb' + SB.meshes.indexOf(o) : o.type; return [+h.point.y.toFixed(3), kind]; }); };
  window.__l3m = function (x, z) { return level3H(x, z); };
  window.__L3X = function () { return L3_X; };
  window.__wTop = function (x, z) { return sbWaterTop(x, z); };
  window.__steep = function (x, z, rx, rz) { return tooSteep(x, z, rx, rz); }; window.__wide = function (x, z, dx, dz) { return slopeWide(x, z, dx, dz); }; window.__sg = function (a, b) { if (a !== undefined) { sgx = a; sgz = b; } return [sgx, sgz, STEEP_REL_MIN]; };   // Relative Slope Check
  window.__cfgSet = function (k, v) { RIGCFG[k] = v; applyStats(); return RIGCFG[k]; };   // a character stat, as the Rig Editor would set it
  window.__l3f = function (x, z) { var y = level3H(x, z); return [y, sbDeckTop(x, z, null) > -1e8 ? 1 : 0, wL2, l3Tx, l3Bk]; };
  window.__tb = function (k, x, z, t) { return sbTerrBase(k, x, z, t); };
  window.__foot = function (x, z) { return sbFoot(x, z); };
  window.__slabTop = function (x, z, py) { return sbSlabTop(x, z, py === undefined ? null : py); };
  window.__gh0 = function (x, z) { return groundH0(x, z); };
  window.__T = function () { return { scene: scene, player: player, camera: camera, renderer: renderer, THREE: THREE }; };
  window.__streaks = function () { var n = 0, o = 0; for (var i = 0; i < streaks.length; i++) if (streaks[i].mesh.visible) { n++; o = Math.max(o, streaks[i].mesh.material.opacity); } return [n, +o.toFixed(3)]; };   // (tests: Strafe streaks showing, their strongest opacity)
  window.__camOv = null; (function () { var cam2 = null; function loop() { if (window.__camOv) { if (!cam2) cam2 = camera.clone(); var o = window.__camOv; cam2.aspect = camera.aspect; cam2.fov = o.fov || 60; cam2.far = 4000; cam2.updateProjectionMatrix(); cam2.position.set(o.p[0], o.p[1], o.p[2]); cam2.lookAt(o.l[0], o.l[1], o.l[2]); renderer.render(scene, cam2); } requestAnimationFrame(loop); } setTimeout(function () { requestAnimationFrame(loop); }, 3000); })();
  window.__molly = function () { var bb = mollyRoot ? new THREE.Box3().setFromObject(mollyRoot) : null, n = 0, nan = 0; if (mollyMesh) { var a = mollyMesh.geometry.attributes.position.array; n = a.length / 3; for (var i = 0; i < a.length; i++) if (!isFinite(a[i])) nan++; } return { on: mollyOn, hasRoot: !!mollyRoot, verts: n, nan: nan, bb: bb ? [bb.min.y, bb.max.y, bb.max.x - bb.min.x] : null, clips: Object.keys(mollyAct), w: mollyW, durs: Object.keys(mollyAct).map(function (k) { return +mollyAct[k].getClip().duration.toFixed(3); }), holdF: mollyHoldF, bodyKids: body.children.length, stored: typeof mollySavedBytes === 'number' ? mollySavedBytes : -1, storedLS: (localStorage.getItem('mollyGlb') || '').length, hold: [typeof mollyHold === 'function' && mollyAct.Slide ? mollyHold('Slide', mollyAct.Slide.getClip().duration) : null, mollyAct.Faceplant ? mollyHold('Faceplant', mollyAct.Faceplant.getClip().duration) : null] }; };
  window.__phys = function () { return { GRAV: GRAV, GRIP: GRIP, DRIFT_GRIP: DRIFT_GRIP, WALL_FADE: WALL_FADE, SLOPE_FADE: SLOPE_FADE, WALL_GRIP: WALL_GRIP, JUMP_V: JUMP_V, JUMP_H: JUMP_H, TURN_R: TURN_R, ARC_CX: ARC_CX, RUN_SPEED: RUN_SPEED, PLAYER_H: PLAYER_H, PLAYER_RADIUS: PLAYER_RADIUS, SLIDE_H: SLIDE_H, mollyScale: mollyScale, FRIC: FRIC, TERM_V: TERM_V }; };
  window.__pushOutOf = function (x, z, d) { pushOutOf(x, z, d); }; window.__bounce = function (i) { var e = MOBS[i]; bounceOffBig(e, e.R + 0.5); };
  window.__shakeAmp = function () { return shakeAmp; };
  window.__ballLean = function () { return [ballGroup.rotation.z, sideLean, ballOn, grounded, wallOn]; };
  window.__setHp = function (v) { hp = v; drawHearts(); };
  window.__respawn = function () { outOfHearts(); }; window.__resetLevel = function () { resetLevel(); }; window.__spawnCol = function () { return [spawnRed.color.getHex(), spawnT]; }; window.__rp = function () { return [rpHold, rpReady]; };
  window.__solid = function (x, y, z) { return laserSolid(x, y, z, null); };
  window.__state = function () { return { grounded: grounded, vy: vy, speed: speed, heading: heading, yaw: yaw, wallOn: wallOn, fpOn: fpOn, hp: hp, x: player.position.x, y: player.position.y, z: player.position.z, plOn: plOn, slDeg: slDeg, camZoom: camZoom, camPull: camPull, freeLook: freeLook, lookBack: lookBack }; };
"""
s=s.replace(a,hooks+a)
a2="initScene();buildStatic();renderPart();setMode('run');applyTheme();"
assert s.count(a2)==1
s=s.replace(a2,"HOST.__rigdbg=function(){return {hold:hold,holdT:holdT,takeSettings:takeSettings,DEFC:DEFC,DEFB:DEFB,ptv:function(){return PTV;},ptList:function(){return ptList;},ptSel:ptSel,toolSet:toolSet,ptWorld:ptWorld,toScr:toScr,ptEd:ptEd,ptMirror:ptMirror,ptpos:function(){return PTPOS;},pidv:function(){return PIDV;},ranges_:function(){return ranges;},P:P,DEF:DEF,ui:ui,sk:skMesh,bones:bones,scene:scene,rigRoot:rigRoot,barrier:barrierGroup,camera:camera,renderer:renderer,controls:controls,tList:tList,ringAt:ringAt,SEGS:SEGS,ranges:ranges,setP:function(k,v){P[k]=v;dirty=true;},isDirty:function(){return dirty;},rebuildMs:function(){return rebuild.ms;},hairLocks:function(){return HAIRLOCKS;},locks:function(){return P.locks;},lockData:lockData,lockMirror:function(r){var o=lockMirror(r);dirty=true;return o;},lockPlace:lockPlace,lockAdding:lockAdding,lockDelete:lockDelete,capHit:capHit,rootAt:rootAt,rootList:function(){return rootList;},hairmap:function(){return HAIRMAP;},headPt:function(p){return headPt(p).toArray();},pickLock:function(i){ui.lock=i;select('Hair');},lockAt:lockAt,tool:function(){return tool;},drawLast:function(){return drawFit.last;},poseFor:poseFor,faceSheet:faceSheet,seeThru:function(){return seeThru;},groups:function(){return skMesh.geometry.groups.map(function(g){return [g.start,g.count,g.materialIndex];});},pickRay:function(o,t){var r=new THREE.Ray(new THREE.Vector3().fromArray(o),new THREE.Vector3().fromArray(t).sub(new THREE.Vector3().fromArray(o)).normalize());return pickSeg(r);}};};"+a2)
a3="    renderer.render(scene, camera);"
assert s.count(a3)==1
s=s.replace(a3,"    if (!window.__noRender) renderer.render(scene, camera);")
a6="    var sdt = playing ? dt : 0;"
assert s.count(a6)==1, a6
s=s.replace(a6,a6+" window.__simT = (window.__simT || 0) + sdt;")   # sim time, for rates that must not depend on the frame rate
a4="  prims.forEach(function(pr){soups[pr.key]=soupOf(pr);});"
assert s.count(a4)==1
s=s.replace(a4,a4+"Object.defineProperty(window,'__soups0',{configurable:true,get:function(){return JSON.stringify(soups);}});window.__weldlog=[];")   # the text is made only when a test reads it
a5="        if(la.length!==1||lb.length!==1||la[0].open||lb[0].open||la[0].pts.length<3||lb[0].pts.length<3){ok=false;return;}"
assert s.count(a5)==1
s=s.replace(a5,"window.__weldlog.push([ch.key,la.map(function(l){return l.pts.length+(l.open?'o':'')}),lb.map(function(l){return l.pts.length+(l.open?'o':'')})]);"+a5)
# Fixed-step play (core/physics_same.py): __fstep(n, ms, keys) holds the browser's own frames and runs n frames of exactly ms each,
# on a clock of its own (starts at 1e6), so the same inputs give the same run on any build. __unhold() gives the frames back.
# A later __fstep run carries that clock on (never back to an earlier time), so timers set on it (Surface Run's wallCool) stay valid.
a7="  function frame(now) {\n    requestAnimationFrame(frame);\n"
assert s.count(a7)==1
s=s.replace(a7,"""  window.__fstep = function (n, ms, k) { if (!window.__held) { window.__held = true; window.__fnow = Math.max(1e6, window.__fnow || 0, performance.now()); last = window.__fnow; }
    if (k) for (var q in k) { if (q === 'jump') { if (k[q]) { jumpBuf = 0.15; spaceDown = true; } else spaceDown = false; } else keys[q] = k[q]; }
    for (var i = 0; i < n; i++) { window.__fnow += ms; frame(window.__fnow, true); } };
  window.__unhold = function () { window.__held = false; last = performance.now(); };
  function frame(now, man) {
    if (!man) requestAnimationFrame(frame);
    if (window.__held && !man) return;
""")
import os; os.makedirs(os.path.dirname(dst),exist_ok=True); open(dst,'w').write(s); print('test copy ->',dst,len(s))
