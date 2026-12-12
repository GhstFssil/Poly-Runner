# Uphill Floor: a character stat now (was a built-in dial): running uphill never drops her below it
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
LEVEL = {'version': 2, 'width': 9, 'terrain': 'grass', 'pieces': [{'len': 800}], 'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0},
         {'type': 'hill', 'id': 2, 'x': 300, 'z': -300, 'radius': 150, 'height': 70}]}
pg.evaluate("j=>__sbStart(j)", LEVEL); ticks(pg, 1.2)
pg.evaluate("document.getElementById('dvinvBtn').click()")
X = pg.evaluate("__L3X()"); st = pg.evaluate("__state()"); P0 = [st['x'], st['z']]; H0 = st['heading']
NOKEYS = {'w': False, 's': False, 'a': False, 'd': False, 'jump': False}
def place(x, z, dy=0, speed=0, h=H0, air=False):
    pg.evaluate("a=>{__st({speed:0});__vy(0);__fstep(1,1000/60,a)}", NOKEYS)   # stand still one frame first, so the parts start from nothing
    y = pg.evaluate("a=>__gH(a[0],a[1])", [x, z]) + dy
    pg.evaluate("a=>{__put(a[0],a[1],a[2]);__setHd(a[3]);__yaw(a[3]);__st({speed:a[4],ballOn:false,segs:100});if(a[5])__vy(0);}", [x, y, z, h, speed, air])
def run(n, **k):
    kk = dict(NOKEYS); kk.update(k); bad = 0; L = None
    for i in range(0, n, 5):
        pg.evaluate("a=>__fstep(a[0],1000/60,a[1])", [5, kk]); kk = None
        L = pg.evaluate("__physDials.live()")
        if abs(L['vDrive'] + L['vGrav'] + L['vPush'] - L['speed']) > 1e-3 or abs(L['vyGrav'] + L['vyPush'] - L['vy']) > 1e-3: bad += 1
    return L, bad
def cfg(k, v): pg.evaluate("a=>__cfgSet(a[0],a[1])", [k, v])
import math
C = [X + 300, -300]
chk('the stat is a stat dial at 30 Zips, not a built-in dial', pg.evaluate("()=>{var r=__physDials.rows.find(r=>r.k==='stat.minUp');return !!r&&!r.set&&r.v()===30&&!__physDials.rows.find(r=>r.k==='phys.minUp')}"))
cfg('stat.accelT', 20)                                       # a weak drive, so the slope's pull beats it
cfg('stat.minUp', 0); place(C[0], C[1] + 110, speed=82, h=0); L0, b0 = run(30, w=True)
chk('floor 0: the hill slows her below 41 Zips', b0 == 0 and L0['speed'] < 40.5, L0)
cfg('stat.minUp', 40); place(C[0], C[1] + 110, speed=82, h=0); L, b = run(30, w=True)
chk('floor 40: she holds 40 Zips uphill (turn scrub after the floor can take a sliver), gravity\'s part held back', b == 0 and L['speed'] > 39.9 and L['lim'] == 'Uphill Floor', L)
cfg('stat.minUp', 30); cfg('stat.accelT', 7); pg.evaluate("__unhold()")
chk_errors(g); done(g)
