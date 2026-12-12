# Uphill Floor: a character stat now (was a built-in dial): running uphill never drops her below it
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
from phys import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
LEVEL = {'version': 2, 'width': 9, 'terrain': 'grass', 'pieces': [{'len': 800}], 'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0},
         {'type': 'hill', 'id': 2, 'x': 300, 'z': -300, 'radius': 150, 'height': 70}]}
T = Phys(pg, LEVEL); X, P0, H0 = T.X, T.P0, T.H0; place, run, cfg = T.place, T.run, T.cfg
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
