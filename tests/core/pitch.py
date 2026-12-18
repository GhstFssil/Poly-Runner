# Pitch: running on the ground her frame tilts nose up rising and nose down falling, level on flat ground and back to level in the air
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
from phys import *
import math
g = Rig(w=480, h=320, draw=False); pg = g.pg
LEVEL = {'version': 2, 'width': 9, 'terrain': 'grass', 'pieces': [{'len': 800}], 'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0},
         {'type': 'hill', 'id': 2, 'x': 300, 'z': -300, 'radius': 150, 'height': 70}]}
T = Phys(pg, LEVEL); X, P0 = T.X, T.P0; place, run = T.place, T.run
C = [X + 300, -300]
def nose(): return pg.evaluate("__bodyFwd()")[1]   # how far her forward axis points up (negative: down)
place(*P0, speed=60); L, b = run(60, w=True)
chk('flat ground: level', L['grounded'] and abs(nose()) < 0.03, round(nose(), 3))
place(C[0], C[1] + 90, speed=60, h=0); L, b = run(45, w=True)   # south of the summit, heading north: uphill
up = nose(); chk('uphill: nose up', L['grounded'] and L['vy'] >= 0 and up > 0.1, round(up, 3))
place(C[0], C[1] - 60, speed=20, h=0); L, b = run(75)   # north of the summit, heading north, coasting, long enough to land after the first hop off the brow: downhill
down = nose(); chk('downhill: nose down', L['grounded'] and down < -0.1, round(down, 3))
pg.evaluate("__vy(40)"); L, b = run(30)
chk('in the air: back toward level', not L['grounded'] and abs(nose()) < 0.05, (round(nose(), 3), L['grounded']))
pg.evaluate("__unhold()")
chk_errors(g); done(g)
