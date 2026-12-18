# Reset Part points (Rig Editor): Reset Part also puts back the points moved by hand on that part, and leaves another part's moved points alone.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
D="document.getElementById('rigHost').__rigdbg()"
g=Rig(w=900,h=700,draw=False); g.open()
g.ev("()=>{var d=%s;d.P.pts={'ForearmR:max.2':[0,0,1.5],'Head:max.2':[0,0,1]};d.ui.sel='ForearmR';d.setP('jit',d.P.jit)}"%D); g.settle()
chk('two moved points to start', len(g.ev(D+".P.pts"))==2)
g.click('#resetPart'); g.settle()
p=g.ev(D+".P.pts")
chk('the forearm\'s moved point is back', 'ForearmR:max.2' not in p, p)
chk('the head\'s moved point stays', 'Head:max.2' in p, p)
errs=[e for e in g.errs if 'flatShading' not in e and 'ERR_FAILED' not in e and 'GPU stall' not in e]
chk('no errors', not errs, errs[:3])
g.close()
done()
