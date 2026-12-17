# Drift: A or D at 30 Zips or more shows her Drift crouch clip on that side; not below 30 Zips, and gone once the key is let go
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
from phys import *
import math
g = Rig(w=480, h=320, draw=False); pg = g.pg
LEVEL = {'version': 2, 'width': 9, 'terrain': 'grass', 'pieces': [{'len': 800}], 'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0}]}
T = Phys(pg, LEVEL); P0 = T.P0; place, run = T.place, T.run
def clips():
    w = pg.evaluate("__molly().w"); return {'L': round(w.get('Drift_L', 0), 2), 'R': round(w.get('Drift_R', 0), 2)}
chk('model has Drift clips', {'Drift_L', 'Drift_R'} <= set(pg.evaluate("__molly().clips")))
for key, side, other in (('a', 'L', 'R'), ('d', 'R', 'L')):
    place(*P0, speed=80); run(30, w=True); c0 = clips()
    run(30, w=True, **{key: True}); c1 = clips()
    run(60, w=True); c2 = clips()
    chk(key.upper() + ' at 40 Zips: Drift_' + side + ' shows', c0[side] < 0.05 and c1[side] > 0.8 and c1[other] < 0.05, (c0, c1))
    chk(key.upper() + ' let go: the crouch is gone', c2[side] < 0.05, c2)
    run(60)                                                  # past the Drift cooldown before the other side
place(*P0, speed=30); run(30, a=True); c = clips()
chk('A at 15 Zips: no crouch', c['L'] < 0.05 and c['R'] < 0.05, c)
pg.evaluate("__unhold()")
chk_errors(g); done(g)
