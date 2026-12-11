# Push out: a mob standing exactly on her (same X and Z) pushes her out straight back along her heading, behind her, to its own radius
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
J = {'width': 9, 'pieces': [{'t': 'straight', 'len': 400}], 'objects': [{'type': 'minion', 'id': 1, 'x': 0, 'z': -60, 'idle': True}]}
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
NK = {'w': False, 's': False, 'a': False, 'd': False, 'jump': False}
for H in (0.7, 2.5, -1.9):
    pg.evaluate("window.__unhold && __unhold()"); pg.evaluate("j=>__sbStart(j)", J)
    until(pg, "()=>__ens().some(e=>e.act&&e.sbp)", 10000)
    pg.evaluate("a=>__fstep(1,1000/60,a)", NK)
    e = [q for q in pg.evaluate("__ens()") if q['act'] and q['sbp']][0]
    pg.evaluate("a=>{__put(a[0],a[1],a[2]);__st({speed:0,vy:0,heading:a[3],yaw:a[3],ballOn:false});}", [e['x'], e['fy'], e['z'], H])
    pg.evaluate("a=>__fstep(1,1000/60,a)", NK)
    d = pg.evaluate("()=>{var e=__en().filter(q=>q.act&&q.sbp)[0],s=__dbg();return [s.x-e.x,s.z-e.z,__state().heading]}")   # her heading as the frame left it (it turns toward the camera during the frame, before the mobs move)
    r = math.hypot(d[0], d[1]); bx, bz = math.sin(d[2]), math.cos(d[2])
    chk('heading set to %.1f: pushed out straight back along her heading (behind her)' % H, r > 0.5 and abs(d[0] / r - bx) < 0.02 and abs(d[1] / r - bz) < 0.02, (d, (round(bx, 3), round(bz, 3))))
chk_errors(g)
done(g)
