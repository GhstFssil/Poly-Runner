# Path panel: Delete Path frees a piece joined to a stamp on that path where it stood (as deleting the stamp does), and the Width box shows the width the layout took
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import json
from playwright.sync_api import sync_playwright
L={"version":2,"width":9,"pieces":[{"len":300}],"extraPaths":[{"x":200,"z":0,"pieces":[{"len":300}]},{"x":400,"z":0,"pieces":[{"len":300}]}],
   "objects":[{"type":"ledge","id":1,"s":100050,"u":0,"length":40},{"type":"ledge","id":2,"after":1,"turn":0,"length":40},{"type":"tree","id":3,"s":200050,"u":0}]}
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':900}); pg.route('**/fonts.*/**', lambda r: r.abort()); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
    pg.goto(PE_URL); pe_ready(pg)
    objs=lambda: {o['id']:o for o in json.loads(pg.evaluate("document.getElementById('json').value"))['objects']}
    pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}", json.dumps(L)); frames(pg)
    pg.evaluate("document.querySelector('#pieces [data-path=\"1\"]').open=true"); frames(pg)
    pg.locator('#pieces [data-p="1"] button[data-act="delPath"]').first.click(); frames(pg)
    o=objs()
    chk('the ledge on path 2 goes with it', 1 not in o, list(o))
    chk('the joined ledge stays where it stood, on its own: %s'%o.get(2), o.get(2) and o[2].get('x')==200 and o[2].get('z')==-90 and 'after' not in o[2])
    chk('the tree on path 3 moves up to path 2', o.get(3,{}).get('s')==100050)
    pg.click('#undo'); frames(pg)
    chk('undo brings the path and the joined ledge back', objs().get(2,{}).get('after')==1 and 1 in objs())
    for typed, want in [('-5', 2), ('1e9', 40), ('', 9), ('12', 12)]:
        pg.fill('#width', typed); pg.press('#width', 'Tab'); frames(pg)
        w=json.loads(pg.evaluate("document.getElementById('json').value"))['width']
        chk('Width typed %r: the layout takes %s and the box shows it'%(typed, want), w==want and pg.input_value('#width')==str(want), (w, pg.input_value('#width')))
    chk('no page errors: %s'%errs, not errs)
    b.close()
done()
