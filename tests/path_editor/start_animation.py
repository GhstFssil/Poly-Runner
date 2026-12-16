# Start Animation: the Path Editor's level setting goes into the layout text, undoes, and comes back from the text and after a reload
import sys, os, json; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200])); pg.route('**/fonts.*/**', lambda r: r.abort())
    pg.goto(PE_URL); pe_ready(pg)
    layout = lambda: json.loads(pg.evaluate("document.getElementById('json').value"))
    pick = lambda v: pg.evaluate("v=>{var s=document.getElementById('lvstart');s.value=v;s.onchange()}", v)
    chk('a new layout has none', 'startAnim' not in layout())
    pick('runner'); frames(pg)
    chk('Runner\'s Pose is written to the layout text', layout().get('startAnim') == 'runner', layout().get('startAnim'))
    pg.reload(); pe_ready(pg); frames(pg)
    chk('it is kept over a reload', layout().get('startAnim') == 'runner' and pg.evaluate("document.getElementById('lvstart').value") == 'runner')
    t = pg.evaluate("document.getElementById('json').value")
    pick(''); frames(pg)
    chk('None takes it out again', 'startAnim' not in layout())
    pg.evaluate("t=>{document.getElementById('json').value=t;document.getElementById('load').click()}", t); frames(pg)
    chk('loading the text sets the field', pg.evaluate("document.getElementById('lvstart').value") == 'runner')
    pg.evaluate("document.getElementById('undo').click()"); frames(pg)
    chk('Undo takes the load back', pg.evaluate("document.getElementById('lvstart').value") == '')
    chk('no errors', not errs, errs[:3])
    b.close()
done()
