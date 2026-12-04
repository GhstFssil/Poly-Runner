# Storage full: when the browser refuses to store the autosave, a stamp still lands, the hint changes and nothing throws
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1200,'height':800}); pg.route('**/fonts.*/**', lambda r: r.abort())
    errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
    pg.goto(PE_URL); pg.wait_for_timeout(1200)
    base={"version":2,"width":9,"pieces":[{"len":300}],"objects":[{"type":"start","id":1,"s":10,"u":0}]}
    pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}",json.dumps(base)); pg.wait_for_timeout(300)
    h0=pg.evaluate("document.getElementById('hint').textContent")
    pg.evaluate("() => { Storage.prototype.setItem=function(){throw new Error('QuotaExceededError')}; }")
    pg.evaluate("document.querySelector('#tools [data-tool=\"tree\"]').click()"); bx=pg.locator('#cv').bounding_box(); pg.mouse.click(bx['x']+bx['width']/2,bx['y']+bx['height']/2); pg.wait_for_timeout(200)
    h1=pg.evaluate("document.getElementById('hint').textContent"); n=len(json.loads(pg.evaluate("document.getElementById('json').value"))['objects'])
    chk('storage full: the stamp still lands', n==2, n)
    chk('storage full: the hint says so', h1!=h0, h1[:90])
    chk('no page errors', not errs, errs[:3]); b.close(); done()
