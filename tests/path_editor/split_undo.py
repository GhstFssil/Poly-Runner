# Layer-Split Overlap: when nothing moves (no stamps overlap, or the pile is already on separate layers) it leaves no undo step; when it moves stamps, one Undo puts them back
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import json
from playwright.sync_api import sync_playwright
T = lambda i, s, l: {"type": "toxic", "id": i, "s": s, "u": 0, "w": 12, "d": 12, "layer": l}
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1400, 'height': 900})
    pg.route('**/fonts.*/**', lambda r: r.abort()); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200])); pg.on('dialog', lambda d: d.accept())
    pg.goto(PE_URL); pe_ready(pg)
    J = lambda: json.loads(pg.evaluate("document.getElementById('json').value"))
    def load(L, W=9): pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}", json.dumps({"version": 2, "width": W, "pieces": [{"len": 300}], "layers": [{"id": 1, "name": "A"}, {"id": 2, "name": "B"}], "objects": L})); frames(pg)
    def sel_all(): pg.evaluate("document.querySelector('#tools [data-tool=\"select\"]').click()"); pg.mouse.move(700, 450); pg.keyboard.press('Control+a'); frames(pg)
    def split(): pg.click('#insp button[data-gact="split"]'); frames(pg)
    def width(v): pg.evaluate("v=>{const w=document.getElementById('width');w.value=v;w.dispatchEvent(new Event('change'))}", v); frames(pg)
    def undo(): pg.click('#undo'); frames(pg)
    layers = lambda: sorted(o.get('layer') for o in J()['objects'])
    for name, L in (('apart', [T(1, 50, 1), T(2, 200, 1)]), ('overlapping but on separate layers', [T(1, 50, 1), T(2, 50, 2)])):
        load(L); sel_all(); width('20'); split()
        undo()
        chk(name + ': Undo after a Split that moved nothing takes back the edit before it', J()['width'] == 9, J()['width'])
    load([T(1, 50, 1), T(2, 50, 1)]); sel_all(); width('20'); split()
    chk('overlapping stamps on one layer are split', layers()[0] != layers()[1], layers())
    undo()
    chk('one Undo puts them back on one layer', layers()[0] == layers()[1] and J()['width'] == 20, (layers(), J()['width']))
    chk('no page errors', not errs, errs[:3]); b.close(); done()
