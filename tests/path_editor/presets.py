# Presets: Save Selection keeps the stamps as a preset; Stamp lays a copy centred where the map is clicked, the same distance apart, links joined to the copies, one undo step; it is still there after a reload, on another layout, and ✕ deletes it
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import json
from playwright.sync_api import sync_playwright
# a door linked to a minion, both free (x, z) and well off the path, which runs north from 0, 0
J={"version":2,"width":9,"pieces":[{"len":300}],"objects":[
 {"type":"door","id":9,"x":200,"z":-50,"width":12,"height":10,"mode":"closed","links":[5]},
 {"type":"minion","id":5,"x":230,"z":-60,"idle":True}]}
OFF=(30,-10)    # the minion's place from the door's in J
TOL=1.0         # the cursor readout is rounded; a copy within 1 unit of where it should be is in the right place
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':900}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:200])); pg.route('**/fonts.*/**',lambda r:r.abort())
    pg.goto(PE_URL); pe_ready(pg)
    def load(j): pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}",json.dumps(j)); frames(pg)
    out=lambda: json.loads(pg.evaluate("document.getElementById('json').value"))['objects']
    stored=lambda: json.loads(pg.evaluate("localStorage.getItem('polyrunner-pe-presets')||'[]'"))
    bx=pg.locator('#cv').bounding_box(); cx=bx['x']+bx['width']/2; cy=bx['y']+bx['height']/2
    def world(sx,sy):
        pg.mouse.move(sx,sy); t=pg.evaluate("document.getElementById('coord').textContent").split()
        return float(t[1]),float(t[3])
    def stamp_at(sx,sy):
        pg.click('#presets button[data-pact="arm"]'); frames(pg)
        w=world(sx,sy); pg.mouse.click(sx,sy); frames(pg); return w
    def pair(objs, skip):   # the door and minion that are not in skip (the ones that were there before)
        d=[o for o in objs if o['type']=='door' and o['id'] not in skip]; m=[o for o in objs if o['type']=='minion' and o['id'] not in skip]
        return (d[0] if len(d)==1 else None),(m[0] if len(m)==1 else None)

    load(J)
    if pg.is_checked('#attach'): pg.uncheck('#attach')   # stamps stay free where they are laid
    pg.evaluate("document.activeElement.blur()")   # keys go to the map, not the checkbox
    pg.evaluate("document.querySelector('#tools [data-tool=\"select\"]').click()"); pg.mouse.move(cx,cy); pg.keyboard.press('Control+a'); frames(pg)
    pg.fill('#prName','Pair'); pg.click('#prSave'); frames(pg)
    s=stored()
    chk('Save Selection stores one preset named Pair with 2 stamps', len(s)==1 and s[0]['name']=='Pair' and len(s[0]['items'])==2, [(q['name'],len(q['items'])) for q in s])
    chk('the preset row shows its name and count', pg.input_value('#presets input')=='Pair' and pg.inner_text('#presets .stats').strip()=='2', pg.inner_text('#presets'))

    old={9,5}; w=stamp_at(cx-150,cy+100); o=out()
    d,m=pair(o,old)
    chk('Stamp lays one new door and one new minion (4 stamps in all)', len(o)==4 and d and m, [(q['type'],q['id']) for q in o])
    if d and m:
        chk('the copies are the same distance apart as the originals', abs(m['x']-d['x']-OFF[0])<1e-6 and abs(m['z']-d['z']-OFF[1])<1e-6, (m['x']-d['x'],m['z']-d['z']))
        mid=((d['x']+m['x'])/2,(d['z']+m['z'])/2)
        chk('their middle is where the map was clicked (within %g)'%TOL, abs(mid[0]-w[0])<=TOL and abs(mid[1]-w[1])<=TOL, (mid,w))
        chk('the new door links to the new minion, not the old one', d.get('links')==[m['id']], d.get('links'))
        chk('the door keeps its settings', all(d.get(k)==J['objects'][0][k] for k in ('width','height','mode')), {k:d.get(k) for k in ('width','height','mode')})
    orig=[q for q in o if q['id']==9]
    chk('the original door still links to the original minion', orig and orig[0].get('links')==[5], orig)
    pg.keyboard.press('Escape'); pg.mouse.move(cx,cy); pg.keyboard.press('Control+z'); frames(pg)
    chk('one undo takes the whole stamped copy away', sorted(q['id'] for q in out())==[5,9], [(q['type'],q['id']) for q in out()])

    # after a reload and on another layout (a door alone, no minion)
    pg.reload(); pe_ready(pg); frames(pg)
    chk('after a reload the preset is still listed', pg.locator('#presets input').count()==1 and pg.input_value('#presets input')=='Pair', pg.inner_text('#presets'))
    load({"version":2,"width":9,"pieces":[{"len":300}],"objects":[{"type":"door","id":3,"x":-100,"z":-40,"width":12,"height":10}]})
    if pg.is_checked('#attach'): pg.uncheck('#attach')
    pg.evaluate("document.activeElement.blur()")   # keys go to the map, not the checkbox
    stamp_at(cx+120,cy-80); o=out(); d,m=pair(o,{3})
    chk('on another layout it stamps the pair, linked to each other', len(o)==3 and d and m and d.get('links')==[m['id']], [(q['type'],q['id'],q.get('links')) for q in o])
    pg.keyboard.press('Escape')

    pg.click('#presets button[data-pact="del"]'); frames(pg)
    chk('✕ deletes the preset from the list and from storage', pg.locator('#presets [data-pi]').count()==0 and stored()==[], stored())
    chk('no page errors', not errs, errs[:3]); b.close(); done()
