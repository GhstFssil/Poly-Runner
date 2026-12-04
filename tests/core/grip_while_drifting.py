# The 'Grip While Drifting' stat: default the shipped value (built-in 1), reaches the game, clamps at 0..10, a settings file from before it still loads as 1.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys,json

from rig import *
import os
SHIP=json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),'src','data','molly-settings.json'))).get('stat.driftGrip',1)
g=Rig(draw=False, storage={'runnerRig2':json.dumps({'stat.top':90})})
g.open(); g.ev(g.q('#statBox')+".open=true"); g.settle()
print('default:',g.P('stat.driftGrip'))
chk("g.P('stat.driftGrip')==SHIP", g.P('stat.driftGrip')==SHIP)
g.typed('stat.driftGrip',SHIP+1); g.close_editor()
d=g.ev("__phys()")['DRIFT_GRIP']; print('after typing 2:',d); chk('d==SHIP+1', d==SHIP+1)
g.reopen(); g.ev(g.q('#statBox')+".open=true")
g.typed('stat.driftGrip',99); print('typed 99 ->',g.P('stat.driftGrip')); chk("g.P('stat.driftGrip')<=10", g.P('stat.driftGrip')<=10)
g.click('#resetStats'); print('after reset:',g.P('stat.driftGrip')); chk("g.P('stat.driftGrip')==SHIP", g.P('stat.driftGrip')==SHIP)
g.close_editor(); chk('g.ev("__phys()")[\'DRIFT_GRIP\']==SHIP', g.ev("__phys()")['DRIFT_GRIP']==SHIP)
errs=[e for e in g.errs if 'flatShading' not in e and 'ERR_FAILED' not in e and 'GPU stall' not in e]; print('errors:',errs[:3]); chk('no page errors', not errs)
done(g)
