# Wind, part 3: a true Y (yAbs) lifts a wind's box off the ground (its bottom keeps the ground's shape, at that Y where the strip
# starts, like a ledge); without one it sits on the ground. Path Editor: choosing Tilt With the Ground in the inspector takes and saves
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import sys, os, json
from rig import *
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
def W(**k):
    w={'type':'wind','x':60,'z':0,'rot':0,'bend':0,'length':200,'width':40,'height':20,'strength':20,'topSpeed':30}; w.update(k); return w
def lay(*objs):
    o=[{'type':'start','id':1,'s':10,'u':0}]+[dict(x,id=i+10) for i,x in enumerate(objs)]
    return {'version':2,'width':9,'pieces':[{'len':600}],'objects':o}
g=Rig(w=640,h=400,draw=False); pg=g.pg
pg.evaluate("j=>__sbStart(j)", lay(W(), W(x=-80, yAbs=30), {'type':'hill','x':-80,'z':-100,'r':60,'h':20})); pg.wait_for_timeout(900)
X=pg.evaluate("__L3X()"); y0=pg.evaluate("__dbg().SB.y0")
gy=lambda x,z: pg.evaluate("a=>__gH(a[0],a[1])",[X+x,z])
wd=lambda x,y,z: pg.evaluate("a=>__wind(a[0],a[1],a[2])",[X+x,y,z])
chk('a wind with no Y blows just above the ground', wd(60,gy(60,-20)+2,-20))
b0=y0+30; lift=b0-gy(-80,0)
chk('a wind with a Y does not blow at the ground under it', not wd(-80,gy(-80,-20)+2,-20))
chk('it blows just above its Y where it starts', wd(-80,b0+2,-5))
chk('and up to its height above that, not past it', wd(-80,b0+19,-5) and not wd(-80,b0+22,-5))
zh=-100; bh=gy(-80,zh)+lift
chk('on the hill its bottom keeps the ground\'s shape (lifted %.1f)'%lift, gy(-80,zh)-gy(-80,0)>10 and wd(-80,bh+2,zh) and not wd(-80,bh-3,zh))
errs=[e for e in g.errs if 'flatShading' not in e and 'ERR_' not in e and 'GL Driver' not in e]; chk('no page errors', not errs, errs[:2])
g.close()

# Path Editor: pick Tilt With the Ground in the inspector
s=open('/home/claude/poly-runner/path-editor.html').read()
s=s.replace("  function w2s(x, z) {","  window.__sel = function (i) { setSelList([S.objs[i]]); renderInsp(); draw(); };\n  function w2s(x, z) {",1)
open('/tmp/polyrun-work/pe_w3.html','w').write(s)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':900}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:200])); pg.route('**/fonts.*/**', lambda r: r.abort())
    pg.goto('file:///tmp/polyrun-work/pe_w3.html'); pg.wait_for_timeout(1200)
    pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}",json.dumps(lay(W()))); pg.wait_for_timeout(300)
    pg.evaluate("__sel(1)"); pg.wait_for_timeout(300)
    pg.select_option('#insp select[data-ok="wtg"]','ground'); pg.wait_for_timeout(300)
    v=pg.evaluate("document.querySelector('#insp select[data-ok=\"wtg\"]').value")
    chk('choosing Tilt With the Ground stays chosen', v=='ground', v)
    o=[x for x in json.loads(pg.evaluate("document.getElementById('json').value"))['objects'] if x['type']=='wind']
    chk('and is saved', o and o[0].get('tiltWithGround') is True, o)
    pg.select_option('#insp select[data-ok="wtg"]','flat'); pg.wait_for_timeout(300)
    o=[x for x in json.loads(pg.evaluate("document.getElementById('json').value"))['objects'] if x['type']=='wind']
    chk('choosing Flat again takes it off', o and 'tiltWithGround' not in o[0], o)
    chk('no editor errors', not errs, errs[:2])
    b.close()
print('ALL PASS' if ok else 'SOME FAILED')
