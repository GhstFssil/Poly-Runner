# Reset All on Molly's page: Molly's stats go back to the defaults but the mobs' stats (their own page has the reset) stay
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g=Rig(draw=False); g.open()
was=float(g.P('mn.min.scale')); g.typed('mn.min.scale',1.7)
g.click('#resetAll')
chk('the mobs keep their typed scale', abs(float(g.P('mn.min.scale'))-1.7)<1e-6, g.P('mn.min.scale'))
chk('and it is still saved', abs(g.ev("JSON.parse(localStorage.getItem('runnerRig2'))['mn.min.scale']")-1.7)<1e-6)
chk_errors(g, 'GPU stall')
done(g)
