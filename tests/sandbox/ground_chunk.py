# Ground Chunk: loading a layout again and again frees the old Ground Chunks' geometry (no GPU geometry left behind per load)
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
J = {'width': 9, 'pieces': [{'t': 'straight', 'len': 200}], 'objects': []}
def load():
    pg.evaluate("j=>__sbStart(j)", J); until(pg, "()=>__dbg().playing", 15000)
    pg.evaluate("__chunks(__dbg().x,__dbg().z)"); frames(pg, 3)
    return pg.evaluate("__T().renderer.info.memory.geometries")
n0 = load(); n = [load() for k in range(6)]
chk('six loads of the same layout leave no geometry behind', n[-1] - n0 <= 2, (n0, n))
errs = [e for e in g.errs if not e.startswith('C:')]
chk('no page errors', not errs, errs[:3])
done()
g.close()
