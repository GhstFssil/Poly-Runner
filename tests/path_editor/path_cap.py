# Path cap: a typed edit that would take a path past 100000 long is held to the most that fits (Length, a Circular Deck's Radius, a 3D segment's Loop Radius, a second path's Length); edits that fit, or shorten it, are kept
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import json
from playwright.sync_api import sync_playwright
BIG = [{"len": 18000} for _ in range(5)]
LAY = {"version": 2, "width": 9, "pieces": BIG + [{"len": 1000}, {"disc": 1, "rad": 40}, {"p3": 1, "pt0": 0, "pitch": 360, "len": 200}],
       "extraPaths": [{"x": 50, "z": 0, "pieces": BIG + [{"len": 500}]}], "objects": []}
def total(ps): return sum((2 * q['rad'] if q.get('disc') else q.get('len', 0)) for q in ps)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1400, 'height': 900})
    pg.route('**/fonts.*/**', lambda r: r.abort()); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200])); pg.on('dialog', lambda d: d.accept())
    pg.goto(PE_URL); pe_ready(pg)
    pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}", json.dumps(LAY)); frames(pg)
    def typ(pk, i, k, v):
        ok = pg.evaluate("a=>{var t=document.querySelector('#pieces [data-p=\"'+a[0]+'\"] input[data-i=\"'+a[1]+'\"][data-k=\"'+a[2]+'\"]');if(!t)return false;t.value=String(a[3]);t.dispatchEvent(new Event('change',{bubbles:true}));return true}", [pk, i, k, v])
        frames(pg); J = json.loads(pg.evaluate("document.getElementById('json').value"))
        return ok, J['pieces'] if pk == 0 else J['extraPaths'][pk - 1]['pieces']
    ok, ps = typ(0, 5, 'len', 5000)
    chk('an edit that fits is kept', ok and ps[5]['len'] == 5000, (ok, ps[5]))
    ok, ps = typ(0, 5, 'len', 15000); t = total(ps)
    chk('Length past the cap: held so the path is 100000 at most', ok and 99999 <= t <= 100000 and ps[5]['len'] < 15000, (t, ps[5]))
    msg = pg.evaluate("document.getElementById('msg').textContent")
    chk('a note says the path was held', '100000' in msg, msg)
    ok, ps = typ(0, 5, 'len', 100); t0 = total(ps)
    chk('shortening it is kept', ok and ps[5]['len'] == 100, ps[5])
    ok, ps = typ(0, 6, 'rad', 5000); t = total(ps)
    chk('a Circular Deck\'s Radius past the cap: held', ok and 99999 <= t <= 100000 and ps[6]['rad'] < 5000, (t, ps[6]))
    typ(0, 6, 'rad', 40); ok, ps = typ(0, 7, 'lr', 15000); t = total(ps)
    chk('a 3D segment\'s Loop Radius past the cap: held', ok and 99999 <= t <= 100000 and ps[7]['len'] > 200, (t, ps[7]))
    ok, ps = typ(1, 5, 'len', 15000); t = total(ps)
    chk('a second path\'s Length past the cap: held there too', ok and 99999 <= t <= 100000 and ps[5]['len'] < 15000, (t, ps[5]))
    chk('no page errors', not errs, errs[:3]); b.close(); done()
