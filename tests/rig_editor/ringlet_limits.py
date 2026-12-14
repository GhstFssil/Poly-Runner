# Ringlet limits: a pasted Ringlet Turns or Ringlet Width far past its slider is held to a working value (24 turns, 20x width; below: 0 and 0.05), so the model still builds in seconds without broken points (unheld, 10000 turns took over a minute and 1.4 million triangles)
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
D="document.getElementById('rigHost').__rigdbg()"
g=Rig(draw=False); g.open()
def paste(o):
    g.ev("(s)=>{var R=document.getElementById('rigHost').shadowRoot;R.querySelector('#json').value=s;R.querySelector('#applyJson').click()}", json.dumps(o))
    return until(g.pg, "()=>!%s.isDirty()"%D, 20000)
chk('Molly has hair locks to wind', g.ev("%s.P.locks.length"%D)>0)
chk('a huge paste rebuilds in under 20 s', paste({'hair.ring':1e4,'hair.ringW':1e4}), g.mesh())
chk('both are held to their most', (g.P('hair.ring'),g.P('hair.ringW'))==(24,20), (g.P('hair.ring'),g.P('hair.ringW')))
m=g.mesh()
chk('the model builds without broken points, at a sane size', m['nan']==0 and m['wnan']==0 and m['tris']<200000, m)
paste({'hair.ring':-5,'hair.ringW':-5})
chk('below their range both are held to their least', (g.P('hair.ring'),g.P('hair.ringW'))==(0,0.05), (g.P('hair.ring'),g.P('hair.ringW')))
chk_errors(g, 'GPU stall')
done(g)
