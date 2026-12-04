# Several stamps: selected together, -> one inspector section per type; a field differing between them shows (mixed);
# setting a field sets it on every selected stamp of that type (and no other type); one undo puts it back.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':900}); pg.route('**/fonts.*/**', lambda r: r.abort()); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
    pg.goto(PE_URL); pg.wait_for_timeout(1500)
    pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}",json.dumps({"version":2,"width":9,"pieces":[{"len":400}],"objects":[]})); pg.wait_for_timeout(200)
    cv=pg.locator('#cv').bounding_box(); bad=[]
    def stamp(t,fx,fy):
        pg.evaluate("t=>document.querySelector('#tools [data-tool=\"'+t+'\"]').click()",t); pg.wait_for_timeout(60)
        pg.mouse.click(cv['x']+cv['width']*fx, cv['y']+cv['height']*fy); pg.wait_for_timeout(80)
    stamp('ledge',0.3,0.3); stamp('ledge',0.5,0.3); stamp('ledge',0.7,0.3); stamp('tree',0.3,0.7); stamp('tree',0.6,0.7)
    pg.evaluate("document.querySelector('#tools [data-tool=\"select\"]').click()"); pg.wait_for_timeout(60)
    objs=lambda: json.loads(pg.evaluate("document.getElementById('json').value"))['objects']
    # give the first ledge a different height through its own inspector
    pg.mouse.click(cv['x']+cv['width']*0.3, cv['y']+cv['height']*0.3); pg.wait_for_timeout(100)
    e=pg.locator('#insp [data-ok="hgt"]').first; e.fill('9'); e.press('Tab'); pg.wait_for_timeout(100)
    pg.mouse.click(cv['x']+cv['width']*0.95, cv['y']+cv['height']*0.95); pg.keyboard.press('Control+a'); pg.wait_for_timeout(200)
    secs=pg.evaluate("[...document.querySelectorAll('#insp .grp')].map(s=>[s.dataset.gt,s.querySelectorAll('[data-ok]').length])"); print('sections',secs)
    if sorted(s[0] for s in secs)!=['ledge','tree']: bad.append(('sections',secs))
    hg=pg.evaluate("(()=>{var c=document.querySelector('#insp .grp[data-gt=\"ledge\"] [data-ok=\"hgt\"]');return c?[c.value,c.placeholder]:null})()"); print('ledge hgt',hg)
    if hg!=['','(mixed)']: bad.append(('not mixed',hg))
    one=pg.evaluate("(()=>{var a=[...document.querySelectorAll('#insp .grp[data-gt=\"ledge\"] .fields [data-ok]')].map(c=>c.dataset.ok);return a})()"); print('ledge boxes',one)
    for k in ('X','Z','ya','layer'):
        if k not in one: bad.append(('box missing',k))
    before=objs(); trees0=[o for o in before if o.get('t',o.get('type'))=='tree']
    e=pg.locator('#insp .grp[data-gt="ledge"] [data-ok="hgt"]'); e.fill('21'); e.press('Tab'); pg.wait_for_timeout(200)
    after=objs(); led=[o for o in after if o.get('t',o.get('type'))=='ledge']; trees=[o for o in after if o.get('t',o.get('type'))=='tree']
    print('ledge heights',[o.get('height',o.get('hgt')) for o in led])
    if len(led)!=3 or any(o.get('height',o.get('hgt'))!=21 for o in led): bad.append(('not all set',led))
    if trees!=trees0: bad.append('trees changed')
    if pg.evaluate("document.querySelectorAll('#insp .grp').length")!=2: bad.append('selection lost after edit')
    hg2=pg.evaluate("document.querySelector('#insp .grp[data-gt=\"ledge\"] [data-ok=\"hgt\"]').value"); print('shown after',hg2)
    if hg2!='21': bad.append(('shown after',hg2))
    e=pg.locator('#insp .grp[data-gt="ledge"] [data-ok="X"]'); e.fill('33'); e.press('Tab'); pg.wait_for_timeout(200)
    xs=[o.get('x') for o in objs() if o.get('t',o.get('type'))=='ledge']; print('ledge x',xs)
    if xs!=[33,33,33]: bad.append(('X not set on all',xs))
    e=pg.locator('#insp .grp[data-gt="ledge"] [data-ok="ya"]'); e.fill('12'); e.press('Tab'); pg.wait_for_timeout(200)
    ys=[o.get('yAbs') for o in objs() if o.get('t',o.get('type'))=='ledge']; print('ledge y',ys)
    e=pg.locator('#insp .grp[data-gt="ledge"] [data-ok="ya"]'); e.fill(''); e.press('Tab'); pg.wait_for_timeout(200)
    ys2=[o.get('yAbs') for o in objs() if o.get('t',o.get('type'))=='ledge']; print('ledge y emptied',ys2)
    if ys!=[12,12,12] or ys2!=[None,None,None]: bad.append(('Y',ys,ys2))
    for i in range(3): pg.keyboard.press('Control+z'); pg.wait_for_timeout(120)
    pg.keyboard.press('Control+z'); pg.wait_for_timeout(200)
    hs=sorted(o.get('height',o.get('hgt')) for o in objs() if o.get('t',o.get('type'))=='ledge'); print('after undo',hs)
    if 21 in hs: bad.append(('undo',hs))
    chk('one section per kind, (mixed), edits reach every stamp of the kind, Y clears, undo', not bad, bad[:4])
    chk('no page errors', not errs, errs[:2]); b.close()
done()
