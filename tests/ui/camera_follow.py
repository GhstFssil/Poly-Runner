# Camera Follow: at the top of a loop the camera turns over with her (its up points down) with the dials at their defaults; with Pitch and Roll Follow at 0 it stays level with the world; off the surface it eases back upright
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
R = 40; L0 = 300
LEVEL = {'version': 2, 'width': 9, 'terrain': '', 'pieces': [{'len': L0}, {'p3': 1, 'len': round(2 * math.pi * R, 2), 'pt0': 0, 'pitch': 360, 'sw': 12}, {'len': 600}],
         'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0}]}
pg.evaluate("j=>__sbStart(j)", LEVEL); ticks(pg, 1.2)
pg.evaluate("document.getElementById('dvinvBtn').click()")
X = pg.evaluate("__L3X()"); H0 = pg.evaluate("__state()")['heading']
NK = {'w': False, 's': False, 'a': False, 'd': False, 'jump': False}
def to_top():
    pg.evaluate("window.__unhold && __unhold()"); pg.evaluate("j=>__sbStart(j)", LEVEL); ticks(pg, 1.2); pg.evaluate("document.getElementById('dvinvBtn').click()")   # a fresh start each run (a fall can leave her face down)
    pg.evaluate("a=>{__st({speed:0});__vy(0);__fstep(1,1000/60,a)}", NK)
    y = pg.evaluate("a=>__gH(a[0],a[1])", [X, -(L0 - 60)])
    pg.evaluate("a=>{__put(a[0],a[1],a[2]);__setHd(a[3]);__yaw(a[3]);__st({speed:a[4],ballOn:false,segs:100});}", [X, y, -(L0 - 60), H0, 140])
    kk = dict(NK); kk['w'] = True; best = None
    for i in range(240):
        pg.evaluate("a=>__fstep(a[0],1000/60,a[1])", [1, kk]); kk = None
        d = pg.evaluate("()=>[__dbg().y, __camUp(), __sr().on]")
        if d[2] and (best is None or d[0] > best[0]): best = d
        if best and d[0] < best[0] - 5: break
    return best
b = to_top()
chk('defaults: at the top of the loop the camera has turned over with her (its up points down; it eases, so it trails her a little)', b and b[0] > 2 * R - 2 and b[1][1] < -0.2, b)
pg.evaluate("()=>{__physDials.set('cam.pitchFollow',0);__physDials.set('cam.rollFollow',0)}")
b = to_top()
chk('Pitch and Roll Follow at 0: the camera stays level with the world', b and b[1][1] > 0.999, b)
pg.evaluate("()=>__physDials.reset()")
kk = dict(NK); kk['w'] = True
pg.evaluate("a=>__fstep(a[0],1000/60,a[1])", [400, kk])   # 400 frames run on, W held (frames are held, so one call is the same run as 400 one-frame calls)
u = pg.evaluate("__camUp()")
chk('off the surface the camera eases back upright', not pg.evaluate("__sr().on") and u[1] > 0.999, u)
chk_errors(g)
done(g)
