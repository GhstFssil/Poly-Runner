# Object foot: an object's foot is measured on the plain ground, so a wind under Comet's Water Skim still starts at the lake bed, not the water's surface
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
LAKE = {'version': 2, 'width': 9, 'terrain': 'grass', 'pieces': [{'len': 800}], 'objects': [
  {'type': 'start', 'id': 1, 's': 10, 'u': 0},
  {'type': 'lake', 'id': 2, 'x': 120, 'z': -600, 'radius': 500, 'depth': 30},
  {'type': 'wind', 'id': 3, 'x': 120, 'z': -700, 'rot': 0, 'bend': 0, 'length': 200, 'width': 60, 'height': 12, 'strength': 10, 'topSpeed': 15}]}
pg.evaluate("j=>__sbStart(j)", LAKE); ticks(pg, 1.2); pg.evaluate("c=>__setChar(c)", 'comet'); ticks(pg, 1.5)
X = pg.evaluate("__L3X()")
bed = pg.evaluate("a=>__gH(a[0],a[1])", [X + 120, -700])
def low(): return pg.evaluate("a=>__wind(a[0],a[1],a[2])", [X + 120, bed + 1, -700]) is not None
pg.evaluate("__setPower(200)")
if not pg.evaluate("__comet().hov"): pg.keyboard.press('Digit2')
pg.evaluate("a=>{__pos(a[0],a[1],a[2]);__st({speed:a[3],vy:0,heading:0,yaw:0})}", [X + 120, bed + 40, -610, 70])
pg.keyboard.down('KeyW'); ys = []
for i in range(10):
    ticks(pg, 0.1); pg.evaluate("v=>__st({speed:v})", 70); ys.append(pg.evaluate("__dbg().y"))
s = pg.evaluate("__state()")
chk('Comet is skimming on the lake over the wind', abs(ys[-1] - ys[-3]) < 0.05 and ys[-1] > bed + 10 and s['grounded'], (round(ys[-1], 2), round(s['z'], 1)))
chk('first felt while she skims, the wind still takes its bottom from the lake bed', low())
pg.keyboard.up('KeyW')
chk_errors(g); done(g)
