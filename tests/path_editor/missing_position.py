# Missing position: a layout file whose stamps leave out Across (on the path) or X / Z (free) opens with them at 0, never NaN or null, and comes back identical after a save and reload
import sys, os, json; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
from playwright.sync_api import sync_playwright
TY = ['tree', 'minion', 'seg', 'segchain', 'ledge', 'mud', 'platform', 'toxic', 'checkpoint', 'sign', 'gap', 'wind', 'ramp']
CASES = (('on the path, no Across', {"s": 40}), ('free, no X or Z', {}), ('free, X but no Z', {"x": 5}))
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1400, 'height': 900}); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200])); pg.route('**/fonts.*/**', lambda r: r.abort())
    pg.goto(PE_URL); pe_ready(pg)
    def load(L): pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}", json.dumps(L) if not isinstance(L, str) else L); frames(pg)
    J = lambda: pg.evaluate("document.getElementById('json').value")
    cv = pg.locator('#cv').bounding_box()
    for name, extra in CASES:
        load({"version": 2, "width": 9, "pieces": [{"len": 400}], "objects": [dict({"type": t, "id": i + 1}, **extra) for i, t in enumerate(TY)]})
        t = J(); O = json.loads(t).get('objects', [])
        nulls = [(o['type'], k) for o in O for k, v in o.items() if v is None]
        chk(name + ': every stamp is kept, no position left null', len(O) == len(TY) and not nulls, nulls[:6])
        pg.mouse.click(cv['x'] + cv['width'] * 0.95, cv['y'] + cv['height'] * 0.9); pg.keyboard.press('Control+a'); frames(pg)
        box = 'u' if 's' in extra else 'X'
        vals = pg.evaluate("k=>[...document.querySelectorAll('#insp .grp [data-ok=\"'+k+'\"]')].map(c=>c.value||c.placeholder)", box)
        chk(name + ': the inspector shows ' + ('Across' if box == 'u' else 'X') + ' as a number', vals and all(v not in ('', 'NaN') for v in vals), vals)
        load(t)
        chk(name + ': reloaded, the layout comes back identical', J() == t)
    chk('no errors', not errs, errs[:3])
    b.close()
done()
