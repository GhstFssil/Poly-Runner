# Tree foot memory: each stamped tree's foot is measured once per layout; later rebuilds reuse it, and a new layout measures again
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
LAY = {'version': 2, 'width': 9, 'terrain': 'grass', 'pieces': [{'len': 6000}], 'objects': [
  {'type': 'start', 'id': 1, 's': 10, 'u': 0},
  {'type': 'tree', 'id': 2, 'x': 140, 'z': -260},
  {'type': 'tree', 'id': 3, 'x': 140, 'z': -4000}]}
def rebuild(px, pz):
    """Rebuild the trees as if she stood at (px, pz): {z of each tree: its trunk foot}, and how many feet were measured."""
    r = pg.evaluate("a=>__treeDbg(a[0],a[1])", [px, pz])
    return {round(z): b for z, b in zip(r[4], r[5])}, r[6]
pg.evaluate("j=>__sbStart(j)", LAY); ticks(pg, 1.2)
X = pg.evaluate("__L3X()")
a1, n1 = rebuild(X + 120, -200)
a2, n2 = rebuild(X + 120, -200)
chk('the near tree is built', -260 in a1 and -4000 not in a1, sorted(a1))
chk('rebuilt in the same place, nothing is measured again and the foot is the same', n2 == 0 and a2.get(-260) == a1.get(-260), (n2, a1.get(-260), a2.get(-260)))
b1, m1 = rebuild(X + 120, -3950)
gy = pg.evaluate("a=>__gH(a[0],a[1])", [X + 140, -4000])
chk('the far tree, first built, is measured once, its foot just under the ground', m1 == 1 and -4000 in b1 and gy - 2.2 < b1[-4000] < gy, (m1, b1.get(-4000), round(gy, 2)))
b2, m2 = rebuild(X + 120, -3950)
a3, n3 = rebuild(X + 120, -200)
chk('rebuilt again at either tree, nothing is measured', m2 == 0 and n3 == 0 and b2.get(-4000) == b1.get(-4000) and a3.get(-260) == a1.get(-260), (m2, n3))
pg.evaluate("j=>__sbStart(j)", LAY); ticks(pg, 1.2)
c1, k1 = rebuild(X + 120, -3950)
chk('a new layout measures the far tree again', k1 == 1 and abs(c1.get(-4000, 1e9) - b1[-4000]) < 0.01, (k1, c1.get(-4000)))
done(g)
