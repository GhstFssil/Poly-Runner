# Barrier width: in the Barrier her collision width is 1.6 (even after a stat change), and out of it her stats' width comes back (not a fixed 0.5)
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g=Rig(w=640,h=420,draw=False); pg=g.pg
pg.evaluate("__setChar('molly')"); until(pg, "()=>__comet().char==='molly'", 10000); frames(pg)
pg.evaluate("document.getElementById('chBack').click()"); pg.evaluate("document.getElementById('bDevT').click()"); pg.evaluate("document.getElementById('dtBlank').click(); document.getElementById('pcLast').click()"); until(pg, "()=>__dbg().playing", 15000)
pg.evaluate("j=>__sbStart(j)",{'width':12,'pieces':[{'t':'straight','len':400}],'objects':[]}); ticks(pg, 1.5)
R=lambda: pg.evaluate("__brass().R")
pg.evaluate("__cfgSet('stat.colW',2)"); ticks(pg, 0.1)
chk('Collision Box Width 2: radius 1', abs(R()-1)<1e-6, R())
pg.evaluate("__setPower(100)"); pg.keyboard.press('Digit2'); until(pg, "()=>__dbg().ballOn", 3000); ticks(pg, 0.2)
chk('in the Barrier: radius 1.6', abs(R()-1.6)<1e-6, R())
pg.evaluate("__cfgSet('stat.colH',3.6)"); ticks(pg, 0.1)
chk('a stat change in the Barrier keeps 1.6', abs(R()-1.6)<1e-6, R())
pg.keyboard.press('Digit2'); until(pg, "()=>!__dbg().ballOn", 3000); ticks(pg, 0.2)
chk('out of the Barrier: her stats radius (1) comes back', abs(R()-1)<1e-6, R())
pg.evaluate("__cfgSet('stat.colW',1)"); ticks(pg, 0.1)
errs=[e for e in g.errs if 'flatShading' not in e and 'ERR_FAILED' not in e and 'GPU stall' not in e]
chk('no page errors', not errs, errs[:3])
done()
g.close()
