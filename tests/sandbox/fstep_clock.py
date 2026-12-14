# Fixed-step clock: after __unhold() a second __fstep run carries the clock on (never back to an earlier time), so Surface Run, which waits a moment after she leaves a wall, catches her again in a second run on the same page
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
LEVEL = {'version': 2, 'width': 9, 'terrain': '', 'pieces': [{'len': 200}, {'len': 60, 'b0': 0, 'roll': 85}, {'len': 300, 'roll': 85}, {'len': 300, 'roll': 0}],
         'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0}]}
pg.evaluate("j=>__sbStart(j)", LEVEL); ticks(pg, 1.2)
pg.evaluate("document.getElementById('dvinvBtn').click()")
X = pg.evaluate("__L3X()"); H0 = pg.evaluate("__state()")['heading']
NK = {'w': False, 's': False, 'a': False, 'd': False, 'jump': False}
def run():
    pg.evaluate("window.__unhold && __unhold()"); pg.evaluate("j=>__sbStart(j)", LEVEL); ticks(pg, 1.2); pg.evaluate("document.getElementById('dvinvBtn').click()")
    pg.evaluate("a=>{__st({speed:0});__vy(0);__fstep(1,1000/60,a)}", NK)
    t0 = pg.evaluate("window.__fnow")
    y = pg.evaluate("a=>__gH(a[0],a[1])", [X, -230])
    pg.evaluate("a=>{__put(a[0],a[1],a[2]);__setHd(a[3]);__yaw(a[3]);__st({speed:a[4],ballOn:false,segs:100});}", [X, y, -230, H0, 120])
    kk = dict(NK, w=True); on = 0; left = False
    for i in range(150):
        pg.evaluate("a=>__fstep(a[0],1000/60,a[1])", [1, kk]); kk = None
        if pg.evaluate("__sr().on"): on += 1
        elif on: left = True; break
    return t0, on, left, pg.evaluate("[window.__fnow, __sr().cool]")
t1, on1, left1, end1 = run()
chk('first run: Surface Run catches her and she leaves the wall', on1 > 5 and left1, (on1, left1))
t2, on2, left2, end2 = run()
chk('second run: the clock carries on from the first run, never back', t2 > end1[0], (t2, end1))
chk('second run: Surface Run catches her again', on2 > 5, (on2, end1, t2))
chk_errors(g)
done(g)
