# Terrain Patch, Height With Others: Supersede (the default: its own ground replaces the level's) or Additive (heightMode 'additive':
# the ground keeps its shape, lifted by the patch's Y minus the ground at its centre; Bumpy Grass adds bumps, Toxic paints and hurts,
# kept over hills on it; Open Ocean adds its sea). Path Editor: the inspector choice takes, saves and loads
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import sys, os, json
from rig import *
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
def P(**k):
    w={'type':'patch','x':80,'z':-150,'shape':'ellipse','width':120,'length':120,'ground':'toxic','edge':'hard'}; w.update(k); return w
def lay(*objs, terrain='crags'):
    o=[{'type':'start','id':1,'s':10,'u':0}]+[dict(x,id=i+10) for i,x in enumerate(objs)]
    return {'version':2,'width':9,'terrain':terrain,'pieces':[{'len':600}],'objects':o}
g=Rig(w=640,h=400,draw=False); pg=g.pg
def start(j): pg.evaluate("j=>__sbStart(j)", j); pg.wait_for_timeout(900); return pg.evaluate("__L3X()")
PTS=[(80,-150),(60,-130),(100,-170),(95,-140),(65,-165)]
def hs(X): return [pg.evaluate("a=>__gH(a[0],a[1])",[X+x,z]) for x,z in PTS]
X=start(lay()); base=hs(X); y0=pg.evaluate("__dbg().SB.y0")
chk('the Crags ground is uneven here (%.1f..%.1f)'%(min(base),max(base)), max(base)-min(base)>1)

X=start(lay(P())); sup=hs(X)
chk('Supersede (the default) still replaces the crags', max(abs(a-b) for a,b in zip(sup,base))>1)
X=start(lay(P(heightMode='additive'))); add=hs(X)
chk('Additive toxic keeps the crags\' shape exactly', max(abs(a-b) for a,b in zip(add,base))<1e-6, [round(a-b,3) for a,b in zip(add,base)])
def hurts(x,z):
    pg.evaluate("a=>{__tp(a[0],a[1]);__st({speed:0,heading:0,yaw:0,vy:0});}",[X+x,z]); h0=pg.evaluate("__dbg().hp")
    for _ in range(25):
        pg.wait_for_timeout(100)
        if pg.evaluate("__dbg().hp")<h0: return True
    return False
chk('and it hurts to stand on', hurts(80,-150))
X=start(lay(P(heightMode='additive'), {'type':'hill','x':80,'z':-150,'r':40,'h':15}, terrain=''))
chk('it stays toxic on a hill placed over it', hurts(80,-150))
X=start(lay({'type':'hill','x':80,'z':-150,'r':40,'h':15}, terrain='')); hb=hs(X)
X=start(lay(P(heightMode='additive', ground='flat'), {'type':'hill','x':80,'z':-150,'r':40,'h':15}, terrain=''))
chk('Additive Flat Grass keeps the hill', max(abs(a-b) for a,b in zip(hs(X),hb))<1e-6)
X=start(lay(P(heightMode='additive', ground='grass'), {'type':'hill','x':80,'z':-150,'r':40,'h':15}, terrain='')); hg=hs(X)
chk('Additive Bumpy Grass adds bumps onto the hill (within 2)', 0<max(abs(a-b) for a,b in zip(hg,hb))<2.0, [round(a-b,2) for a,b in zip(hg,hb)])

X=start(lay(P(heightMode='additive', ground='flat', yAbs=40))); lif=hs(X); lift=y0+40-base[0]
chk('a Y lifts the whole overlay: its centre is at that Y', abs(lif[0]-(y0+40))<1e-3, (lif[0], y0+40))
chk('and the rest keeps the crags\' shape, lifted %.1f'%lift, max(abs(a-b-lift) for a,b in zip(lif,base))<1e-3)
X=start(lay(P(heightMode='additive', ground='ocean', yAbs=-20))); oc=hs(X); lift=y0-20-base[0]
chk('Additive Open Ocean with a low Y sinks the crags, keeping their shape', max(abs(a-b-lift) for a,b in zip(oc,base))<1e-3)
chk('and puts the sea over them', pg.evaluate("__dbg().SB.waterY")==-10)
errs=[e for e in g.errs if 'flatShading' not in e and 'ERR_' not in e and 'GL Driver' not in e]; chk('no page errors', not errs, errs[:2])
g.close()

s=open('/home/claude/poly-runner/path-editor.html').read()
s=s.replace("  function w2s(x, z) {","  window.__sel = function (i) { setSelList([S.objs[i]]); renderInsp(); draw(); };\n  function w2s(x, z) {",1)
open('/tmp/polyrun-work/pe_p1.html','w').write(s)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':900}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:200])); pg.route('**/fonts.*/**', lambda r: r.abort())
    pg.goto('file:///tmp/polyrun-work/pe_p1.html'); pg.wait_for_timeout(1200)
    pats=lambda: [x for x in json.loads(pg.evaluate("document.getElementById('json').value"))['objects'] if x['type']=='patch']
    pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}",json.dumps(lay(P(), P(x=-80, heightMode='additive')))); pg.wait_for_timeout(300)
    o=pats(); chk('Path Editor keeps Additive, and leaves Supersede unsaved', 'heightMode' not in o[0] and o[1].get('heightMode')=='additive', o)
    pg.evaluate("__sel(1)"); pg.wait_for_timeout(300)
    v=pg.evaluate("document.querySelector('#insp select[data-ok=\"hm\"]').value"); chk('the inspector shows Supersede by default', v=='sup', v)
    pg.select_option('#insp select[data-ok="hm"]','add'); pg.wait_for_timeout(300)
    chk('choosing Additive stays chosen and saves', pg.evaluate("document.querySelector('#insp select[data-ok=\"hm\"]').value")=='add' and pats()[0].get('heightMode')=='additive', pats()[0])
    pg.select_option('#insp select[data-ok="hm"]','sup'); pg.wait_for_timeout(300)
    chk('choosing Supersede again takes it off', 'heightMode' not in pats()[0], pats()[0])
    chk('no editor errors', not errs, errs[:2])
    b.close()
print('ALL PASS' if ok else 'SOME FAILED')
