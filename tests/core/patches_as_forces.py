# Patches as Forces: the switches are off by default and leave her as before; Faceplant Skid as a Force makes her skid a friction on top of the ground's own
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
from phys import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
LEVEL = {'version': 2, 'width': 9, 'terrain': 'grass', 'pieces': [{'len': 3000}], 'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0}]}
T = Phys(pg, LEVEL); P0, H0 = T.P0, T.H0
rows = {r['k']: r for r in pg.evaluate("()=>__physDials.rows.map(r=>({k:r.k,d:r.d,built:!!r.set,v:r.v()}))")}
for k in ('stat.fpForce', 'stat.starForce', 'phys.mudForce'):
    chk('%s: a row, off by default' % k, k in rows and rows[k]['d'] == 0 and rows[k]['v'] == 0, rows.get(k))
chk('Mud as a Force is a built-in dial; the other two are stats', rows['phys.mudForce']['built'] and not rows['stat.fpForce']['built'] and not rows['stat.starForce']['built'])
cfg = T.cfg
def skid():                                         # leave the Barrier at 70 Zips on flat ground: a Faceplant; her speed 1 s later
    T.still(); T.put(P0[0], T.ground(*P0), P0[1], speed=140, ball=True)
    pg.evaluate("()=>{document.dispatchEvent(new KeyboardEvent('keydown',{code:'Digit2'}));document.dispatchEvent(new KeyboardEvent('keyup',{code:'Digit2'}));}")
    on = pg.evaluate("__state().fpOn")
    pg.evaluate("a=>__fstep(60,1000/60,a)", NOKEYS)
    return on, pg.evaluate("__state().speed") / 2
on, v = skid()
chk('off: a Faceplant at 70 Zips skids down at 25 Zips/s (45 Zips after 1 s)', on and abs(v - 45) < 1.5, (on, v))
cfg('stat.fpForce', 1)
on, v = skid(); fr = pg.evaluate("__physDials.live().fric")
chk('on: the skid adds to her own friction (70 - 25 - friction after 1 s)', on and fr > 0.5 and abs(v - (70 - 25 - fr)) < 1.5, (on, v, fr))
cfg('stat.fpForce', 0); pg.evaluate("__unhold()")
chk_errors(g); done(g)
