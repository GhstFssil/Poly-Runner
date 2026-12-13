# Space This Group Evenly: the phases are spread over the platforms of the group that move; one in the group set not to move is left out and keeps its phase
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import json
from playwright.sync_api import sync_playwright
LY = [{"id": 1, "name": "A"}, {"id": 2, "name": "B", "visible": False}]
P = lambda i, mv, s, ly: {"type": "platform", "id": i, "s": s, "u": 0, "move": mv, "travel": 40, "period": 6, "phase": 0, "group": 1, "layer": ly}
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1400, 'height': 900})
    pg.route('**/fonts.*/**', lambda r: r.abort()); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200])); pg.on('dialog', lambda d: d.accept())
    pg.goto(PE_URL); pe_ready(pg)
    J = lambda: json.loads(pg.evaluate("document.getElementById('json').value"))
    def load(L): pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}", json.dumps(L)); frames(pg)
    # platform 1 alone is on a shown layer, so Select All picks it alone; 3 is in the group but does not move
    load({"version": 2, "width": 9, "pieces": [{"len": 300}], "layers": LY, "objects": [P(1, 'side', 50, 1), P(2, 'side', 100, 2), P(3, 'none', 150, 2), P(4, 'side', 200, 2)]})
    pg.evaluate("document.querySelector('#tools [data-tool=\"select\"]').click()"); pg.mouse.move(700, 450); pg.keyboard.press('Control+a'); frames(pg)
    pg.click('#insp button[data-oact=space]'); frames(pg)
    ph = {o['id']: o.get('phase') for o in J()['objects']}
    chk('the three moving platforms are a third of the period apart', [ph[1], ph[2], ph[4]] == [0, 2, 4], ph)
    pg.evaluate("document.querySelector('#tools [data-tool=\"select\"]').click()")
    chk('no page errors', not errs, errs[:3]); b.close(); done()
