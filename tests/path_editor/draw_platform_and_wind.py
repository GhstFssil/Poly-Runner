# Path Editor Draw for Platform and Wind: wind comes out as joined pieces; platforms as separate pieces laid end to end (no joins); both follow the stroke and the game builds them
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import json,math,sys

from playwright.sync_api import sync_playwright
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'draw_strip_stamps.py')).read()
exec(src[src.index('def shape'):src.index('with sync_playwright()')])
lay=None
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1300,'height':850}); pg.route('**/fonts.*/**', lambda r: r.abort())
    errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
    pg.goto(PE_URL); pe_ready(pg)
    base={"version":2,"width":9,"pieces":[{"len":300}],"objects":[{"type":"start","id":1,"s":10,"u":0}]}
    pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}",json.dumps(base)); frames(pg)
    J=lambda: json.loads(pg.evaluate("document.getElementById('json').value"))['objects']
    bx=pg.locator('#cv').bounding_box(); cx=bx['x']+bx['width']/2; cy=bx['y']+bx['height']/2
    def stroke(pts):
        pg.mouse.move(*pts[0]); pg.mouse.down()
        for q in pts[1:]: pg.mouse.move(*q)
        pg.mouse.up(); frames(pg)
    pg.check('#drawOn')
    for kind,dy in (('wind',-150),('platform',150)):
        pg.evaluate("k=>document.querySelector('#tools [data-tool=\"'+k+'\"]').click()",kind)
        S=[(cx-250+i*5, cy+dy+60*math.sin(i/10)) for i in range(101)]
        n0=len(J()); stroke(S); made=[o for o in J()[n0:]]
        chk('%s: a stroke makes several pieces (%d)'%(kind,len(made)), len(made)>1 and all(o['type']==kind for o in made))
        at=shape(J()); joined=sum(1 for o in made if 'after' in o)
        if kind=='wind': chk('wind: every piece after the first is joined (%d of %d)'%(joined,len(made)-1), joined==len(made)-1)
        else:
            chk('platform: no piece is joined (%d)'%joined, joined==0)
            gaps=[math.hypot(at(made[i],made[i]['length'])[0]-made[i+1]['x'],at(made[i],made[i]['length'])[1]-made[i+1]['z']) for i in range(len(made)-1)]
            chk('platform: each starts where the one before ends (worst %.2f)'%max(gaps), max(gaps)<0.3)
        hint=pg.evaluate("document.getElementById('hint').textContent"); print('  hint:',hint)
    chk('platform hint does not say joined', 'joined platform' not in hint)
    chk('no page errors %s'%errs, not errs)
    lay=json.loads(pg.evaluate("document.getElementById('json').value")); b.close()
from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg
pg.click('#bDevT'); pg.click('#dtPath'); until(pg, "()=>{var h=document.getElementById('peHost');return !!(h&&h.__pe&&h.shadowRoot&&h.shadowRoot.getElementById('pePlay'))}", 15000)
r=pg.evaluate("j=>document.getElementById('peHost').__yInfo(j)",lay)
chk('the game builds the drawn layout (err %s, %d stamps measured)'%(r.get('err'),len(r['ys'])), not r.get('err') and len(r['ys'])>=len(lay['objects'])-1)
done(g)
