# Friction Fades on Slopes: on, her friction on the ground is x the cosine of the slope under her; off, the same on any slope
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
from phys import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
LEVEL = {'version': 2, 'width': 9, 'terrain': 'grass', 'pieces': [{'len': 800}], 'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0},
         {'type': 'hill', 'id': 2, 'x': 200, 'z': -200, 'radius': 60, 'height': 25}]}
T = Phys(pg, LEVEL); X, P0, H0 = T.X, T.P0, T.H0; place, run, cfg = T.place, T.run, T.cfg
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
