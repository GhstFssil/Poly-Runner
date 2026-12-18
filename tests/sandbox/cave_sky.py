# Cave sky: at a cave's mouth the tunnel's lining meets the ground's cut, so no sky shows along the far lip or between the ground and the walls (sky painted magenta, counted where ground or rock is above it)
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
from sky_holes import sky_holes
g = Rig(w=480, h=320); pg = g.pg; pg.evaluate("window.__noRender=true")
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
for angle in (15, 30, 45, 60):
    cave = {'type': 'cave', 'id': 1, 's': 60, 'u': 0, 'rot': 0, 'shape': 'rect', 'width': 10, 'height': 8, 'angle': angle, 'depth': 60}
    pg.evaluate("j=>__sbStart(j)", {'width': 12, 'pieces': [{'t': 'straight', 'len': 300}], 'objects': [cave]}); ticks(pg, 0.3)
    pg.evaluate("__chunks(__dbg().x,__dbg().z)")
    X = pg.evaluate("__L3X()"); z = pg.evaluate("__dbg().SB.caves[0].S.filter(f=>f.cov)[0].z")
    n = sky_holes(pg, [X, 4, z + 8], [X, -1, z - 3])
    chk('%d degrees: no sky through the mouth, seen from just in front (%d pixels)' % (angle, n), n < 20, n)
    for name, sure, (ex, ey, ez) in (('from high up', 45, (0, 14, 10)), ('from the side', 30, (9, 6, 6))):   # where the ledge turns into the wall beside it
        if angle == sure:
            n = sky_holes(pg, [X + ex, ey, z + ez], [X, -2, z - 2])
            chk('%d degrees: no sky on the trench floor %s (%d pixels)' % (angle, name, n), n < 10, n)
chk_errors(g, 'GPU stall'); done(g)
