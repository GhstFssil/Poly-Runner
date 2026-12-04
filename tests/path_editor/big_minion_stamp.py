# Big Minion stamp: no Placement box; an old layout with trapped:true still loads, and exports without it (pits were removed)
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':900}); pg.route('**/fonts.*/**', lambda r: r.abort()); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
    pg.goto(PE_URL); pg.wait_for_timeout(1500)
    base={"version":2,"width":9,"pieces":[{"len":400}],"objects":[{"type":"bigminion","x":10,"z":-50,"trapped":True,"id":1}]}
    pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}",json.dumps(base)); pg.wait_for_timeout(200)
    pg.evaluate("document.querySelector('#tools [data-tool=\"bigminion\"]').click()"); pg.wait_for_timeout(60)
    chk('next-stamp panel: no Placement box', pg.locator('#insp [data-ok="trap"]').count()==0)
    cv=pg.locator('#cv').bounding_box(); pg.mouse.click(cv['x']+cv['width']*0.4,cv['y']+cv['height']*0.5); pg.wait_for_timeout(80)
    pg.evaluate("document.querySelector('#tools [data-tool=\"select\"]').click()"); pg.wait_for_timeout(60)
    chk('placed big minion: no Placement box', pg.locator('#insp [data-ok="trap"]').count()==0)
    o=pg.evaluate("JSON.parse(document.getElementById('json').value).objects"); chk('the old trapped one loads and both export without trapped', [x['type'] for x in o]==['bigminion','bigminion'] and not any('trapped' in x for x in o), o)
    chk('no page errors', not errs, errs[:3])
done()
