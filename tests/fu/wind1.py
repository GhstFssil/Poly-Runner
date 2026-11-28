# Wind: a strip with no collision that pushes whoever is inside (Molly, Comet, every mob, idle ones too), up to its top speed along it.
# The box runs from the ground to its height; Along the Strip turns with its bends, Fixed is a compass direction; an upward push past
# gravity lifts her; a cycling wind rests in its Off seconds; faint streaks show near her. Path Editor round trip
import sys, os, json, math; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from righ import *
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
Z=2   # units per Zip
def W(**k):
    w={'type':'wind','x':60,'z':-50,'rot':0,'bend':0,'length':100,'width':20,'height':20,'strength':20,'topSpeed':30}; w.update(k); return w
def lay(*objs):
    o=[{'type':'start','id':1,'s':10,'u':0}]+[dict(x,id=i+10) for i,x in enumerate(objs)]
    return {'version':2,'width':9,'pieces':[{'len':600}],'objects':o}
g=Rig(w=640,h=400,draw=False); pg=g.pg
def start(j, wait=900): pg.evaluate("j=>__sbStart(j)", j); pg.wait_for_timeout(wait); return pg.evaluate("__L3X()")
X=start(lay(W(), W(x=-80, blowDir='fixed', blowAngle=90, strength=10), W(x=-160, bend=90, length=120), W(x=160, upAngle=90, strength=40, topSpeed=20)))
gy=lambda x,z: pg.evaluate("a=>__gH(a[0],a[1])",[X+x,z])
wd=lambda x,y,z: pg.evaluate("a=>__wind(a[0],a[1],a[2])",[X+x,y,z])
w=wd(60,gy(60,-100)+2,-100)
chk('inside: blows north along the strip, 20 Zips/s up to 30 Zips', w and abs(w['dx'])<1e-6 and abs(w['dz']+1)<1e-6 and abs(w['acc']-40)<1e-6 and abs(w['top']-60)<1e-6, w)
chk('outside it, beside it, above its height, past its end: nothing', wd(60,gy(60,-100)+2,-40) is None and wd(72,gy(72,-100)+2,-100) is None and wd(60,gy(60,-100)+21,-100) is None and wd(60,gy(60,-160)+2,-160) is None)
w=wd(-80,gy(-80,-100)+2,-100); chk('Fixed 90: blows east whatever the strip does', w and abs(w['dx']-1)<1e-6 and abs(w['dz'])<1e-6, w)
w=wd(-160,gy(-160,-50)+2,-50)
P=pg.evaluate("()=>{var e=null;for(var k in __dbg().SB.windH.m)__dbg().SB.windH.m[k].forEach(function(q){if(q.W===__dbg().SB.winds[2]&&(!e||q.th>e.th))e=q;});return [e.x,e.z]}")
w2=wd(P[0],gy(P[0],P[1])+2,P[1])
chk('Along the Strip turns with its bend: north at its start, east at its end (%s, %s)'%(w,w2), w and abs(w['dz']+1)<1e-3 and w2 and w2['dx']>0.99)
w=wd(160,gy(160,-100)+2,-100); chk('up 90: straight up', w and abs(w['dy']-1)<1e-6 and abs(w['dx'])<1e-6, w)

# the runner
def put(x,z,h=0,spd=0):
    pg.evaluate("a=>{__tp(a[0],a[1]);__st({speed:a[3],heading:a[2],yaw:a[2],vy:0});}",[X+x,z,h,spd]); pg.wait_for_timeout(50)
hd=lambda: pg.evaluate("__hd()")
put(60,-70,0,0); pg.wait_for_timeout(600); h=hd()
chk('standing in a tailwind she is blown along it (%.1f Zips, z %.1f)'%(h[2]/Z,h[8]), h[2]/Z>2 and h[8]<-70.3)
pg.evaluate("a=>{__tp(a[0],a[1]);__st({speed:0,heading:a[2],yaw:a[2],vy:0});}",[X-80,-80,0]); pg.evaluate("__st({speed:%f})"%(20*Z)); pg.wait_for_timeout(400); h=hd()
chk('running north through an east wind she drifts east (x %.1f, heading %.2f)'%(h[6]-(-80),h[0]), h[6]>-80+1)
pg.evaluate("a=>{__tp(a[0],a[1]);__st({speed:a[2],heading:0,yaw:0,vy:0});}",[X+60,-60,45*Z]); pg.wait_for_timeout(300); h=hd()
chk('past its top speed the wind adds nothing (45 -> %.1f Zips)'%(h[2]/Z), h[2]/Z<=45.01)
put(160,-60,0,0); pg.wait_for_timeout(900); h=hd()
chk('an upward push stronger than gravity lifts her off the ground (y %.1f above, grounded %s)'%(h[7]-gy(160,h[8]),h[5]), not h[5] and h[7]-gy(160,h[8])>1)

# a cycle
X=start(lay(W(blows='cycle',onTime=1,offTime=2,phase=0)))
T=lambda t: pg.evaluate("t=>{__dbg().SB.T=t}",t)
y0=gy(60,-100)+2
res=[]
for t in [0.2,0.9,1.2,2.8,3.3]:
    T(t); res.append(wd(60,y0,-100) is not None)
chk('a cycle: on for 1 s, off for 2 s, on again (%s)'%res, res==[True,True,False,False,True])

# mobs: an idle Minion, an idle Big Minion and an idle Gazer stood in the wind drift north; the same ones out of it stay
X=start(lay(W(x=60,z=-40,length=200,width=40,strength=10,topSpeed=8), {'type':'minion','x':60,'z':-120,'idle':True}, {'type':'bigminion','x':45,'z':-150,'idle':True}, {'type':'gazer','x':70,'z':-170,'mode':'idle'}, {'type':'minion','x':-60,'z':-120,'idle':True}), 600)
pg.evaluate("a=>{__tp(a[0],a[1]);}",[X-300,-400])
M="()=>__mobs().filter(e=>e.act&&!e.dead).map(e=>[+(e.x).toFixed(2),+(e.z).toFixed(2),!!e.big,!!e.gz])"
m0=pg.evaluate(M); pg.wait_for_timeout(1500); m1=pg.evaluate(M)
mv=[(round(b[1]-a[1],2),a[2],a[3],a[0]) for a,b in zip(m0,m1)]
inW=[d for d in mv if d[3]>0]; outW=[d for d in mv if d[3]<0]
chk('idle mobs in the wind are pushed north (%s)'%mv, len(inW)==3 and all(d[0]<-1 for d in inW))
chk('a mob out of the wind stays put', outW and all(abs(d[0])<1e-6 for d in outW), outW)
spd=pg.evaluate("()=>__mobs().filter(e=>e.act&&!e.dead&&e.x>0).map(e=>Math.hypot(e.pwx||0,e.pwz||0)/2)")
chk('never past the top speed (%s Zips)'%[round(v,2) for v in spd], all(v<=8.001 for v in spd))

# the streaks
pg.evaluate("a=>{__tp(a[0],a[1]);__st({speed:0,heading:0,yaw:0});}",[X+60,-100]); pg.wait_for_timeout(800)
n=pg.evaluate("__windFx()"); chk('faint streaks show near her in a wind (%s)'%n, n and n>3)
pg.evaluate("a=>{__tp(a[0],a[1]);}",[X-200,-100]); pg.wait_for_timeout(1800)
n=pg.evaluate("__windFx()"); chk('and none far from any wind (%s)'%n, n==0)
errs=[e for e in g.errs if 'flatShading' not in e and 'ERR_' not in e and 'GL Driver' not in e]; chk('no page errors', not errs, errs[:2])
g.close()

# Path Editor round trip
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(); pg.route('**/fonts.*/**', lambda r: r.abort())
    pg.goto('file:///home/claude/poly-runner/path-editor.html'); pg.wait_for_timeout(1200)
    j=lay(W(blowDir='fixed',blowAngle=45,upAngle=-10,blows='cycle',onTime=2,offTime=1.5,phase=0.5))
    pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}",json.dumps(j)); pg.wait_for_timeout(400)
    o=[x for x in json.loads(pg.evaluate("document.getElementById('json').value"))['objects'] if x['type']=='wind'][0]
    want=j['objects'][1]; chk('Path Editor keeps every Wind field', all(o.get(k)==want[k] for k in want if k not in('id',)), o)
    b.close()
print('ALL PASS' if ok else 'SOME FAILED')
