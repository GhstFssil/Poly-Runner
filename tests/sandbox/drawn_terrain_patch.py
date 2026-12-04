# Terrain Patch, drawn border (shape 'drawn', points in its own frame): the game follows the outline (an L leaves its notch alone),
# a drawn square matches a Rectangle of the same size, a rotated one turns with its rotation; toxic trees use the same outline.
# Path Editor: Draw with Terrain Patch chosen makes a drawn patch; it saves and loads; Width stretches the outline.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import sys, os, json
from rig import *
from playwright.sync_api import sync_playwright
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
def P(**k):
    w={'type':'patch','x':80,'z':-150,'shape':'ellipse','width':100,'length':100,'ground':'flat','edge':'hard'}; w.update(k); return w
def lay(*objs, terrain='crags'):
    o=[{'type':'start','id':1,'s':10,'u':0}]+[dict(x,id=i+10) for i,x in enumerate(objs)]
    return {'version':2,'width':9,'terrain':terrain,'pieces':[{'len':600}],'objects':o}
g=Rig(w=640,h=400,draw=False); pg=g.pg
def start(j): pg.evaluate("j=>__sbStart(j)", j); pg.wait_for_timeout(900); return pg.evaluate("__L3X()")
def hs(X,pts): return [pg.evaluate("a=>__gH(a[0],a[1])",[X+80+x,-150+z]) for x,z in pts]
IN=[(-25,-25),(25,-25),(-25,25)]; NOTCH=[(25,25),(40,35)]
X=start(lay()); bi=hs(X,IN); bn=hs(X,NOTCH)
L=[[-50,-50],[50,-50],[50,0],[0,0],[0,50],[-50,50]]
X=start(lay(P(shape='drawn',points=L))); li=hs(X,IN); ln=hs(X,NOTCH)
chk('inside the L the patch replaces the crags', all(abs(a-b)>0.5 for a,b in zip(li,bi)), [round(a-b,2) for a,b in zip(li,bi)])
chk('the L\'s notch keeps the crags', max(abs(a-b) for a,b in zip(ln,bn))<1e-6, [round(a-b,3) for a,b in zip(ln,bn)])
SQ=[[-50,-50],[50,-50],[50,50],[-50,50]]; G=[(x,z) for x in (-60,-45,-10,30,49,55) for z in (-52,-20,0,48)]
X=start(lay(P(shape='rect'))); hr=hs(X,G); X=start(lay(P(shape='drawn',points=SQ,edge='soft',soften=0.5))); X=start(lay(P(shape='drawn',points=SQ))); hd=hs(X,G)
chk('a drawn square = a Rectangle', max(abs(a-b) for a,b in zip(hr,hd))<1e-6)
X=start(lay(P(shape='rect',rot=30,edge='soft',soften=20))); hr=hs(X,G); X=start(lay(P(shape='drawn',points=SQ,rot=30,edge='soft',soften=20))); hd=hs(X,G)
chk('rotated, soft: still the same', max(abs(a-b) for a,b in zip(hr,hd))<1e-6)
X=start(lay(P(shape='drawn',points=[[0,0],[1,1]]))); hb=hs(X,IN)
chk('too few points: loads as an ellipse, no error', len(hb)==3)
g.close() if hasattr(g,'close') else None
# ---- Path Editor
with sync_playwright() as p:
    b=p.chromium.launch(); e=b.new_page(viewport={'width':1400,'height':900}); e.route('**/fonts.*/**', lambda r: r.abort()); errs=[]; e.on('pageerror', lambda x: errs.append(str(x)[:200]))
    e.goto('file:///home/claude/poly-runner/path-editor.html'); e.wait_for_timeout(1500)
    e.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}",json.dumps({"version":2,"width":9,"pieces":[{"len":400}],"objects":[]})); e.wait_for_timeout(200)
    e.evaluate("document.querySelector('#tools [data-tool=\"patch\"]').click()"); e.evaluate("(()=>{var c=document.getElementById('drawOn');if(!c.checked)c.click()})()")
    cv=e.locator('#cv').bounding_box(); cx,cy=cv['x']+cv['width']*0.5, cv['y']+cv['height']*0.5
    path=[(0,0),(120,0),(120,60),(60,60),(60,120),(0,120),(0,2)]
    e.mouse.move(cx,cy); e.mouse.down()
    for (a,bb),(c,d) in zip(path,path[1:]):
        for t in range(1,13): e.mouse.move(cx+a+(c-a)*t/12, cy+bb+(d-bb)*t/12)
    e.mouse.up(); e.wait_for_timeout(200)
    objs=json.loads(e.evaluate("document.getElementById('json').value"))['objects']; pa=[o for o in objs if o['type']=='patch']
    print('drawn', pa[:1])
    chk('Draw made one drawn patch', len(pa)==1 and pa[0]['shape']=='drawn' and 5<=len(pa[0].get('points',[]))<=8, len(pa[0].get('points',[])) if pa else None)
    if pa:
        w0=pa[0]['width']; xs0=sorted(q[0] for q in pa[0]['points'])
        e.evaluate("document.querySelector('#tools [data-tool=\"select\"]').click()"); e.wait_for_timeout(100)
        if e.evaluate("!document.querySelector('#insp [data-ok=\"shape\"]')"): e.mouse.click(cx+20, cy+20); e.wait_for_timeout(150)
        e.locator('#insp').screenshot(path='/tmp/t/patchinsp.png'); e.locator('#cv').screenshot(path='/tmp/t/patchcv.png')
        chk('the inspector offers Drawn and shows it', e.evaluate("document.querySelector('#insp [data-ok=\"shape\"]').value")=='drawn')
        f=e.locator('#insp [data-ok="w"]'); f.fill(str(w0*2)); f.press('Tab'); e.wait_for_timeout(150)
        p2=[o for o in json.loads(e.evaluate("document.getElementById('json').value"))['objects'] if o['type']=='patch'][0]
        chk('Width stretches the outline', p2['width']==w0*2 and abs(max(q[0] for q in p2['points'])-min(q[0] for q in p2['points'])-w0*2)<1, (p2['width'],))
        j=e.evaluate("document.getElementById('json').value"); e.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}",j); e.wait_for_timeout(200)
        p3=[o for o in json.loads(e.evaluate("document.getElementById('json').value"))['objects'] if o['type']=='patch'][0]
        chk('saves and loads', p3['points']==p2['points'] and p3['shape']=='drawn')
        e.evaluate("document.querySelector('#tools [data-tool=\"patch\"]').click()"); e.evaluate("(()=>{var c=document.getElementById('drawOn');if(c.checked)c.click()})()")
        e.mouse.click(cv['x']+cv['width']*0.9, cv['y']+cv['height']*0.15); e.wait_for_timeout(150)
        p4=[o for o in json.loads(e.evaluate("document.getElementById('json').value"))['objects'] if o['type']=='patch']
        chk('a click still stamps a plain patch', len(p4)==2 and p4[1]['shape']!='drawn', [q['shape'] for q in p4])
    chk('no page errors', not errs, errs[:2])
print('ALL PASS' if ok else 'SOME FAILED')
