# Drawn patch limits: typing a Width or Length past the box's range on a drawn patch is held to 4 to 20000, like any other patch, and stretches the outline by that
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import json
from playwright.sync_api import sync_playwright
s=open(PE_FILE).read()                                        # a copy with one hook to select a stamp
s=s.replace("  function w2s(x, z) {","  window.__sel = function (i) { setSelList([S.objs[i]]); renderInsp(); draw(); };\n  function w2s(x, z) {",1)
open('/tmp/polyrun-work/pe_drawn.html','w').write(s)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':900}); pg.route('**/fonts.*/**', lambda r: r.abort()); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
    pg.goto('file:///tmp/polyrun-work/pe_drawn.html'); pe_ready(pg)
    J=lambda: json.loads(pg.evaluate("document.getElementById('json').value"))
    lay={"version":2,"pieces":[{"len":200}],"objects":[{"type":"patch","id":1,"x":0,"z":-50,"shape":"drawn","points":[[-50,-30],[50,-30],[50,30],[-50,30]],"width":100,"length":60,"ground":"grass","edge":"soft"}]}
    pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}", json.dumps(lay)); frames(pg)
    pg.evaluate("__sel(0)"); frames(pg)
    for k, big in (('w', '99999999'), ('d', '1e9')):
        pg.evaluate("a=>{var i=document.querySelector('#insp input[data-ok=\"'+a[0]+'\"]'); i.value=a[1]; i.dispatchEvent(new Event('change',{bubbles:true}))}", [k, big]); frames(pg)
        o=J()['objects'][0]
        chk('drawn patch %s typed %s: %s is at most 20000'%(k, big, o['width' if k=='w' else 'length']), 1 <= o['width' if k=='w' else 'length'] <= 20000)
        chk('its outline stays within the range (%s)'%o['points'][0], all(abs(c) <= 20000 for q in o['points'] for c in q))
    chk('no page errors: %s'%errs, not errs)
    b.close()
done()
