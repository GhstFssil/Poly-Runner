# The Barrier's bounce off the ground shakes the camera by the size of the fall (it used to be ignored: vy is negative on a bounce).
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys

from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
pg.evaluate("j=>__sbStart(j)",{'width':14,'pieces':[{'t':'straight','len':400}],'terrain':''}); ticks(pg, 3)
pg.evaluate("()=>document.getElementById('dvpower').click()"); pg.keyboard.press('Digit2'); ticks(pg, 0.5)
pg.evaluate("()=>{ const p=__T().player; p.position.y+=30; }")
peak=0
for i in range(60):
    ticks(pg, 0.05); peak=max(peak, pg.evaluate("()=>__shakeAmp()"))
print('peak shake after a drop:',peak)
chk('the bounce should shake the camera', peak>0.05)
errs=[x for x in g.errs if 'flatShading' not in x and 'ERR_FAILED' not in x and 'GL Driver' not in x]; print('errors',errs[:3]); chk('no page errors', not errs)
done(g)
