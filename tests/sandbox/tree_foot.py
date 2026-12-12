# Tree foot: a tree rebuilt while Comet skims over a lake still stands on the lake bed, not on the water's surface
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
LAKE = {'version': 2, 'width': 9, 'terrain': 'grass', 'pieces': [{'len': 800}], 'objects': [
  {'type': 'start', 'id': 1, 's': 10, 'u': 0},
  {'type': 'lake', 'id': 2, 'x': 120, 'z': -300, 'radius': 500, 'depth': 30},
  {'type': 'tree', 'id': 3, 'x': 140, 'z': -260}]}
def bottom(px, pz):
    """Rebuild the trees as if she stood at (px, pz) and give the foot of the lake tree's trunk."""
    r = pg.evaluate("a=>__treeDbg(a[0],a[1])", [px, pz])
    for x, z, b in zip(r[3], r[4], r[5]):
        if abs(z + 260) < 0.5: return b
    return None
pg.evaluate("j=>__sbStart(j)", LAKE); ticks(pg, 1.2); pg.evaluate("c=>__setChar(c)", 'comet'); ticks(pg, 1.5)
X = pg.evaluate("__L3X()")
bed = pg.evaluate("a=>__gH(a[0],a[1])", [X + 140, -260])
b0 = bottom(X + 120, -200)
chk('the tree in the lake is built, its trunk foot just under the lake bed', b0 is not None and bed - 2.2 < b0 < bed, (b0, round(bed, 2)))
pg.evaluate("__setPower(200)")
if not pg.evaluate("__comet().hov"): pg.keyboard.press('Digit2')
pg.evaluate("a=>{__pos(a[0],a[1],a[2]);__st({speed:a[3],vy:0,heading:0,yaw:0})}", [X + 120, bed + 40, -180, 70])
pg.keyboard.down('KeyW'); ys = []
for i in range(10):
    ticks(pg, 0.1); pg.evaluate("v=>__st({speed:v})", 70); ys.append(pg.evaluate("__dbg().y"))
s = pg.evaluate("__state()")
skim = abs(ys[-1] - ys[-3]) < 0.05 and ys[-1] > bed + 10 and s['grounded']
chk('Comet is skimming on the lake', skim, [round(y, 2) for y in ys[-3:]])
b1 = bottom(s['x'], s['z'])
pg.keyboard.up('KeyW')
chk('rebuilt while she skims, the tree still stands on the bed (not on the water)', b1 is not None and abs(b1 - b0) < 0.01, (b1, b0, round(ys[-1], 2)))
done(g)
