# Split speed: Layer-Split Overlap on 8 stamps, two of them 5000-long strips side by side (close, not touching), finishes in under 2 s and splits the same piles as before
import sys, os, time; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import json
from playwright.sync_api import sync_playwright
O = [{"type": "ledge", "id": 1, "s": 10, "u": 0, "length": 5000, "width": 6},
     {"type": "ledge", "id": 2, "s": 10, "u": 20, "length": 5000, "width": 6},
     {"type": "tree", "id": 3, "s": 6000, "u": 0}, {"type": "tree", "id": 4, "s": 6000, "u": 0}, {"type": "tree", "id": 5, "s": 6000, "u": 0},
     {"type": "tree", "id": 6, "s": 6300, "u": 0}, {"type": "tree", "id": 7, "s": 6600, "u": 0}, {"type": "tree", "id": 8, "s": 2000, "u": 40}]
L = {"version": 2, "width": 9, "pieces": [{"len": 7000}], "objects": O}
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1400, 'height': 900})
    pg.route('**/fonts.*/**', lambda r: r.abort()); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200])); pg.on('dialog', lambda d: d.accept())
    pg.goto(PE_URL); pe_ready(pg)
    pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}", json.dumps(L)); frames(pg)
    pg.evaluate("document.querySelector('#tools [data-tool=\"select\"]').click()"); pg.mouse.move(700, 450); pg.keyboard.press('Control+a'); frames(pg)
    head = pg.evaluate("(()=>{const e=document.getElementById('insp');return e.hidden?'':e.querySelector('.head').textContent})()")
    chk('all 8 stamps selected', head.startswith('8 stamps selected'), head)
    ms = pg.evaluate("(()=>{const t=performance.now();document.querySelector('#insp button[data-gact=split]').click();return performance.now()-t})()"); frames(pg)
    chk('Layer-Split Overlap takes under 2 s', ms < 2000, '%d ms' % ms)
    ls = [o.get('layer', 1) for o in json.loads(pg.evaluate("document.getElementById('json').value"))['objects']]
    chk('the two strips, side by side, both keep their layer', ls[0] == 1 and ls[1] == 1, ls)
    chk('the three piled trees end up on three layers', len({ls[2], ls[3], ls[4]}) == 3, ls)
    chk('the stamps that overlap nothing keep their layer', ls[0] == 1 and ls[2] == 1 and ls[5:] == [1, 1, 1], ls)
    chk('no page errors', not errs, errs[:3]); b.close(); done()
