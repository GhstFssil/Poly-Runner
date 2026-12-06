# Loop preset: + Loop and + Corkscrew add ready 3D segments; the Path Editor lays 3D segments exactly where the game does; the Stay-On readout gives the coasting speed a loop needs (√(5 × gravity × radius)) and marks the stretch she falls from at her top speed
import sys, os, json, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
from playwright.sync_api import sync_playwright
from rig import *
s = open(PE_FILE).read()
s = s.replace("  function at(s) {\n", "  window.__pe = { samples: function () { return samples; }, stay: function (a, b) { return stayOn(a, b); }, S: function () { return S; } };\n  function at(s) {\n", 1)
open('/tmp/polyrun-work/pe_loop.html', 'w').write(s)
L = {"version": 2, "width": 9, "pieces": [{"len": 100, "ang": 0, "r": 640, "dy": 0}, {"p3": 1, "len": 251.33, "ang": 0, "pt0": 0, "pitch": 360, "sw": 12}, {"len": 60},
     {"p3": 1, "len": 240, "pt0": 0, "pitch": 0, "roll": 360, "hx": 10}, {"len": 50, "roll": 0}, {"p3": 1, "len": 94.25, "pt0": 0, "pitch": 180}, {"p3": 1, "len": 100, "pt0": 180, "pitch": 180}, {"p3": 1, "len": 94.25, "pt0": 180, "pitch": 360, "sw": 14}, {"len": 50}], "objects": []}
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200])); pg.route('**/fonts.*/**', lambda r: r.abort())
    pg.goto('file:///tmp/polyrun-work/pe_loop.html'); pe_ready(pg)
    pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}", json.dumps(L)); frames(pg)
    E = pg.evaluate("window.__pe.samples().map(q=>[+q.x.toFixed(3),+q.z.toFixed(3),+q.y.toFixed(3)])")
    st = pg.evaluate("window.__pe.stay(0,1)")
    chk('Stay-On for a radius 40 loop: √(5 × 40 × 40) units/s = 44.7 Zips, and her top speed (80) holds', abs(st['need'] - math.sqrt(5 * 40 * 40) / 2) < 0.3 and not st['red'], st['need'])
    sth = pg.evaluate("window.__pe.stay(0,6)")
    chk('a ceiling (upside down, no curve) cannot hold her: no speed is enough, all red', sth['need'] is None or sth['need'] > 1e9 or sth['need'] == float('inf'), sth['need'])
    n0 = len(pg.evaluate("window.__pe.S().pieces"))
    pg.evaluate("document.querySelector('[data-act=addLoop]').click()"); frames(pg)
    pg.evaluate("document.querySelector('[data-act=addCork]').click()"); frames(pg)
    P = pg.evaluate("window.__pe.S().pieces")
    chk('+ Loop and + Corkscrew each add a 3D segment and a straight out', len(P) == n0 + 4 and P[n0]['p3'] == 1 and P[n0]['pitch'] == 360 and P[n0 + 2]['p3'] == 1 and P[n0 + 2]['hx'] == 10, P[n0:])
    chk('no editor errors', not errs, errs[:3])
    b.close()
g = Rig(w=480, h=320, draw=False); pg = g.pg
pg.evaluate("j=>__sbStart(j)", L); ticks(pg, 1.2)
G = pg.evaluate("__dbg().SB.samples.map(q=>[+q.x.toFixed(3),+q.z.toFixed(3),+q.y.toFixed(3)])")
d = max(max(abs(a[i] - c[i]) for i in range(3)) for a, c in zip(E, G)) if len(E) == len(G) else ('count', len(E), len(G))
chk('the game lays the same 3D samples as the editor (loop, corkscrew, ceiling)', d == 0, d)
chk_errors(g)
done(g)
