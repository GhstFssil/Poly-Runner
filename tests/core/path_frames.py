# Path Frames: every path sample has an along, up and across that are square to each other; level ground's up is straight up, a bank tips it, a loop's up points to its middle (down at the top) and its curve is 1 / radius
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
R = 40
LEVEL = {'version': 2, 'width': 9, 'terrain': '', 'pieces': [{'len': 100}, {'len': 100, 'b0': 30, 'roll': 30}, {'len': 100, 'roll': 0}, {'p3': 1, 'len': round(2 * math.pi * R, 2), 'pt0': 0, 'pitch': 360, 'sw': 12}, {'len': 100}],
         'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0}]}
pg.evaluate("j=>__sbStart(j)", LEVEL); ticks(pg, 1.2)
F = pg.evaluate("__dbg().SB.samples.map(q=>[q.s,q.roll||0,q.p3?1:0,q.tX,q.tY,q.tZ,q.uX,q.uY,q.uZ,q.aX,q.aY,q.aZ,q.kap,q.wl?1:0,q.y])")
def dot(a, b): return sum(x * y for x, y in zip(a, b))
bad = [f[0] for f in F if abs(dot(f[3:6], f[6:9])) > 1e-6 or abs(dot(f[3:6], f[3:6]) - 1) > 1e-6 or abs(dot(f[6:9], f[6:9]) - 1) > 1e-6 or abs(dot(f[9:12], f[9:12]) - 1) > 1e-6]
chk('every frame is square and unit length', not bad, bad[:5])
flat = [f for f in F if f[0] < 90]
chk('level ground: up is straight up, across is level', all(abs(f[7] - 1) < 1e-6 and abs(f[10]) < 1e-6 for f in flat))
bk = [f for f in F if 110 < f[0] < 190]
chk('a 30° bank: up tilts 30° (its right side down: across points down)', all(abs(f[7] - math.cos(math.radians(30))) < 1e-3 and f[10] < -0.4 for f in bk), [(round(f[7], 4), round(f[10], 3)) for f in bk[:2]])
lp = [f for f in F if f[2]]
top = max(lp, key=lambda f: f[14])
chk('loop: on Surface Run (out of the height map), its top is 2 radii up with up pointing down', all(f[13] for f in lp) and abs(top[14] - 2 * R) < 0.5 and top[7] < -0.99, (round(top[14], 2), round(top[7], 3)))
mid = [f[12] for f in lp[3:-3]]
chk('loop: its curve is 1 / radius all the way round', all(abs(k - 1 / R) < 0.002 for k in mid), (min(mid), max(mid)))
chk_errors(g)
done(g)
