# Idle: a minion's and a big minion's Idle survives a load and export in the Path Editor
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1200,'height':800}); pg.route('**/fonts.*/**', lambda r: r.abort())
    errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
    pg.goto(PE_URL); pg.wait_for_timeout(1200)
    base={"version":2,"width":9,"pieces":[{"len":300}],"objects":[{"type":"start","id":1,"s":10,"u":0},{"type":"minion","id":2,"s":100,"u":0,"idle":True},{"type":"minion","id":3,"s":150,"u":2},{"type":"bigminion","id":4,"s":200,"u":0,"idle":True}]}
    pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}",json.dumps(base)); pg.wait_for_timeout(300)
    out=json.loads(pg.evaluate("document.getElementById('json').value"))
    idle={o['id']:o.get('idle') for o in out['objects']}
    chk('Idle minions stay idle, the others do not', idle.get(2) is True and idle.get(4) is True and not idle.get(3), idle)
    chk('no page errors', not errs, errs[:3]); b.close(); done()
