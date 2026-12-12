# Friction Fades on Slopes: on, her friction on the ground is x the cosine of the slope under her; off, the same on any slope
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
LEVEL = {'version': 2, 'width': 9, 'terrain': 'grass', 'pieces': [{'len': 800}], 'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0},
         {'type': 'hill', 'id': 2, 'x': 200, 'z': -200, 'radius': 60, 'height': 25}]}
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
C = [X + 200, -200]   # on the hill's east side, heading H0 (north, along the path): across the slope, so she stays on it (with the old heading hook every run kept her start heading, north)
F = pg.evaluate("__physDials.rows.find(r=>r.k==='stat.fric').v()")   # her Friction (Molly's own)
place(C[0] + 15, C[1], speed=20, h=H0); L, b = run(10)
chk('off: her full friction on the slope', b == 0 and L['grounded'] and L['slope'] > 5 and abs(L['fric'] - F) < 0.01, L)
cfg('stat.fadeFric', 1); place(C[0] + 15, C[1], speed=20, h=H0); L, b = run(10)
chk('on: friction x cos(slope)', b == 0 and L['slope'] > 5 and abs(L['fric'] - F * math.cos(math.radians(L['slope']))) < 0.05, L)
place(*P0, speed=20); L, b = run(10)
chk('on, flat ground: full friction', b == 0 and L['slope'] < 1 and abs(L['fric'] - F * math.cos(math.radians(L['slope']))) < 0.01, L)
cfg('stat.fadeFric', 0); pg.evaluate("__unhold()")
chk_errors(g); done(g)
