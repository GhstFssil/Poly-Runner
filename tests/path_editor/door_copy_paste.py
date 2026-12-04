# Door copy paste: select all, copy, paste and undo leaves both doors with their settings (links, After's mode, slide, tilts, sink)
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import json
from playwright.sync_api import sync_playwright
J={"version":2,"width":9,"pieces":[{"len":300}],"objects":[
 {"type":"door","id":9,"s":40,"u":0,"width":12,"height":10,"mode":"closed","links":[5],"after":{"mode":"cycle","speed":3,"openTiltX":80,"sink":False},"shutTiltX":45,"openTiltX":45,"slide":"edge"},
 {"type":"door","id":10,"s":90,"u":0,"width":12,"height":10,"sink":False},
 {"type":"minion","id":5,"x":20,"z":-120,"idle":True}]}
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':900}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:200])); pg.route('**/fonts.*/**',lambda r:r.abort())
    pg.goto(PE_URL); pg.wait_for_timeout(1200)
    pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}",json.dumps(J)); pg.wait_for_timeout(300)
    pg.evaluate("document.querySelector('#tools [data-tool=\"select\"]').click()"); pg.keyboard.press('Control+a'); pg.wait_for_timeout(200); pg.keyboard.press('Control+c'); pg.keyboard.press('Control+v'); pg.wait_for_timeout(300); pg.keyboard.press('Control+z'); pg.wait_for_timeout(300)
    out=json.loads(pg.evaluate("document.getElementById('json').value"))
    want={o['id']:o for o in J['objects'] if o['type']=='door'}
    doors={o['id']:o for o in out['objects'] if o['type']=='door'}
    chk('after copy, paste and undo: the two doors, as loaded', sorted(doors)==[9,10], sorted(doors))
    for i,w in want.items():
        d=doors.get(i,{}); keep=['mode','links','after','slide','sink','shutTiltX','openTiltX']
        W=dict(w); W.update({'after':{'mode':w['after']['mode']}} if 'after' in w else {})   # a door's After keeps only its mode (one door behaviour)
        chk('door %d keeps %s'%(i,', '.join(k for k in keep if k in w)), all(d.get(k)==W[k] for k in keep if k in w), {k:d.get(k) for k in keep})
    chk('no page errors', not errs, errs[:3]); b.close(); done()
