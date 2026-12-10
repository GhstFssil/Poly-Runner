# Duplicate: one free stamp is copied 12 units over in X and Z with its settings; a selection of several is copied 20 over, the links joined to the copies; each is one undo step
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import json
from playwright.sync_api import sync_playwright
# a door linked to a minion, both free (x, z) and well off the path, which runs north from 0, 0
J={"version":2,"width":9,"pieces":[{"len":300}],"objects":[
 {"type":"door","id":9,"x":200,"z":-50,"width":12,"height":10,"mode":"closed","links":[5]},
 {"type":"minion","id":5,"x":230,"z":-60,"idle":True}]}
ONE=12    # Duplicate on one stamp: this far over in X and in Z (path-editor.html, $('dup').onclick)
MANY=20   # Duplicate on a selection: this far over (dupSel)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':900}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:200])); pg.route('**/fonts.*/**',lambda r:r.abort())
    pg.goto(PE_URL); pe_ready(pg)
    pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}",json.dumps(J)); frames(pg)
    if pg.is_checked('#attach'): pg.uncheck('#attach')   # copies stay free where they are laid
    pg.evaluate("document.activeElement.blur()")   # keys go to the map, not the checkbox
    out=lambda: json.loads(pg.evaluate("document.getElementById('json').value"))['objects']
    ids=lambda: sorted(q['id'] for q in out())
    bx=pg.locator('#cv').bounding_box(); cx=bx['x']+bx['width']/2; cy=bx['y']+bx['height']/2
    pg.evaluate("document.querySelector('#tools [data-tool=\"select\"]').click()")

    # one stamp: click the minion on the map (screen spot found from the cursor readout at two points)
    def world(sx,sy):
        pg.mouse.move(sx,sy); t=pg.evaluate("document.getElementById('coord').textContent").split()
        return float(t[1]),float(t[3])
    (ax,az),(bx2,bz2)=world(cx,cy),world(cx+100,cy+100); kx=100/(bx2-ax); kz=100/(bz2-az)   # pixels per unit
    M0=J['objects'][1]; pg.mouse.click(cx+(M0['x']-ax)*kx, cy+(M0['z']-az)*kz); frames(pg)
    pg.click('#dup'); frames(pg); o=out(); new=[q for q in o if q['id'] not in (5,9)]
    chk('Duplicate on one minion adds one minion', len(new)==1 and new[0]['type']=='minion', [(q['type'],q['id']) for q in o])
    if len(new)==1:
        n=new[0]; src=J['objects'][1]
        chk('it stands %d over in X and Z'%ONE, abs(n['x']-src['x']-ONE)<1e-6 and abs(n['z']-src['z']-ONE)<1e-6, (n['x'],n['z']))
        chk('it keeps Idle', n.get('idle')==True, n.get('idle'))
    pg.click('#undo'); frames(pg)
    chk('one undo takes it away', ids()==[5,9], ids())

    # a selection: the door and the minion
    pg.mouse.move(cx,cy); pg.keyboard.press('Control+a'); frames(pg)
    pg.click('#dup'); frames(pg); o=out()
    d=[q for q in o if q['type']=='door' and q['id']!=9]; m=[q for q in o if q['type']=='minion' and q['id']!=5]
    chk('Duplicate on both adds one door and one minion', len(d)==1 and len(m)==1 and len(o)==4, [(q['type'],q['id']) for q in o])
    if len(d)==1 and len(m)==1:
        d,m=d[0],m[0]; D,M=J['objects']
        chk('both stand %d over in X and Z'%MANY, all(abs(a['x']-A['x']-MANY)<1e-6 and abs(a['z']-A['z']-MANY)<1e-6 for a,A in ((d,D),(m,M))), ((d['x'],d['z']),(m['x'],m['z'])))
        chk('the new door links to the new minion', d.get('links')==[m['id']], d.get('links'))
        chk('the old door still links to the old minion', [q for q in o if q['id']==9][0].get('links')==[5])
    pg.click('#undo'); frames(pg)
    chk('one undo takes both away', ids()==[5,9], ids())
    chk('no page errors', not errs, errs[:3]); b.close(); done()
