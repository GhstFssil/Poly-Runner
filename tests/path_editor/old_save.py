# Old save: a layout this browser kept under the oldest storage key (v1, no layers, no other paths) opens in the Path Editor with its path and stamps, on the first layer, and is kept under today's key from then on
import sys, os, json; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
from playwright.sync_api import sync_playwright
V1 = {"width": 9, "pieces": [{"len": 100, "ang": 0, "r": 640, "dy": 0}, {"len": 50, "ang": 30, "r": 95.49, "dy": 4}], "objs": [{"t": "tree", "x": 10, "z": -20, "rot": 0}, {"t": "toxic", "x": -15, "z": -60, "size": 8}]}
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200])); pg.route('**/fonts.*/**', lambda r: r.abort())
    pg.goto(PE_URL); pe_ready(pg)
    pg.evaluate("j=>{localStorage.clear();localStorage.setItem('polyrunner-path-editor-v1', j)}", json.dumps(V1))
    pg.reload(); pe_ready(pg); frames(pg)
    chk('the editor starts with no errors', not errs, errs[:3])
    t = pg.evaluate("document.getElementById('json').value")
    try: J = json.loads(t)
    except Exception: J = {}
    chk('the layout text shows the old path', [q.get('len') for q in J.get('pieces', [])] == [100, 50], t[:120])
    O = J.get('objects', [])
    chk('both old stamps are there, the old toxic size read as its width and depth', [o.get('type') for o in O] == ['tree', 'toxic'] and O[1].get('width') == 8 and O[1].get('length') == 8, O)
    chk('the stamp count line lists them', pg.evaluate("document.getElementById('counts').textContent") == '1 tree · 1 toxic patch', pg.evaluate("document.getElementById('counts').textContent"))
    st = pg.evaluate("JSON.parse(localStorage.getItem('polyrunner-path-editor-v2')||'null')")
    chk('it is kept under today\'s key, every stamp on the first layer', bool(st) and len(st.get('layers', [])) == 1 and all(o.get('layer') == st['layers'][0]['id'] for o in st.get('objs', [])) and len(st.get('objs', [])) == 2, st and (st.get('layers'), [o.get('layer') for o in st.get('objs', [])]))
    pg.reload(); pe_ready(pg); frames(pg)
    chk('reopened, the layout comes back identical', pg.evaluate("document.getElementById('json').value") == t)
    chk('no errors after reopening', not errs, errs[:3])
    b.close()
done()
