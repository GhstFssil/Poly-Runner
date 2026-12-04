# Stage times: an animation's stage times stay in order when one is dragged or typed past its neighbour, and the preview follows the stage being set
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
D="document.getElementById('rigHost').__rigdbg()"
def ts(): return [g.P('m.slide.%d.t'%i) for i in range(6)]
def ordered(t): return all(t[i]<t[i+1] for i in range(len(t)-1)) and t[0]>=0 and t[-1]<=1

g=Rig(draw=False); g.open()
g.click('#modes2 [data-m="slide"]')
until(g.pg, "%s.querySelectorAll('#animStages .chip').length>2"%R)
g.ev(R+".querySelectorAll('#animStages .chip')[2].click()")
t0=ts()
chk('the slide\'s stage times start in order', ordered(t0), t0)
g.slide('m.slide.2.t',0.99)
chk('stage 2 dragged past stage 3 stops short of it', ts()[2]==0.7, ts())
chk('the preview follows stage 2', until(g.pg, "%s.ui.phase===0.7"%D, 3000), g.ev(D+".ui.phase"))
g.slide('m.slide.3.t',0.0)
chk('stage 3 dragged below stage 2 stops just after it', ts()[3]==0.71, ts())
chk('all still in order', ordered(ts()), ts())
g.click('#resetAnim')
chk('Reset This Animation puts them back', until(g.pg, "([d,t])=>[0,1,2,3,4,5].every(function(i){return eval(d).P['m.slide.'+i+'.t']===t[i]})", arg=[D,t0], ms=3000), ts())
g.typed('m.slide.3.t',5)
chk('stage 3 typed at 5% is held just after stage 2', ts()[3]==round(t0[2]+0.01,2), ts())
chk('all still in order', ordered(ts()), ts())
chk_errors(g, 'GPU stall')
done(g)
