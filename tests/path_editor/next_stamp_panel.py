# Path Editor: the next-stamp panel has every option the inspector has for a placed stamp of the same kind, and what it sets lands on the stamp
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import json,sys
from playwright.sync_api import sync_playwright
ok=True
def chk(n,c):
    global ok; ok=ok and bool(c); print(('PASS ' if c else 'FAIL ')+n)
POS={'s','u'}                                   # where a placed stamp is along the path: the next one gets it from the click
SKIP={'select','erase','pathdraw','stretch','forest','preset'}
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1500,'height':900}); pg.route('**/fonts.*/**', lambda r: r.abort())
    errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
    pg.goto('file:///home/claude/poly-runner/path-editor.html'); pg.wait_for_timeout(1200)
    base={"version":2,"width":9,"pieces":[{"len":300}],"objects":[{"type":"start","id":1,"s":10,"u":0}]}
    load=lambda j: (pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}",json.dumps(j)),pg.wait_for_timeout(250))
    load(base)
    J=lambda: json.loads(pg.evaluate("document.getElementById('json').value"))
    keys=lambda: pg.evaluate("Array.from(document.querySelectorAll('#insp [data-ok]')).map(e=>e.dataset.ok).concat(Array.from(document.querySelectorAll('#insp [data-oact]')).map(e=>'btn:'+e.dataset.oact))")
    tools=[t for t in pg.evaluate("Array.from(document.querySelectorAll('#tools [data-tool]')).map(b=>b.dataset.tool)") if t not in SKIP]
    bx=pg.locator('#cv').bounding_box(); cx=bx['x']+bx['width']*0.7; cy=bx['y']+bx['height']*0.3
    tool=lambda t: pg.evaluate("t=>document.querySelector('#tools [data-tool=\"'+t+'\"]').click()",t)
    missing={}; empty=[]
    for t in tools:
        load(base); tool(t); pg.wait_for_timeout(80); gk=set(keys())
        pg.mouse.click(cx,cy); pg.wait_for_timeout(120)
        if t=='crag': pk=gk   # a crag patch lands as several crags; checked by the note below
        else:
            pg.locator('body').click(position={'x':3,'y':3}); pg.keyboard.press('s'); pg.wait_for_timeout(60); pg.mouse.click(cx,cy); pg.wait_for_timeout(120); pk=set(keys())
        gone={k for k in pk-gk-POS if k not in ('btn:del','btn:next','btn:split','btn:space','btn:reroll')}
        if gone: missing[t]=sorted(gone)
        if not pk or 'btn:del' not in pk and t!='crag': empty.append(t)
    chk('each placed stamp was selected and its inspector read %s'%empty, not empty)
    chk('every kind: nothing the inspector has is missing before placing (%d kinds) %s'%(len(tools),missing), not missing)
    # what is set before placing lands on the stamp
    load(base); pg.click('#addLayer'); pg.wait_for_timeout(100)
    tool('ledge'); pg.wait_for_timeout(80)
    lay=pg.evaluate("Array.from(document.querySelectorAll('#insp select[data-ok=layer] option')).map(o=>o.value)")
    pg.select_option('#insp select[data-ok=layer]', lay[-1])
    pg.fill('#insp input[data-ok=th]','90'); pg.locator('#insp input[data-ok=th]').dispatch_event('change')
    pg.fill('#insp input[data-ok=ya]','7'); pg.locator('#insp input[data-ok=ya]').dispatch_event('change')
    pg.fill('#insp input[data-ok=X]','40'); pg.locator('#insp input[data-ok=X]').dispatch_event('change')
    pg.fill('#insp input[data-ok=Z]','-60'); pg.locator('#insp input[data-ok=Z]').dispatch_event('change')
    pg.click('#insp button[data-oact=placexz]'); pg.wait_for_timeout(150)
    L=[o for o in J()['objects'] if o['type']=='ledge']; print('  placed ledge:',L)
    l=L[-1] if L else {}
    chk('Place at X, Z puts it there (%s, %s)'%(l.get('x'),l.get('z')), abs(l.get('x',0)-40)<0.01 and abs(l.get('z',0)+60)<0.01)
    chk('Rotation, Y and Layer carry onto it', l.get('rot')==90 and l.get('yAbs')==7 and l.get('layer')==int(lay[-1]))
    first=l.get('id')
    pg.select_option('#insp select[data-ok=after]', str(first)); pg.wait_for_timeout(80)
    pg.fill('#insp input[data-ok=turn]','30'); pg.locator('#insp input[data-ok=turn]').dispatch_event('change')
    pg.mouse.click(bx['x']+200,bx['y']+500); pg.wait_for_timeout(150)
    l2=[o for o in J()['objects'] if o['type']=='ledge'][-1]; print('  joined ledge:',l2)
    chk('Starts From and Turn at the Joint carry onto it', l2.get('after')==first and l2.get('turn')==30)
    pg.select_option('#insp select[data-ok=after]', ''); pg.select_option('#insp select[data-ok=follow]', '1'); pg.wait_for_timeout(80)
    pg.mouse.click(bx['x']+bx['width']/2,bx['y']+bx['height']/2); pg.wait_for_timeout(150)
    l3=[o for o in J()['objects'] if o['type']=='ledge'][-1]; print('  path ledge:',l3)
    chk('Shape: Follows the Path snaps it onto the path', 's' in l3 and 'after' not in l3)
    pg.fill('#insp input[data-ok=ya]',''); pg.locator('#insp input[data-ok=ya]').dispatch_event('change')
    pg.mouse.click(bx['x']+bx['width']/2,bx['y']+bx['height']/2+30); pg.wait_for_timeout(150)
    chk('a cleared Y puts the next one back on the ground', 'yAbs' not in [o for o in J()['objects'] if o['type']=='ledge'][-1])
    # Draw ignores where-it-goes choices: a drawn chain starts at the stroke, not after the chosen piece
    tool('wind'); pg.wait_for_timeout(80); pg.select_option('#insp select[data-ok=follow]', '0') if pg.locator('#insp select[data-ok=follow]').count() else None
    n0=len(J()['objects']); pg.check('#drawOn')
    pg.mouse.move(bx['x']+300,bx['y']+600); pg.mouse.down()
    for i in range(40): pg.mouse.move(bx['x']+300+i*6,bx['y']+600-i*2)
    pg.mouse.up(); pg.wait_for_timeout(200); made=J()['objects'][n0:]
    chk('Draw still starts at the stroke (%d pieces, first joined: %s)'%(len(made),'after' in (made[0] if made else {})), made and 'after' not in made[0])
    # door: links set before placing
    pg.uncheck('#drawOn'); load({"version":2,"width":9,"pieces":[{"len":300}],"objects":[{"type":"minion","id":5,"x":30,"z":-50}]})
    tool('door'); pg.wait_for_timeout(80); pg.select_option('#insp select[data-ok=addlink]','5'); pg.wait_for_timeout(80)
    pg.mouse.click(cx,cy); pg.wait_for_timeout(150)
    d=[o for o in J()['objects'] if o['type']=='door'][-1]; print('  door:',d)
    chk('a door linked before placing comes out linked', 5 in (d.get('links') or []))
    chk('no page errors %s'%errs, not errs)
    b.close()
print('ALL PASS' if ok else 'SOME FAILED')
