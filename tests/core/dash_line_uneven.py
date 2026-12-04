# Dash Line on uneven ground: each dot lies flat on the surface under it (a bank, a slope), and on a path that banks up into a wall
# (past 80 degrees) the line climbs onto the wall's face and runs along it
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import sys, os, math
from rig import *
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
g=Rig(w=320,h=200,draw=False); pg=g.pg
def start(j): pg.evaluate("j=>__sbStart(j)", j); pg.wait_for_timeout(1200); return pg.evaluate("__L3X()")
def charge(x, z, h=0):
    pg.evaluate("__keys({s:false,w:false})"); pg.wait_for_timeout(100)
    pg.evaluate("a=>{__tp(a[0],a[1]);__st({speed:0,heading:a[2],yaw:a[2],vy:0,segs:100,ballOn:true});}",[x,z,h]); pg.wait_for_timeout(300)
    pg.evaluate("__keys({s:true,w:false})"); pg.wait_for_timeout(800)
    return pg.evaluate("__dashDots()") if pg.evaluate("__dashLine()[0]") else None
def gnorm(x,z,e=0.35):
    gh=lambda a,b: pg.evaluate("p=>__gH(p[0],p[1])",[a,b])
    h0=gh(x,z); hx=(gh(x+e,z)-gh(x-e,z))/(2*e); hz=(gh(x,z+e)-gh(x,z-e))/(2*e); l=math.sqrt(1+hx*hx+hz*hz); return (-hx/l,1/l,-hz/l), h0
ang=lambda a,b: math.degrees(math.acos(max(-1,min(1,sum(p*q for p,q in zip(a,b))))))

# a bank of 30 degrees along the path
X=start({'version':2,'width':30,'pieces':[{'len':40},{'len':40,'roll':30},{'len':400,'roll':30}],'objects':[{'type':'start','id':1,'s':10,'u':0}]})
D=charge(X,-120)
chk('shown while charging on the bank', D)
if D:
    errs=[]; tilt=[]
    for d in D[:20]:
        n,h0=gnorm(d[0],d[2]); errs.append(ang(n,d[3:6])); tilt.append(math.degrees(math.acos(d[4])))
    chk('each dot faces the way the bank does (worst %.1f° off)'%max(errs), max(errs)<3)
    chk('and is tipped with it (%.0f°)'%(sum(tilt)/len(tilt)), abs(sum(tilt)/len(tilt)-30)<4)

# a hill: running at it, the dots tip back up its face
X=start({'version':2,'width':9,'pieces':[{'len':600}],'objects':[{'type':'start','id':1,'s':10,'u':0},{'type':'hill','id':2,'x':0,'z':-150,'r':60,'h':25}]})
D=charge(X-30,-60)
if D:
    on=[d for d in D if -140<d[2]<-100]; errs=[ang(gnorm(d[0],d[2])[0],d[3:6]) for d in on]
    chk('on a slope each dot lies on it (%d dots, worst %.1f° off, ny %.2f)'%(len(on),max(errs),min(d[4] for d in on)), on and max(errs)<3 and min(d[4] for d in on)<0.95)
else: chk('shown while charging before the hill', False)

# a path that banks up into a wall
X=start({'version':2,'width':30,'pieces':[{'len':100},{'len':60,'roll':88},{'len':300,'roll':88}],'objects':[{'type':'start','id':1,'s':10,'u':0}]})
D=charge(X,-30)
if D:
    wl=[d for d in D if d[2]<-175]
    fw=[pg.evaluate("p=>{var w=__wallAt(p[0],p[1],p[2]);return w}",[d[0],d[2],d[1]]) for d in wl]
    chk('on the wall part every dot faces out from its face (%d dots, ny %.2f..%.2f)'%(len(wl),min(d[4] for d in wl) if wl else 9,max(d[4] for d in wl) if wl else 9), wl and all(abs(d[4])<0.1 for d in wl))
    chk('and lies just off it (out %s)'%sorted(set(round(f,2) for f in fw if f is not None))[:4], fw and all(f is not None and abs(f-0.08)<0.03 for f in fw))
    chk('it runs the full 200 units along the path (to z %.1f)'%D[-1][2], abs(D[-1][2]-(-230))<2)
else: chk('shown while charging before the wall', False)
# flat ground beside the wall, running straight at its face: she would hit it, so the line stays on the ground
D=charge(X+40,-250,math.pi/2)
chk('running straight at a wall from flat ground the line stays on the ground', D and all(abs(d[4]-1)<1e-3 for d in D))
pg.evaluate("__keys({s:false})")
errs=[e for e in g.errs if 'flatShading' not in e and 'ERR_' not in e and 'GL Driver' not in e]; chk('no page errors', not errs, errs[:2])
g.close()
print('ALL PASS' if ok else 'SOME FAILED')
