# Velocity Parts: her speed splits into drive, gravity and pushes (and vy into gravity and pushes) that always add up, each credited to what made it
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
from phys import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
LEVEL = {'version': 2, 'width': 9, 'terrain': 'grass', 'pieces': [{'len': 800}], 'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0},
         {'type': 'hill', 'id': 2, 'x': 200, 'z': -200, 'radius': 60, 'height': 25}]}
T = Phys(pg, LEVEL); X, P0, H0 = T.X, T.P0, T.H0; place, run, cfg = T.place, T.run, T.cfg
C = [X + 200, -200]
place(*P0); L, b = run(120, w=True)
chk('flat run from standing: the speed is all drive, and the parts add up every sample', b == 0 and abs(L['vDrive'] - L['speed']) < 1e-3 and abs(L['vGrav']) < 1e-3 and abs(L['vPush']) < 1e-3, L)
place(*P0, speed=200); L, b = run(60, w=True)
chk('set past top speed: a push, worn down by friction (no drive past top)', b == 0 and L['vPush'] > 0.9 * L['speed'] and L['vDrive'] < 1e-3, L)
place(C[0] + 15, C[1], speed=20, h=-3.14159265 / 2); L, b = run(90)
chk('downhill coast: gravity has a part, and it grows', b == 0 and L['vGrav'] > 5, L)
place(C[0] + 55, C[1], h=3.14159265 / 2); L, b = run(90, w=True)
chk('uphill run: gravity takes away (its part is below 0), drive gives', b == 0 and L['vGrav'] < 0 and L['vDrive'] > 0, L)
place(*P0, speed=40); L, b = run(10, w=True, jump=True)
chk('jump: in the air, vy is a push up less gravity so far', b == 0 and not L['grounded'] and L['vyPush'] > 0 and L['vyGrav'] < 0, L)
place(*P0, dy=300, air=True); L, b = run(180)
chk('long fall: all gravity, held at Terminal Velocity', b == 0 and abs(L['vyPush']) < 1e-3 and abs(L['vyGrav'] + pg.evaluate("__physDials.rows.find(r=>r.k==='stat.fall').v()")) < 1e-3, L)
pg.evaluate("__unhold()")
chk_errors(g); done(g)
