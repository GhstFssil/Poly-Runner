# Strip rotation: rot on strip stamps (gap, ledge, mud, Seg Chain): old saves say heading and must still load; the Path Editor now writes rot
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import sys,json

from rig import *
from playwright.sync_api import sync_playwright
def lay(**k):
    o={'type':'gap','id':1,'x':30,'z':-20,'bend':0,'length':40,'width':8,'ends':'round'}; o.update(k)
    return {'width':9,'pieces':[{'t':'straight','len':600}],'objects':[o]}
g=Rig(draw=False)
pts=[[30+d,-20] for d in range(-4,45,2)]+[[30,-20-d] for d in range(-4,45,2)]
def hit(j): return g.ev("a=>window.__ends(a[0],a[1])",[j,pts])
old=hit(lay(heading=90)); new=hit(lay(rot=90)); flat=hit(lay(heading=0))
chk('an old heading 90 covers the same ground as rot 90', old==new)
chk('and differs from 0', old!=flat)
g.close()
J=lay(heading=90)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg=b.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
    pg.route('**/fonts.*/**',lambda r:r.abort()); pg.goto(PE_URL); pg.wait_for_timeout(1200)
    def rt(j):
        pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}",json.dumps(j)); pg.wait_for_timeout(300)
        return json.loads(pg.evaluate("document.getElementById('json').value"))['objects'][0]
    a=rt(J); c=rt(lay(rot=90))
    chk('saved from an old heading file: rot 90, no heading', a.get('rot')==90 and 'heading' not in a, a)
    chk('saved from a rot file: rot 90, no heading', c.get('rot')==90 and 'heading' not in c, c)
    chk('no page errors', not errs, errs[:3]); b.close()
done()
