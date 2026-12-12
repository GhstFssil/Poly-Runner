# Overspeed Drag: its own stat for how fast she bleeds back to top speed when past it while driving; -1 keeps her Friction
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
LEVEL = {'version': 2, 'width': 9, 'terrain': 'grass', 'pieces': [{'len': 800}], 'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0}]}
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
F = pg.evaluate("__physDials.rows.find(r=>r.k==='stat.fric').v()")   # her Friction (Molly's own, not the default)
place(*P0, speed=200); L, b = run(60, w=True)
chk('-1 (default): past top she bleeds at her Friction (1 s)', b == 0 and abs(L['speed'] - (100 - F)) < 0.3 and L['lim'] == 'Past Top Speed', L)
cfg('stat.overDrag', 30); place(*P0, speed=200); L, b = run(30, w=True)
chk('30: 100 -> 85 Zips in 0.5 s', b == 0 and abs(L['speed'] - 85) < 0.3, L)
L, b = run(60, w=True)
chk('and no lower than top speed', b == 0 and abs(L['speed'] - 80) < 1e-6 and L['lim'] == 'Top Speed', L)
place(*P0, speed=200); L, b = run(30)
chk('coasting (no W) is still Friction (0.5 s)', b == 0 and abs(L['speed'] - (100 - F / 2)) < 0.3, L)
cfg('stat.overDrag', -1); pg.evaluate("__unhold()")
chk_errors(g); done(g)
