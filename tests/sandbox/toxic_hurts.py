# Toxic hurts: standing on a Toxic Patch or a toxic ledge costs her hearts
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys,json

from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg
X=0
J={'width':9,'pieces':[{'t':'straight','len':400}],'objects':[
 {'type':'ledge','id':3,'x':-60,'z':-50,'heading':0,'bend':0,'length':30,'thickness':10,'height':5,'toxic':True},
 {'type':'toxic','id':7,'x':-200,'z':-60,'width':20,'length':20},
]}
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
def hurt(x,z,secs):
    pg.evaluate("j=>__sbStart(j)",J); until(pg, "()=>__dbg().playing", 15000); frames(pg)
    hp=[]; yy=pg.evaluate("([x,z])=>__gH(x,z)",[X+x,z]); t0=pg.evaluate("performance.now()")
    while pg.evaluate("performance.now()")-t0<secs*1000:
        pg.evaluate("([x,y,z])=>__put(x,y,z)",[X+x,yy,z]); until(pg, "h=>__dbg().hp!==h", 200, pg.evaluate("__dbg().hp")); hp.append(pg.evaluate("__dbg().hp"))
    return hp[::3]
a=hurt(-200,-60,4); chk('a Toxic Patch hurts her', min(a)<3, a)
b=hurt(-60,-65,4); chk('a toxic ledge hurts her', min(b)<3, b)
# at half a heart one toxic hit leaves her at 0, never below (read in the same call, before she is sent back)
HALF = "([x,z])=>{ __sbStart(%s); __setHp(0.5); __put(x, __gH(x,z), z); __sbTick(0.016); return __dbg().hp; }" % json.dumps(J)
for nm, x, z in [('Toxic Patch', X-200, -60), ('toxic ledge', X-60, -65)]:
    h = pg.evaluate(HALF, [x, z]); chk('half a heart on a %s: health reads 0, not -0.5' % nm, h == 0, h)
chk_errors(g); done(g)
