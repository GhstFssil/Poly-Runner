# Tree trunk reach: a trunk blocks her only between its foot and its crown, so a tree standing high above her (its true Y) does not push her away underneath it
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=320, h=240, draw=False); pg = g.pg
J = {'width': 9, 'pieces': [{'t': 'straight', 'len': 300}], 'objects': [
  {'type': 'tree', 'id': 1, 'x': -30, 'z': -100},                 # on the ground
  {'type': 'tree', 'id': 2, 'x': 30, 'z': -100, 'yAbs': 40},      # high in the air, far above her head
]}
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
pg.evaluate("j=>__sbStart(j)", J); ticks(pg, 1.0)
r = pg.evaluate("__treeDbg(0,-100)")
pts = sorted((round(x), round(z)) for x, z in zip(r[3], r[4]))
chk('both trees built', pts == [(-30, -100), (30, -100)], pts)

def nudge(x):
    """Put her 0.4 from the trunk's centre line (well inside its collider), let the game run, and say how far she was pushed."""
    pg.evaluate("([x])=>__tp(x,-100)", [x + 0.4]); ticks(pg, 0.3)
    d = pg.evaluate("(d=>({x: d.x, y: d.y, z: d.z}))(__dbg())")   # only the fields used: copying all of __dbg() takes about 30 s
    return round(((d['x'] - x - 0.4) ** 2 + (d['z'] + 100) ** 2) ** 0.5, 2), round(d['y'], 2)

a = nudge(-30)
chk('the tree on the ground pushes her out of its trunk', a[0] > 0.3, a)
b = nudge(30)
chk('the tree 40 above her does not push her (she is under its foot)', b[0] < 0.05 and b[1] < 10, b)
chk_errors(g); done(g)
