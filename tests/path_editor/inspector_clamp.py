# Inspector clamp: a number typed into a placed stamp's or the next stamp's box is held to that box's min and max
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    pg=b.new_page(viewport={'width':1400,'height':900})
    pg.route('**/fonts.*/**', lambda r: r.abort())
    errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)[:260]))
    pg.on('dialog', lambda d: d.accept())
    pg.goto(PE_URL); pe_ready(pg)
    base={"version":2,"width":9,"pieces":[{"len":400}],"objects":[{"type":"start","id":1,"s":10,"u":0}]}
    pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}",json.dumps(base)); frames(pg)
    cv=pg.locator('#cv').bounding_box()
    def typ(k,v):
        r=pg.evaluate("([k,v])=>{var e=document.querySelector('#insp [data-ok=\"'+k+'\"]');if(!e)return null;var lim=[e.min,e.max];e.value=v;e.dispatchEvent(new Event('change',{bubbles:true}));return lim}",[k,v]); frames(pg)
        return r, pg.evaluate("k=>{var e=document.querySelector('#insp [data-ok=\"'+k+'\"]');return e?e.value:null}",k)
    def objs(t): return [o for o in json.loads(pg.evaluate("document.getElementById('json').value"))['objects'] if o['type']==t]
    def box(k): return pg.evaluate("k=>{var e=document.querySelector('#insp [data-ok=\"'+k+'\"]');return e?e.value:null}",k)
    # the next stamp (nothing placed yet): a Platform's Thickness
    pg.evaluate("()=>document.querySelector('#tools [data-tool=\"platform\"]').click()"); frames(pg)
    lim,v=typ('thick','0'); chk('next stamp: Thickness 0 is held to the box min', lim and v==lim[0], (lim,v))
    pg.mouse.click(cv['x']+cv['width']*0.5, cv['y']+cv['height']*0.5); frames(pg)
    chk('the placed Platform starts with the held Thickness', len(objs('platform'))==1 and box('thick')==lim[0], box('thick'))
    # a placed Ledge
    pg.evaluate("()=>document.querySelector('#tools [data-tool=\"ledge\"]').click()"); frames(pg)
    pg.mouse.click(cv['x']+cv['width']*0.5+40, cv['y']+cv['height']*0.5+40); frames(pg)
    pg.evaluate("()=>document.querySelector('#tools [data-tool=\"select\"]').click()"); frames(pg)
    pg.mouse.click(cv['x']+cv['width']*0.5+40, cv['y']+cv['height']*0.5+40); frames(pg)
    chk('the placed Ledge is selected', pg.evaluate("!!document.querySelector('#insp [data-ok=\"len\"]')") and box('len')==str(objs('ledge')[0]['length']), (box('len'), objs('ledge')))
    lim,v=typ('len','-50'); chk('placed Ledge: Length -50 is held to the box min', lim and v==lim[0], (lim,v))
    lg=objs('ledge'); chk('the layout has the held Length', len(lg)==1 and float(lim[0]) in lg[0].values(), lg)
    lim,v=typ('len','1000000'); chk('placed Ledge: Length 1e6 is held to the box max', lim and v==lim[1], (lim,v))
    lim,v=typ('len','30'); chk('a value inside the limits is kept', v=='30', (lim,v))
    chk('no page errors', not errs, errs)
    b.close(); done()
