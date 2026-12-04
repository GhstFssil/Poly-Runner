# Apply Pasted Settings: out-of-range pasted settings are held to their limits, a bad colour keeps the default, unknown keys are dropped, stage times stay in order, and the model builds
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
D="document.getElementById('rigHost').__rigdbg()"
g=Rig(draw=False); g.open()
DEF=json.loads(g.ev("JSON.stringify(%s.DEF)"%D))
bad={'Shin.len':0,'sides':1e9,'m.jump.3.t':0.05,'m.jump.5.t':0.02,'cSuit':'banana','stat.grip':-4,'runF.dur':-2,'nonsense':5}
g.ev("(s)=>{var R=document.getElementById('rigHost').shadowRoot;R.querySelector('#json').value=s;R.querySelector('#applyJson').click()}", json.dumps(bad))
chk('the paste is applied', until(g.pg, "()=>/^Applied \\d+ settings to Molly/.test(%s.textContent)"%g.q('#status'), 5000), g.status())
chk('7 of the 8 keys count', g.status().startswith('Applied 7 settings'), g.status())
held={'Shin.len':0.5,'sides':48,'cSuit':DEF['cSuit'],'runF.dur':0.05,'nonsense':None,'stat.grip':None}   # v213's limits
got={k:g.P(k) for k in held}
chk('each is held to its limit, the bad colour keeps the default, unknown keys are dropped', got==held, {k:got[k] for k in held if got[k]!=held[k]})
t=[g.P('m.jump.%d.t'%i) for i in range(8)]
chk('the jump\'s stage times stay in order', all(t[i]<t[i+1] for i in range(7)), t)
until(g.pg, "()=>!%s.isDirty()"%D, 15000); m=g.mesh()
chk('the model builds without broken points', m['nan']==0 and m['wnan']==0, m)
chk_errors(g, 'GPU stall')
done(g)
