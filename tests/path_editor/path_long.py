# Path: a file with a path over 100000 units long (stopped at 100000, with a note), or whose segments add up to a negative length, loads, draws and round-trips without errors
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import json
from playwright.sync_api import sync_playwright
LONG = {"version": 2, "width": 9, "pieces": [{"len": 20000}] * 6, "objects": [{"type": "tree", "id": 1, "s": 110000, "u": 4}]}   # six full-length segments: the longest the inspector allows, six times
NEG = {"version": 2, "width": 9, "pieces": [{"len": -50}, {"len": -100, "ang": 45}], "objects": []}
TWO = {"version": 2, "width": 9, "pieces": [{"len": 20000}] * 6, "extraPaths": [{"x": 50, "z": 0, "pieces": [{"len": 100}]}], "objects": []}
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1400, 'height': 900})
    pg.route('**/fonts.*/**', lambda r: r.abort()); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200])); pg.on('dialog', lambda d: d.accept())
    pg.goto(PE_URL); pe_ready(pg)
    for name, J in (('a 120000-long path', LONG), ('negative segment lengths', NEG), ('a 120000-long path with a second path', TWO)):
        pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}", json.dumps(J)); frames(pg)
        msg = pg.evaluate("document.getElementById('msg').textContent")
        chk(name + ': loads (no "not a path file")' + (', the long path stopped at 100000' if J is not NEG else ''), msg == ('Loaded.' if J is NEG else 'Loaded. A path was longer than 100000: stopped at that length.'), msg)
        out1 = pg.evaluate("document.getElementById('json').value")
        pg.evaluate("()=>document.getElementById('load').click()"); frames(pg)
        chk(name + ': the export loads back identical', pg.evaluate("document.getElementById('json').value") == out1)
        pg.mouse.move(700, 400); pg.mouse.wheel(0, 300); frames(pg)   # redraw at another zoom
    chk('no page errors', not errs, errs[:3]); b.close(); done()
