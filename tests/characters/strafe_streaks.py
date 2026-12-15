# Strafe streaks: a sidestep leaves 9 thin light lines in the air that fade out within 0.3 s; none show before it or without one
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg
ST=lambda: pg.evaluate("__streaks()")
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
ticks(pg, 1.0)
chk('no streaks before a sidestep', ST()[0]==0, ST())
pg.keyboard.press('KeyE'); ticks(pg, 0.1)
n,o=ST(); chk('a sidestep shows the 9 streaks', n==9 and o>0, (n,o))
ticks(pg, 0.6)
chk('the streaks are gone 0.3 s after (0.6 s here)', ST()[0]==0, ST())
errs=[e for e in g.errs if 'GL Driver' not in e and 'flatShading' not in e and 'ERR_FAILED' not in e]; chk('no errors', not errs, errs[:3])
done(g)
