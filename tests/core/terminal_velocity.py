# Terminal Velocity: gravity cancels an upward push, then her fall stops at Terminal Velocity, a downward push adding on top (a push up bigger than Terminal Velocity still comes back down); on slopes too when Terminal Velocity on Slopes is on
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
LEVEL = {'version': 2, 'width': 9, 'terrain': 'grass', 'pieces': [{'len': 800}], 'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0},
         {'type': 'hill', 'id': 2, 'x': 200, 'z': -200, 'radius': 60, 'height': 25}]}
pg.evaluate("j=>__sbStart(j)", LEVEL); ticks(pg, 1.2)
pg.evaluate("document.getElementById('dvinvBtn').click()")
X = pg.evaluate("__L3X()"); st = pg.evaluate("__state()"); P0 = [st['x'], st['z']]; H0 = st['heading']
C = [X + 200, -200]
NOKEYS = {'w': False, 's': False, 'a': False, 'd': False, 'jump': False}
def place(x, z, dy=0, speed=0, h=H0, air=False):
    pg.evaluate("a=>{__st({speed:0});__vy(0);__fstep(1,1000/60,a)}", NOKEYS)   # stand still one frame first, so the parts start from nothing
    y = pg.evaluate("a=>__gH(a[0],a[1])", [x, z]) + dy
    pg.evaluate("a=>{__put(a[0],a[1],a[2]);__setHd(a[3]);__yaw(a[3]);__st({speed:a[4],ballOn:false,segs:100});if(a[5])__vy(0);}", [x, y, z, h, speed, air])
def run(n, **k):
    kk = dict(NOKEYS); kk.update(k); bad = 0; L = None
    for i in range(0, n, 5):
        pg.evaluate("a=>__fstep(a[0],1000/60,a[1])", [5, kk]); kk = None
        L = pg.evaluate("__physDials.live()")
        if abs(L['vDrive'] + L['vGrav'] + L['vPush'] - L['speed']) > 1e-3 or abs(L['vyGrav'] + L['vyPush'] - L['vy']) > 1e-3: bad += 1
    return L, bad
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
place(C[0] + 55, C[1], h=3.14159265 / 2); L, b = run(90, w=True)
chk('on: uphill, gravity takes away no more than 5', b == 0 and L['vGrav'] >= -5 - 1e-6 and L['vGrav'] < -4.9, L)
pg.evaluate("()=>{__cfgSet('stat.fall',50);__physDials.reset()}")
pg.evaluate("__unhold()")
chk_errors(g); done(g)
