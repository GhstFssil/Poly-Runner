# Slopes: the fall line turns her heading toward downhill while she runs across a slope; not on flat ground, not while S is held
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
from phys import *
import math
g = Rig(w=480, h=320, draw=False); pg = g.pg
LEVEL = {'version': 2, 'width': 9, 'terrain': 'grass', 'pieces': [{'len': 800}], 'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0},
         {'type': 'hill', 'id': 2, 'x': 200, 'z': -200, 'radius': 60, 'height': 25}]}
T = Phys(pg, LEVEL); X, P0 = T.X, T.P0; place, run = T.place, T.run
C = [X + 200, -200]
T.cfg('stat.gripZ', 0.5)                                  # almost no grip: otherwise her feet steer her straight back to the camera's way
def turn(x, z, **keys):
    """Heading north (0) at 10 Zips, 10 frames: how far east her heading swung (radians; negative is west)."""
    place(x, z, speed=20, h=0); L, bad = run(10, **keys)
    h = pg.evaluate("__state()")['heading']
    return -math.atan2(math.sin(h), math.cos(h)), L
e, L = turn(C[0] + 15, C[1]); chk('east side of a hill: she swings east, downhill', L['grounded'] and L['slope'] > 5 and e > 0.02, (round(e, 3), L['slope']))
w, L = turn(C[0] - 15, C[1]); chk('west side: she swings west, downhill', L['grounded'] and L['slope'] > 5 and w < -0.02, (round(w, 3), L['slope']))
f, L = turn(*P0); chk('flat ground: her heading holds', L['slope'] < 1 and abs(f) < 1e-3, round(f, 4))
s, L = turn(C[0] + 15, C[1], s=True); chk('S held on the slope: her heading holds', L['slope'] > 5 and abs(s) < 1e-3, round(s, 4))
T.cfg('stat.gripZ', 20); pg.evaluate("__unhold()")
chk_errors(g); done(g)
