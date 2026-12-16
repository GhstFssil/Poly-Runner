# Dash Line kept and laid again: standing still the dots are kept; turning lays them again; with a platform in reach the line follows it as it moves
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from game import *
from hooked import hooked
g = Game(html=hooked(['DL_KEPT', 'dashLine'])); pg = g.pg
def start(objects):
    pg.evaluate("__keys({s:false,w:false})")
    pg.evaluate("j=>__sbStart(j)", {'version': 2, 'width': 30, 'pieces': [{'len': 500}], 'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0}] + objects}); ticks(pg, 1.2)
    X = pg.evaluate("__L3X()")
    pg.evaluate("x=>{__tp(x,-30);__st({speed:0,heading:0,yaw:0,vy:0,segs:100,ballOn:true});}", X); ticks(pg, 0.3)
    pg.evaluate("__keys({s:true,w:false})"); ticks(pg, 0.5)
dots = lambda: pg.evaluate("__dashDots()")
start([])
chk('nothing moving: the dots are kept', pg.evaluate("__fn.DL_KEPT") and pg.evaluate("__dashLine()[0]"))
v = pg.evaluate("__fn.dashLine.instanceMatrix.version"); ticks(pg, 0.5); v2 = pg.evaluate("__fn.dashLine.instanceMatrix.version")
chk('over half a second of play they are not laid again (%d, %d)' % (v, v2), v == v2)
a = dots(); pg.evaluate("__st({heading:0.3,yaw:0.3})"); ticks(pg, 0.2); b = dots()
chk('turning lays them again (last dot moved %.1f across)' % abs(b[-1][0] - a[-1][0]), abs(b[-1][0] - a[-1][0]) > 30)
start([{'type': 'platform', 'id': 2, 'x': 0, 'z': -90, 'rot': 0, 'length': 30, 'width': 20, 'height': 6, 'thick': 1, 'move': 'vertical', 'dist': 8, 'period': 2}])
seen = []
for i in range(5): seen.append(max(d[1] for d in dots())); ticks(pg, 0.3)
chk('a platform in reach: nothing is kept, and the line follows it (tops %s)' % [round(v, 1) for v in seen], not pg.evaluate("__fn.DL_KEPT") and max(seen) - min(seen) > 1)
pg.evaluate("__keys({s:false})")
chk('no page errors', not g.errs, g.errs[:2])
g.close()
done()
