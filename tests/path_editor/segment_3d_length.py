# 3D segment length: a 3D segment's odd Lengths from a file (0, negative, typed as text) are laid out the same in the Path Editor as in the game, so the map shows where the path really goes
import sys, os, json; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
from playwright.sync_api import sync_playwright
from rig import *
s = open(PE_FILE).read()
s = s.replace("  function at(s) {\n", "  window.__pe = { samples: function () { return samples; } };\n  function at(s) {\n", 1)
open('/tmp/polyrun-work/pe_seg3d_len.html', 'w').write(s)
CASES = {'Length 0': {"p3": 1, "len": 0, "pt0": 0, "pitch": 30}, 'Length -20': {"p3": 1, "len": -20, "pt0": 0, "pitch": 30}, 'Length "60" as text': {"p3": 1, "len": "60", "pt0": "0", "pitch": "45", "ang": 30}}
def lay(seg): return {"version": 2, "width": 9, "pieces": [{"len": 50}, seg, {"len": 40}], "objects": []}
E = {}
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200])); pg.route('**/fonts.*/**', lambda r: r.abort())
    pg.goto('file:///tmp/polyrun-work/pe_seg3d_len.html'); pe_ready(pg)
    for k, seg in CASES.items():
        pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}", json.dumps(lay(seg))); frames(pg)
        E[k] = pg.evaluate("window.__pe.samples().map(q=>[+q.x.toFixed(3),+q.z.toFixed(3),+q.y.toFixed(3)])")
    chk('no editor errors', not errs, errs[:3])
    b.close()
g = Rig(w=480, h=320, draw=False); pg = g.pg
for k, seg in CASES.items():
    pg.evaluate("j=>__sbStart(j)", lay(seg)); until(pg, "__dbg().SB && __dbg().SB.samples && __dbg().SB.samples.length > 0")
    G = pg.evaluate("__dbg().SB.samples.map(q=>[+q.x.toFixed(3),+q.z.toFixed(3),+q.y.toFixed(3)])")
    same = len(E[k]) == len(G) and all(a == c for a, c in zip(E[k], G))
    chk('3D segment ' + k + ': the editor lays the same samples as the game', same, (len(E[k]), len(G), E[k][-1] if E[k] else None, G[-1] if G else None))
chk_errors(g)
done(g)
