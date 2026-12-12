# Velocity Parts, wind: what the wind adds or takes from her speed is a push, both ways (a headwind no longer comes off her drive)
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
LEVEL = {'version': 2, 'width': 9, 'terrain': 'grass', 'pieces': [{'len': 800}], 'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0},
         {'type': 'wind', 'id': 3, 'x': 60, 'z': 0, 'rot': 0, 'bend': 0, 'length': 300, 'width': 40, 'height': 20, 'strength': 4, 'topSpeed': 30},
         {'type': 'wind', 'id': 4, 'x': -60, 'z': 0, 'rot': 180, 'bend': 0, 'length': 300, 'width': 40, 'height': 20, 'strength': 4, 'topSpeed': 30}]}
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
def wind(x, z): return pg.evaluate("a=>__wind(a[0],a[1]+1,a[2])", [x, pg.evaluate("a=>__gH(a[0],a[1])", [x, z]), z])
H, T = [X - 60, 0], [X + 60, 0]                               # she faces -z (heading 0): the wind at -60 blows +z (a headwind), the one at +60 blows -z (a tailwind)
wh, wt = wind(*H), wind(*T)
chk('a headwind and a tailwind for heading 0', wh and wt and wh['dz'] > 0.9 and wt['dz'] < -0.9, (wh, wt))
place(*H, h=0); L, b = run(60, w=True)
chk('running into a headwind: her drive keeps what it gave, the wind is a negative push', b == 0 and L['vPush'] < -1 and L['vDrive'] > L['speed'] + 1, L)
place(*T, h=0); L, b = run(30)
chk('standing in a tailwind: no drive, the wind is a push', b == 0 and L['speed'] > 1 and L['vDrive'] == 0 and L['vPush'] > 1, L)
pg.evaluate("__unhold()")
chk_errors(g); done(g)
