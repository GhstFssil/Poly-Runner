# Stick: on a loop she stays on while speed squared over the radius beats gravity; coasting in too slowly she falls off near the top, fast enough she goes all the way round and out
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
R = 40; L0 = 300
LEVEL = {'version': 2, 'width': 9, 'terrain': '', 'pieces': [{'len': L0}, {'p3': 1, 'len': round(2 * math.pi * R, 2), 'pt0': 0, 'pitch': 360, 'sw': 12}, {'len': 400}],
         'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0}]}
pg.evaluate("j=>__sbStart(j)", LEVEL); ticks(pg, 1.2)
pg.evaluate("document.getElementById('dvinvBtn').click()")
X = pg.evaluate("__L3X()"); H0 = pg.evaluate("__state()")['heading']
NK = {'w': False, 's': False, 'a': False, 'd': False, 'jump': False}
def run(zips, w=False, n=420):
    pg.evaluate("window.__unhold && __unhold()"); pg.evaluate("j=>__sbStart(j)", LEVEL); ticks(pg, 1.2); pg.evaluate("document.getElementById('dvinvBtn').click()")   # a fresh start each run (a fall can leave her face down)
    pg.evaluate("a=>{__st({speed:0});__vy(0);__fstep(1,1000/60,a)}", NK)
    y = pg.evaluate("a=>__gH(a[0],a[1])", [X, -(L0 - 60)])
    pg.evaluate("a=>{__put(a[0],a[1],a[2]);__setHd(a[3]);__yaw(a[3]);__st({speed:a[4],ballOn:false,segs:100});}", [X, y, -(L0 - 60), H0, zips * 2])
    kk = dict(NK); kk['w'] = w; on = 0; top = -1e9; low = 1e9; out = False
    for i in range(0, n, 3):
        pg.evaluate("a=>__fstep(a[0],1000/60,a[1])", [3, kk]); kk = None
        d = pg.evaluate("()=>{var s=__sr(),d=__dbg();return [s.on,d.y,d.x,d.z,s.stick]}")
        if d[0]: on += 1; top = max(top, d[1]); low = min(low, d[4])
        if d[2] - X > 10 and d[3] < -(L0 + 20) and d[1] < 1 and not d[0]: out = True
    return on, top, low, out
on, top, low, out = run(30)
chk('coasting in at 30 Zips (Stay-On is about 44.7): she rides up but falls off before the top', on > 0 and top < 2 * R - 2 and not out, (on, round(top, 1), round(low, 2), out))
on, top, low, out = run(60)
chk('coasting in at 60 Zips: all the way round, Stick never under 0, out on the far side', top > 2 * R - 1 and low >= 0 and out, (on, round(top, 1), round(low, 2), out))
chk_errors(g)
done(g)
