# Level files: each shipped level file opens in the Path Editor and saves back with nothing lost, beyond a stamp's heading becoming rot and the ignored trapped (the editor's text box; written, not run)
import sys, os, json; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
from playwright.sync_api import sync_playwright
DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'src', 'data')
LEVELS = ['grass-canyon', 'oceana-crags', 'sunset-hill', 'test-track', 'user-def']
GONE = ('heading', 'trapped')
def same(a, b): return abs(a - b) < 1e-6 if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool) and not isinstance(b, bool) else a == b
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1400, 'height': 900}); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200])); pg.route('**/fonts.*/**', lambda r: r.abort())
    pg.goto(PE_URL); pe_ready(pg)
    def load(txt): pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}", txt); frames(pg)
    def text(): return pg.evaluate("document.getElementById('json').value")
    for name in LEVELS:
        raw = open(os.path.join(DATA, name + '.json')).read(); L = json.loads(raw)
        load(raw); t = text(); J = json.loads(t)
        chk('%s: the same number of path pieces and stamps' % name, len(J.get('pieces', [])) == len(L.get('pieces', [])) and len(J.get('objects', [])) == len(L.get('objects', [])), (len(J.get('pieces', [])), len(L.get('pieces', [])), len(J.get('objects', [])), len(L.get('objects', []))))
        lost = []
        for i, (o, q) in enumerate(zip(L.get('objects', []), J.get('objects', []))):
            for k, v in o.items():
                if k in GONE: continue
                if k not in q or not same(q[k], v): lost.append((i, o.get('type'), k, v, q.get(k)))
            if 'heading' in o and 'rot' not in o and not same(q.get('rot', 0), o['heading']): lost.append((i, o.get('type'), 'heading', o['heading'], q.get('rot')))
        chk('%s: every stamp keeps its values' % name, not lost, lost[:3])
        load(t); chk('%s: opening the saved text again gives it back identical' % name, text() == t)
    chk('no editor errors', not errs, errs[:3])
    b.close()
done()
