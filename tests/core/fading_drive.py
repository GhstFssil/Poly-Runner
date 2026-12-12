# Fading Drive: her drive eases off over the last share of top speed (x the square root of the share left) instead of stopping hard at it
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
from phys import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
LEVEL = {'version': 2, 'width': 9, 'terrain': 'grass', 'pieces': [{'len': 3000}], 'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0}]}
T = Phys(pg, LEVEL); X, P0, H0 = T.X, T.P0, T.H0; place, run, cfg = T.place, T.run, T.cfg
place(*P0); L, b = run(420, w=True)
chk('off: at top speed (80 Zips) within 7 s', b == 0 and abs(L['speed'] - 80) < 1e-3, L)
cfg('stat.driveFade', 50); place(*P0); L, b = run(180, w=True)
chk('50%: below 40 Zips the drive is full strength (3 s: 34.3 Zips)', b == 0 and abs(L['speed'] - 80 / 7 * 3) < 0.3, L)
L, b = run(240, w=True)
chk('50%: at 7 s she is still easing in (about 70 Zips), held by the Fading Drive', b == 0 and 65 < L['speed'] < 75 and L['lim'] == 'Fading Drive', L)
L, b = run(300, w=True)
chk('50%: she still reaches top speed, and no further', b == 0 and abs(L['speed'] - 80) < 1e-3, L)
cfg('stat.driveFade', 0); pg.evaluate("__unhold()")
chk_errors(g); done(g)
