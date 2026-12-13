# Target push out: standing still inside a flat target, she is pushed out behind her (the side she came from), not forward through it
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=320, h=240, draw=False); pg = g.pg
J = {'width': 9, 'pieces': [{'t': 'straight', 'len': 300}], 'objects': [
  {'type': 'target', 'id': 1, 'x': 0, 'z': 0, 'size': 6, 'height': 0.5, 'tilt': 90, 'post': False, 'breakSpeed': 0},   # lying flat at her knees, right where she starts; it never breaks
]}
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
pg.evaluate("j=>__sbStart(j)", J); ticks(pg, 0.5)
h = pg.evaluate("__hd()")
chk('she starts facing north and standing still', abs(h[0]) < 1e-6 and h[2] == 0, h[:3])
d = pg.evaluate("(d=>({z: d.z}))(__dbg())")   # only the field used: copying all of __dbg() (it holds SB) takes about 30 s
chk('she is pushed out of the target', abs(d['z']) > 3, round(d['z'], 2))
chk('she is pushed out behind her (south, +z), not forward (north)', d['z'] > 3, round(d['z'], 2))
chk_errors(g); done(g)
