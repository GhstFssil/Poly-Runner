# Negative length: a file's negative segment lengths load as the inspector's minimum (0.5), so the path runs forward; other lengths are kept
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import json
from playwright.sync_api import sync_playwright
NEG = {"version": 2, "width": 9, "pieces": [{"len": -50}, {"len": 30}, {"len": -100, "ang": 45}, {"len": 0}], "extraPaths": [{"x": 50, "z": 0, "pieces": [{"len": -7}]}], "objects": []}
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1400, 'height': 900})
    pg.route('**/fonts.*/**', lambda r: r.abort()); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200])); pg.on('dialog', lambda d: d.accept())
    pg.goto(PE_URL); pe_ready(pg)
    pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}", json.dumps(NEG)); frames(pg)
    msg = pg.evaluate("document.getElementById('msg').textContent")
    chk('the file loads', msg == 'Loaded.', msg)
    J = json.loads(pg.evaluate("document.getElementById('json').value"))
    lens = [q.get('len') for q in J['pieces']]
    chk('negative lengths become 0.5, others are kept', lens == [0.5, 30, 0.5, 0], lens)
    xl = [q.get('len') for q in J['extraPaths'][0]['pieces']]
    chk('a second path\'s negative length becomes 0.5 too', xl == [0.5], xl)
    chk('no page errors', not errs, errs[:3]); b.close(); done()
