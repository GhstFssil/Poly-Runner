# Velocity Parts, wind: what the wind adds or takes from her speed is a push, both ways (a headwind no longer comes off her drive)
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
from phys import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
LEVEL = {'version': 2, 'width': 9, 'terrain': 'grass', 'pieces': [{'len': 800}], 'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0},
         {'type': 'wind', 'id': 3, 'x': 60, 'z': 0, 'rot': 0, 'bend': 0, 'length': 300, 'width': 40, 'height': 20, 'strength': 4, 'topSpeed': 30},
         {'type': 'wind', 'id': 4, 'x': -60, 'z': 0, 'rot': 180, 'bend': 0, 'length': 300, 'width': 40, 'height': 20, 'strength': 4, 'topSpeed': 30}]}
T = Phys(pg, LEVEL); X, P0, H0 = T.X, T.P0, T.H0; place, run, cfg = T.place, T.run, T.cfg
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
