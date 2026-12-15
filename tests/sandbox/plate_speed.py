# Plate speed: the smallest plate (radius 0.5) is pressed when one frame carries her right over it; a jump from place to place presses nothing between
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
L = {'version': 2, 'width': 9, 'terrain': 'grass', 'pieces': [{'len': 800}], 'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0},
     {'type': 'plate', 'id': 2, 'x': 40, 'z': -100, 'shape': 'circle', 'radius': 0.5}]}
g = Rig(w=320, h=200, draw=False); pg = g.pg
pg.evaluate("j=>__sbStart(j)", L); ticks(pg, 0.5)
X = pg.evaluate("__L3X()")
# one step of the plates' tick, her last position (x0, z0) and her place now set by hand
def step(z0, z1, spd):
    return pg.evaluate("a=>{var B=__dbg().SB,pl=B.plates[0];pl.on=false;__put(a[0],__gH(a[0],a[2]),a[2]);__st({speed:a[3],vy:0,grounded:true});B.px=a[0]-__L3X();B.pz=a[1];B.py=__gH(a[0],a[2]);B.prevOK=true;__sbTick(0.05);return pl.on}", [X + 40, z0, z1, spd])
r = pg.evaluate("__dbg().SB.plates[0].r")
chk('the plate is the smallest, radius 0.5', abs(r - 0.5) < 1e-6, r)
chk('one frame at 30 Zips (3 units) over the plate presses it', step(-98.5, -101.5, 60))
chk('a frame that stops short of it does not', not step(-95, -98, 60))
chk('moved there from far off while standing still: nothing between is pressed', not step(-60, -140, 0))
chk_errors(g); done(g)
