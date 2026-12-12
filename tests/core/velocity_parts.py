# Velocity Parts: her speed splits into drive, gravity and pushes (and vy into gravity and pushes) that always add up, each credited to what made it
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
LEVEL = {'version': 2, 'width': 9, 'terrain': 'grass', 'pieces': [{'len': 800}], 'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0},
         {'type': 'hill', 'id': 2, 'x': 200, 'z': -200, 'radius': 60, 'height': 25}]}
pg.evaluate("j=>__sbStart(j)", LEVEL); ticks(pg, 1.2)
pg.evaluate("document.getElementById('dvinvBtn').click()")
X = pg.evaluate("__L3X()"); st = pg.evaluate("__state()"); P0 = [st['x'], st['z']]; H0 = st['heading']
C = [X + 200, -200]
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
place(*P0); L, b = run(120, w=True)
chk('flat run from standing: the speed is all drive, and the parts add up every sample', b == 0 and abs(L['vDrive'] - L['speed']) < 1e-3 and abs(L['vGrav']) < 1e-3 and abs(L['vPush']) < 1e-3, L)
place(*P0, speed=200); L, b = run(60, w=True)
chk('set past top speed: a push, worn down by friction (no drive past top)', b == 0 and L['vPush'] > 0.9 * L['speed'] and L['vDrive'] < 1e-3, L)
place(C[0] + 15, C[1], speed=20, h=-3.14159265 / 2); L, b = run(90)
chk('downhill coast: gravity has a part, and it grows', b == 0 and L['vGrav'] > 5, L)
place(C[0] + 55, C[1], h=3.14159265 / 2); L, b = run(90, w=True)
chk('uphill run: gravity takes away (its part is below 0), drive gives', b == 0 and L['vGrav'] < 0 and L['vDrive'] > 0, L)
place(*P0, speed=40); L, b = run(10, w=True, jump=True)
chk('jump: in the air, vy is a push up less gravity so far', b == 0 and not L['grounded'] and L['vyPush'] > 0 and L['vyGrav'] < 0, L)
place(*P0, dy=300, air=True); L, b = run(180)
chk('long fall: all gravity, held at Terminal Velocity', b == 0 and abs(L['vyPush']) < 1e-3 and abs(L['vyGrav'] + pg.evaluate("__physDials.rows.find(r=>r.k==='stat.fall').v()")) < 1e-3, L)
pg.evaluate("__unhold()")
chk_errors(g); done(g)
