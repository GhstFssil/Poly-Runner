# Strafe Distance: default one tile (2 units), a set value changes how far Q/E moves her, 0 is held to 0.25, the Rig Editor has the row
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys,json,math

from rig import *
J={'width':9,'pieces':[{'t':'straight','len':400}],'objects':[]}
def run(stats):
    g=Rig(w=480,h=320,draw=False,storage=({'runnerRig2':json.dumps(stats)} if stats else None)); pg=g.pg
    pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); pg.wait_for_timeout(2000)
    pg.evaluate("j=>__sbStart(j)",J); pg.wait_for_timeout(1500)
    pg.evaluate("__put(0,0,-30)"); pg.wait_for_timeout(300)
    a=pg.evaluate("__state()"); pg.keyboard.press('KeyE'); pg.wait_for_timeout(400); b=pg.evaluate("__state()")
    pg.keyboard.press('KeyQ'); pg.wait_for_timeout(400); c=pg.evaluate("__state()")
    g.close()
    return round(math.hypot(b['x']-a['x'],b['z']-a['z']),2), round(math.hypot(c['x']-b['x'],c['z']-b['z']),2)
r=run(None); chk('default: E and Q move her one tile (2 units)', r==(2.0,2.0), r)
r=run({'stat.strafe':6}); chk('strafe 6: 6 units each way', r==(6.0,6.0), r)
r=run({'stat.strafe':0}); chk('strafe 0 is held to 0.25', r[0]==0.25, r)
g=Rig(w=900,h=600,draw=False); g.open(); chk('the Rig Editor has the Strafe Distance row', g.ev(g.q('#s_stat_strafe')+'!==null')); done(g)
