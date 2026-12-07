# Builds the Path Editor into the game: a <template> + a boot function, between markers in the source part that holds them (see src/manifest.json), then rebuilds the game file
import re,sys,os
src=open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'path-editor.html')).read()
css=re.search(r'<style>(.*?)</style>',src,re.S).group(1)
css=css[css.index('*{box-sizing'):].replace('body{','.pe-wrap{',1)
css=css.replace('.pe-wrap{margin:0;','.pe-wrap{margin:0;position:absolute;inset:0;overflow:auto;')
head=""":host([hidden]){display:none!important}
:host{display:block;--bg:#1d1812;--panel:#262019;--ink:#efe6d6;--mute:#a2927c;--line:#3a3226;--accent:#e0703f;--accent-ink:#1d1812;--map:#2a2419;--grid:#352d20;--grid2:#443a29;--road:#9a7c58;--road-edge:#caa77a;--tree:#6fa356;--trunk:#9a7347;--minion:#0e0f11;--eye:#ff5a48;--tox:#58595f;--font-d:'Rubik',system-ui,sans-serif;--font-m:'DM Mono',ui-monospace,monospace;color-scheme:dark}
.pe-bar{display:flex;gap:8px;flex-wrap:wrap;align-items:center;max-width:1400px;margin:-16px auto 12px;position:sticky;top:-16px;z-index:50;background:var(--bg);padding:10px 4px;box-shadow:0 8px 12px -8px rgba(0,0,0,.65)}
.pe-bar b{margin-right:auto;font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:var(--accent)}
canvas:focus{outline:none}
"""
body=src[src.index('</style>')+8:src.index('<script>')]
body=body.replace('<div class="app">','<div class="pe-wrap"><div class="pe-bar"><button id="peClose">← Back</button><b>Dev Mode · Path Editor</b><button id="peL1" class="small">Import Grass Canyon</button><button id="peL2" class="small">Import Oceana Crags</button><button id="peL3" class="small">Import Sunset Hill</button><button id="pe3D" class="small" title="See the layout in 3D beside the editor with a free camera; your edits show up in it a moment after you stop">◉ 3D View</button><span id="pe3DMsg" class="stats"></span><input id="peName" type="text" maxlength="40" placeholder="Name this sandbox" style="width:170px"><button id="peSave" class="small">💾 Save</button><button id="pePlay" class="on">▶ Play in Sandbox</button></div><div class="app">',1)
body=body.rstrip()+'\n</div>'
js=re.search(r'<script>\s*\(function \(\) \{(.*)\}\)\(\);\s*</script>',src,re.S).group(1)
js=js.replace("var $ = function (id) { return document.getElementById(id); };","var $ = function (id) { return SR.getElementById(id); };")
js=js.replace("getComputedStyle(document.documentElement)","getComputedStyle(HOST)")
js=js.replace("document.activeElement","SR.activeElement")
assert "window.addEventListener('keydown'" in js
js=js.replace("window.addEventListener('keydown'","HOST.addEventListener('keydown'")
js+="""
  cv.tabIndex = 0; cv.addEventListener('pointerdown', function () { cv.focus(); });
  HOST.__pe = { pick: function (i) { setSel(i); renderInsp(); }, mapImage: mapImage, size: size, setName: function (n) { $('peName').value = n || ''; }, load: function (j, n) { if (n !== undefined) $('peName').value = n; $('json').value = typeof j === 'string' ? j : JSON.stringify(j); $('load').click(); }, json: function () { return $('json').value; }, selIds: function () { return selList().filter(Boolean).map(function (o) { return o.id; }); },
    pickAt: function (x, z, add) {                                // the 3D View's click: the stamps at that map spot, the nearest first (again: the next one stacked there)
      var z0 = view.zoom; view.zoom = 4; var all = pickAll(x, z); view.zoom = z0;   // footprints as at a close zoom: the map's own zoom must not widen a 3D click
      all.sort(function (a, b) { var pa = pos(S.objs[a]), pb = pos(S.objs[b]); return Math.hypot(pa.x - x, pa.z - z) - Math.hypot(pb.x - x, pb.z - z); });
      return v3Choose(all, add);
    },
    pickId: function (id, add) { for (var i = 0; i < S.objs.length; i++) if (S.objs[i].id === id && objPick(S.objs[i])) return v3Choose([i], add); return false; },
    clearSel: function () { setSel(-1); renderInsp(); draw(); },
    focus: function () { cv.focus({ preventScroll: true }); },
    carryShot: carryShot, carryDrop: carryDrop };
  function carryShot() {                                          // the 3D View's G: the selection as plain spots, and as the map draws it (for its see-through copy)
    var sl = selList().filter(Boolean); if (!sl.length) return null;
    var items = sl.map(function (o) { var p = pos(o); return { id: o.id, x: p.x, z: p.z, ya: o.ya, joined: o.after !== undefined, gap: o.t === 'gap' }; });
    var x0 = 1e18, x1 = -1e18, z0 = 1e18, z1 = -1e18, m = 12;
    items.forEach(function (it) { x0 = Math.min(x0, it.x); x1 = Math.max(x1, it.x); z0 = Math.min(z0, it.z); z1 = Math.max(z1, it.z); });
    sl.forEach(function (o) { m = Math.max(m, (o.len || 0) + (o.w || 0), (o.r || 0) * 1.1, o.d || 0); }); m = Math.min(m, 2000) + 4;
    var ex = x1 - x0 + 2 * m, ez = z1 - z0 + 2 * m, k = Math.min(4, 1024 / Math.max(ex, ez)), c2 = document.createElement('canvas');
    c2.width = Math.ceil(ex * k); c2.height = Math.ceil(ez * k);
    var keep = { cv: cv, ctx: ctx, cx: view.cx, cz: view.cz, zoom: view.zoom, dpr: dpr, hover: hover };
    cv = c2; ctx = c2.getContext('2d'); dpr = 1; hover = null; MAPMODE = true; view.zoom = k; view.cx = (x0 + x1) / 2; view.cz = (z0 + z1) / 2;
    try { ctx.setTransform(1, 0, 0, 1, 0, 0); sl.forEach(function (o) { try { drawObj(o, true); } catch (e) {} }); }
    finally { cv = keep.cv; ctx = keep.ctx; view.cx = keep.cx; view.cz = keep.cz; view.zoom = keep.zoom; dpr = keep.dpr; hover = keep.hover; MAPMODE = false; }
    return { items: items, canvas: c2, cx: (x0 + x1) / 2, cz: (z0 + z1) / 2, w: c2.width / k, h: c2.height / k };
  }
  function carryDrop(moves) {                                     // the 3D View's drop: every carried stamp to its new spot (and true Y) as one undo step, snapping as a map drag does
    var any = false; snap();
    moves.forEach(function (mv) {
      var o = byId(mv.id); if (!o) return; any = true;
      if (o.after === undefined) place2(o, mv.x, mv.z);           // a joined piece rides with what it is joined to
      if (o.t === 'gap') return;
      if (mv.ya === null) delete o.ya; else if (typeof mv.ya === 'number' && isFinite(mv.ya)) { o.ya = Math.round(mv.ya * 100) / 100; delete o.y; }   // as typing a Y in the inspector does
    });
    if (!any) { hist.pop(); return false; }
    afterEdit(false); renderInsp(); draw(); return true;
  }
  function v3Choose(all, add) {                                   // Shift+click in the 3D View adds or removes a stamp, as Alt+click does on the map
    if (!all.length) return false; var cur = selList(), i = all[0];
    if (add) { var o = S.objs[i], l = cur.slice(), at = l.indexOf(o); if (at >= 0) l.splice(at, 1); else l.push(o); setSelList(l); }
    else { if (cur.length === 1) { var k = all.indexOf(S.objs.indexOf(cur[0])); if (k >= 0) i = all[(k + 1) % all.length]; } setSel(i); }
    renderInsp(); draw(); return true;
  }
  // ---- 3D View column handles: drag the bars between 3D | Shortcuts | Inspector | 2D map; widths kept in polyrunner-pe-cols ----
  var APP = SR.querySelector('.app');
  function colsGet() { try { return JSON.parse(localStorage.getItem('polyrunner-pe-cols') || '{}') || {}; } catch (e) { return {}; } }
  function colsPut(k, v) { var c = colsGet(); c[k] = v; try { localStorage.setItem('polyrunner-pe-cols', JSON.stringify(c)); } catch (e) {} }
  function colsApply() { var c = colsGet(); if (c.kw) APP.style.setProperty('--kw', c.kw + 'px'); if (c.sw) APP.style.setProperty('--sw', c.sw + 'px'); }
  colsApply();
  [['kw', 120, 420], ['sw', 240, 720]].forEach(function (d, n) {
    var h = document.createElement('div'); h.className = 'colgrip'; h.id = n ? 'gripSide' : 'gripKeys'; h.title = 'Drag to set the column widths'; APP.appendChild(h);
    h.addEventListener('pointerdown', function (e) {
      e.preventDefault(); h.setPointerCapture(e.pointerId); h.classList.add('on');
      var x0 = e.clientX, w0 = SR.getElementById(n ? 'side' : 'keys').getBoundingClientRect().width, mw0 = cv.getBoundingClientRect().width, raf = 0;
      function mv(ev) {
        var w = Math.max(d[1], Math.min(d[2], w0 + ev.clientX - x0, w0 + mw0 - 160));   // the map keeps at least 160 px
        APP.style.setProperty('--' + d[0], Math.round(w) + 'px');
        if (!raf) raf = requestAnimationFrame(function () { raf = 0; size(); });
      }
      function up() { h.classList.remove('on'); h.removeEventListener('pointermove', mv); h.removeEventListener('pointerup', up); h.removeEventListener('pointercancel', up); colsPut(d[0], parseInt(getComputedStyle(APP).getPropertyValue('--' + d[0])) || null); size(); }
      h.addEventListener('pointermove', mv); h.addEventListener('pointerup', up); h.addEventListener('pointercancel', up);
    });
  });
  $('peSave').onclick = function () {
    var nm = ($('peName').value || '').trim(); if (!nm) { $('peName').focus(); $('peName').placeholder = 'Type a name first'; return; }
    var all = {}; try { all = JSON.parse(localStorage.getItem('polyrunner-sandboxes') || '{}') || {}; } catch (e) {}
    all[nm] = { json: $('json').value, saved: Date.now() };
    try { localStorage.setItem('polyrunner-sandboxes', JSON.stringify(all)); $('peSave').textContent = '✓ Saved'; } catch (e) { $('peSave').textContent = 'Save failed'; }
    setTimeout(function () { $('peSave').textContent = '💾 Save'; }, 1500);
  };
  $('pe3D').onclick = function () { var on = !HOST.__v3On; HOST.__v3On = on; this.classList.toggle('on', on); SR.querySelector('.app').classList.toggle('v3', on); $('pe3DMsg').textContent = ''; var j = null; try { j = JSON.parse($('json').value); } catch (e) {} if (HOST.__v3Toggle) HOST.__v3Toggle(on, j); };
  HOST.__v3Msg = function (t) { $('pe3DMsg').textContent = t; };
  HOST.__v3Reset = function () { HOST.__v3On = false; $('pe3D').classList.remove('on'); SR.querySelector('.app').classList.remove('v3'); $('pe3DMsg').textContent = ''; };
  $('peClose').onclick = function () { if (HOST.__close) HOST.__close(); };
  $('pePlay').onclick = function () { var j = null; try { j = JSON.parse($('json').value); } catch (e) {} if (HOST.__play) HOST.__play(j); };
  $('peL1').onclick = function () { if (HOST.__import) HOST.__import(1); };
  $('peL2').onclick = function () { if (HOST.__import) HOST.__import(2); };
  $('peL3').onclick = function () { if (HOST.__import) HOST.__import(3); };
"""
block="<!--PE-BEGIN-->\n<template id=\"pe-tpl\"><style>"+head+css+"</style>"+body+"</template>\n<script>window.__peBoot=function(SR,HOST){"+js+"};</script>\n<!--PE-END-->\n"
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import build
sp,g=build.part_with('<!--PE-BEGIN-->')
i=g.index('<!--PE-BEGIN-->'); j=g.index('<!--PE-END-->\n')+len('<!--PE-END-->\n'); g=g[:i]+block+g[j:]
build.write_part(sp,g); build.write()
print('ok',len(block))
