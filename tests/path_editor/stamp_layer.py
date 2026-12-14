# Stamp layer: a new stamp or a paste placed onto a hidden or locked layer shows and unlocks that layer, and the stamp stays selected
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import json
from playwright.sync_api import sync_playwright
def level(vis, lock): return {"version": 2, "width": 9, "pieces": [{"len": 300}], "layers": [{"id": 1, "name": "A", "visible": vis, "locked": lock}], "objects": []}
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1400, 'height': 900})
    pg.route('**/fonts.*/**', lambda r: r.abort()); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200])); pg.on('dialog', lambda d: d.accept())
    pg.goto(PE_URL); pe_ready(pg)
    J = lambda: json.loads(pg.evaluate("document.getElementById('json').value"))
    head = lambda: pg.evaluate("(()=>{const e=document.getElementById('insp');return e.hidden?'':e.querySelector('.head').textContent})()")
    def load(L): pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}", json.dumps(L)); frames(pg)
    def tool(t): pg.evaluate("t=>document.querySelector('#tools [data-tool=\"'+t+'\"]').click()", t); frames(pg)
    def shut(): l = J()['layers'][0]; return l.get('visible') is False or bool(l.get('locked'))
    for name, vis, lock in (('hidden', False, False), ('locked', True, True)):
        load(level(vis, lock)); tool('tree'); pg.mouse.click(700, 450); frames(pg)
        chk('stamped onto a %s layer: the layer is shown and unlocked' % name, len(J()['objects']) == 1 and not shut(), J()['layers'])
        tool('select'); chk('stamped onto a %s layer: the stamp stays selected' % name, head().startswith('Tree') and 'Delete' in head(), head())
    # paste: copy a stamp, then paste it while its layer is hidden
    load(level(True, False)); tool('tree'); pg.mouse.click(700, 450); frames(pg); tool('select'); pg.mouse.click(700, 450); frames(pg); pg.keyboard.press('Control+c')
    load(level(False, True)); pg.mouse.move(600, 400); pg.keyboard.press('Control+v'); frames(pg)
    chk('pasted onto a hidden, locked layer: shown and unlocked, the paste selected', len(J()['objects']) == 1 and not shut() and head() != '', (J()['layers'], head()))
    chk('no page errors', not errs, errs[:3])
    b.close()
done()
