# The Barrier leans to the ground's cross-slope like her body does (it used to stay level).
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys

from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); pg.wait_for_timeout(2000)
pg.evaluate("j=>__sbStart(j)",{'width':14,'pieces':[{'t':'straight','len':40},{'t':'straight','len':400,'roll':25}],'terrain':''}); pg.wait_for_timeout(3000)
pg.keyboard.down('KeyW'); pg.wait_for_timeout(3500)
run=pg.evaluate("()=>__ballLean()"); print('running (z, side, ballOn, grounded, wall):',run)
pg.evaluate("()=>document.getElementById('dvpower').click()"); pg.keyboard.press('Digit2')
for i in range(40):
    pg.wait_for_timeout(250); b=pg.evaluate("()=>__ballLean()")
    if abs(b[1])>0.1: break
print('barrier:',b)
chk('barrier should be on and grounded', b[2] and b[3])
chk('the slope should tilt the frame', abs(b[1])>0.1)
chk('barrier lean must follow the same tilt', abs(b[0]-b[1])<0.01)
pg.keyboard.press('Digit2'); pg.wait_for_timeout(500)
o=pg.evaluate("()=>__ballLean()"); print('barrier off:',o); chk('o[0]==0', o[0]==0)
pg.keyboard.up('KeyW')
errs=[x for x in g.errs if 'flatShading' not in x and 'ERR_FAILED' not in x and 'GL Driver' not in x]; print('errors',errs[:3]); chk('no page errors', not errs)
done(g)
