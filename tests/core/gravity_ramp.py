# Gravity Ramp: gravity's pull grows the longer it pulls (no limit) and starts over when gravity's part of her speed is back to 0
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
def ramp(p): pg.evaluate("p=>__physDials.set('phys.gramp',p)", p)
place(*P0, dy=400, air=True); L, b = run(60)
base = L['vyGrav']
ramp(50); place(*P0, dy=400, air=True); L, b = run(60)
chk('a 1 s fall at 50%/s: gravity gives 20 x (1 + 0.25) = 25 Zips, not 20', b == 0 and abs(base + 20) < 0.5 and abs(L['vyGrav'] + 25) < 0.5 and abs(L['rampA'] - 1.5) < 0.05, (base, L))
L, b = run(120)
chk('it keeps growing (3 s at 50%/s: x2.5) while Terminal Velocity holds gravity\'s part', b == 0 and abs(L['rampA'] - 2.5) < 0.05 and L['lim'] == 'Terminal Velocity', L)
place(*P0); L, b = run(5, jump=True)
chk('landing starts it over: a new jump begins at x1', b == 0 and not L['grounded'] and L['rampA'] < 1.1, L)
ramp(0); place(C[0] + 15, C[1], speed=20, h=-3.14159265 / 2); L0, b0 = run(90)
ramp(100); place(C[0] + 15, C[1], speed=20, h=-3.14159265 / 2); L, b = run(90)
chk('a downhill coast at 100%/s: gravity\'s part grows faster than with no ramp', b == 0 and b0 == 0 and L['rampG'] > 1.5 and L['vGrav'] > L0['vGrav'] + 2, (L0['vGrav'], L))
place(*P0); L, b = run(30)
chk('standing on flat ground: no ramp', b == 0 and L['rampG'] == 1, L)
ramp(0); pg.evaluate("__unhold()")
chk_errors(g); done(g)
