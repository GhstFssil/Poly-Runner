# Path cap: a typed edit that would take a path past 100000 long is held to the most that fits (Length, a Circular Deck's Radius, a 3D segment's Loop Radius, a second path's Length); edits that fit, or shorten it, are kept; a loaded path past it is stopped there, an added piece that doesn't fit is not added, a stretch past it is held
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
    # a file whose paths are already past the cap: stopped at 100000 (the crossing piece shortened, a curve keeping its radius; later pieces dropped)
    def load(L): pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}", json.dumps(L)); frames(pg); return json.loads(pg.evaluate("document.getElementById('json').value"))
    J = load({"version": 2, "width": 9, "pieces": [{"len": 60000}, {"len": 60000, "ang": 30, "r": 114591.6}], "extraPaths": [{"x": 50, "z": 0, "pieces": [{"len": 50000}, {"len": 50000}, {"len": 10}]}], "objects": []})
    ps, xs = J['pieces'], J['extraPaths'][0]['pieces']; msg = pg.evaluate("document.getElementById('msg').textContent")
    chk('load: a path past the cap is stopped at 100000, its last piece shortened, the curve the same radius', len(ps) == 2 and abs(total(ps) - 100000) < 1 and abs(ps[1]['ang'] - 20) < 0.01, ps)
    chk('load: a piece wholly past the cap is dropped', len(xs) == 2 and total(xs) == 100000, xs)
    chk('load: the note says paths were stopped', 'Loaded.' in msg and 'stopped' in msg, msg)
    # + Segment on a path near the cap: not added; on a short one: added
    J = load({"version": 2, "width": 9, "pieces": [{"len": 99900}], "extraPaths": [{"x": 50, "z": 0, "pieces": [{"len": 500}]}], "objects": []})
    pg.evaluate("document.querySelectorAll('#pieces [data-p]').forEach(function(b){b.querySelectorAll('details,.piece').forEach(function(d){d.open=true})})")
    add = lambda pk: pg.evaluate("k=>{var b=document.querySelector('#pieces [data-p=\"'+k+'\"] button[data-act=addSeg]');if(!b)return false;b.click();return true}", pk)
    ok = add(0); frames(pg); J = json.loads(pg.evaluate("document.getElementById('json').value")); msg = pg.evaluate("document.getElementById('msg').textContent")
    chk('+ Segment that would pass the cap: not added, with a note', ok and len(J['pieces']) == 1 and 'not fit' in msg, (ok, len(J['pieces']), msg))
    ok = add(1); frames(pg); J = json.loads(pg.evaluate("document.getElementById('json').value"))
    chk('+ Segment that fits: added', ok and len(J['extraPaths'][0]['pieces']) == 2, ok)
    # stretching a path's end past the cap: held; back toward its start: kept
    J = load({"version": 2, "width": 9, "pieces": [{"len": 9000, "ang": 360, "r": 1432.39}] * 11 + [{"len": 950}], "objects": []})   # eleven full loops back to the start, then a straight: its end stays on screen
    pg.locator('#tools [data-tool="stretch"]').click(); frames(pg)
    bx = pg.locator('#cv').bounding_box(); cx = bx['x'] + bx['width'] / 2; cy = bx['y'] + bx['height'] / 2
    def world(sx, sy):
        pg.mouse.move(sx, sy); t = pg.evaluate("document.getElementById('coord').textContent").split(); return float(t[1]), float(t[3])
    (ax, az), (bx2, bz2) = world(cx - 200, cy - 150), world(cx + 200, cy + 150); kx = (bx2 - ax) / 400; kz = (bz2 - az) / 300
    scr = lambda x, z: (cx - 200 + (x - ax) / kx, cy - 150 + (z - az) / kz)
    def drag(dz):
        e = scr(0, -950); pg.mouse.move(*e); pg.mouse.down(); pg.mouse.move(e[0], e[1] + dz / 2); pg.mouse.move(e[0], e[1] + dz); pg.mouse.up(); frames(pg)
        return json.loads(pg.evaluate("document.getElementById('json').value"))['pieces']
    ps = drag(-10)
    chk('stretching the end on, past the cap: held at most 100000', total(ps) <= 100000, ps[-1])
    ps = drag(10)
    chk('stretching it back toward the start: kept (shorter)', total(ps) < 99950, ps[-1])
    chk('no page errors', not errs, errs[:3]); b.close(); done()
