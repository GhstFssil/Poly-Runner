# Terminal Velocity: gravity cancels an upward push, then her fall stops at Terminal Velocity, a downward push adding on top (a push up bigger than Terminal Velocity still comes back down); on slopes too when Terminal Velocity on Slopes is on, going downhill only
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
from phys import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
LEVEL = {'version': 2, 'width': 9, 'terrain': 'grass', 'pieces': [{'len': 800}], 'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0},
         {'type': 'hill', 'id': 2, 'x': 200, 'z': -200, 'radius': 60, 'height': 25}]}
T = Phys(pg, LEVEL); X, P0, H0 = T.X, T.P0, T.H0; place, run, cfg = T.place, T.run, T.cfg
C = [X + 200, -200]
TV = pg.evaluate("__physDials.rows.find(r=>r.k==='stat.fall').v()")
place(*P0, dy=400, air=True); pg.evaluate("__vy(20)"); L, b = run(240)
chk('a long fall after a push up: gravity cancels the push, then she falls at Terminal Velocity', b == 0 and not L['grounded'] and abs(L['vy'] + TV) < 1e-3 and abs(L['vyGrav'] + TV + L['vyPush']) < 1e-3 and abs(L['vyPush'] - 10) < 0.5 and L['lim'] == 'Terminal Velocity', L)
place(*P0, dy=5, air=True); pg.evaluate("a=>__vy(a)", (TV + 10) * 2); L, b = run(60); top = pg.evaluate("__dbg().y")
L2, b2 = run(600)
chk('a push up bigger than Terminal Velocity: she slows, stops rising and comes back down (no floating away)', b + b2 == 0 and L2['grounded'] and pg.evaluate("__dbg().y") < top, (round(top, 1), L, L2))
place(*P0, dy=500, air=True); pg.evaluate("__vy(-60)"); L, b = run(180)
chk('a push down adds past Terminal Velocity', b == 0 and not L['grounded'] and abs(L['vyGrav'] + TV) < 1e-3 and L['vyPush'] < -29 and abs(L['vy'] - (L['vyPush'] - TV)) < 1e-3, L)
place(C[0] + 15, C[1], speed=20, h=-3.14159265 / 2); L, b = run(90)
chk('Terminal Velocity on Slopes off (the default): gravity\'s part on the ground is not held', b == 0 and L['vGrav'] > 5.5, L)
pg.evaluate("()=>{__cfgSet('stat.fall',5);__physDials.set('phys.termSlope',1)}")
place(C[0] + 15, C[1], speed=20, h=-3.14159265 / 2); L, b = run(90)
chk('on, at 5 Zips: a downhill coast\'s gravity part stops at 5', b == 0 and L['vGrav'] <= 5 + 1e-6 and L['vGrav'] > 4.9, L)
place(C[0] + 55, C[1], speed=60, h=3.14159265 / 2); L, b = run(45)
chk('on: a climb is never held, gravity takes away more than 5', b == 0 and L['vGrav'] < -5.5 and L['speed'] > 5, L)
place(C[0] + 55, C[1] + 8, speed=50, h=3.14159265 / 2); lo, st, b = 0, None, 0
for i in range(60):
    L, bb = run(5); b += bb; lo = min(lo, L['vGrav'])
    if st is None and lo < -5.5 and L['speed'] < 1e-6: st = L
chk('on: coasting up past 5 until she stops: the stop starts the held amount over (gravity\'s part back to 0)', b == 0 and lo < -5.5 and st is not None and abs(st['vGrav']) < 1e-6, (round(lo, 2), st))
pg.evaluate("()=>{__cfgSet('stat.fall',50);__physDials.reset()}")
pg.evaluate("__unhold()")
chk_errors(g); done(g)
