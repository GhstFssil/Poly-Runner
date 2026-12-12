# Overspeed Drag: its own stat for how fast she bleeds back to top speed when past it while driving; -1 keeps her Friction
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
from phys import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
LEVEL = {'version': 2, 'width': 9, 'terrain': 'grass', 'pieces': [{'len': 800}], 'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0}]}
T = Phys(pg, LEVEL); X, P0, H0 = T.X, T.P0, T.H0; place, run, cfg = T.place, T.run, T.cfg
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
