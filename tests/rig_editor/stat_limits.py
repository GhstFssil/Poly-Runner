# Stat limits: a value typed past a stat's range is held to its limit, the model still builds without broken points, a 0 duration doesn't break the preview, and held hearts reach the game
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
D="document.getElementById('rigHost').__rigdbg()"
BUILT="()=>!%s.isDirty()"%D
FINITE="(function(){var b=%s.bones;for(var k in b){var q=b[k].quaternion;if(!isFinite(q.x+q.y+q.z+q.w))return false;}return isFinite(%s.ui.phase)})()"%(D,D)
def put(k, v):
    g.typed(k, v); until(g.pg, BUILT); return g.P(k)

g=Rig(draw=False); g.open()
g.click('#chips [data-id="Foot"]')
# limits as they were on v213
for k,v,held in [('Foot.len',0,0.5),('Foot.dia',0,0.2),('Foot.depth',0,0.02),('Foot.peak',0,0.005),('Foot.cS',-5,0.05),('Foot.tE',0,0.005)]:
    p=put(k,v); m=g.mesh()
    chk('%s typed %s is held at %s'%(k,v,held), p==held and m['nan']==0 and m['wnan']==0, (p,m))
g.click('#resetPart'); until(g.pg, BUILT)
for k,v,held in [('sides',1e7,48),('scale',0,0.05),('sides',2.4,5)]:
    p=put(k,v); m=g.mesh()
    chk('%s typed %s is held at %s'%(k,v,held), p==held and m['nan']==0, (p,m))
chk('rings has no box to type into', g.typed('rings',1e9)=='norow')
put('sides',8); put('scale',1)

g.click('#modes [data-m="run"]')
chk('run duration 0 is held at 0.05', put('runM.dur',0)==0.05)
chk('and the preview stays whole', until(g.pg, FINITE, 3000))
put('runM.dur',0.8)
chk('back to 0.8: still whole', g.ev(FINITE))
g.click('#resetAnim')

g.ev(g.q('#statBox')+".open=true")
chk('hearts 500 is held at 12', put('stat.hearts',500)==12)
chk('top speed -5 is held at 1', put('stat.top',-5)==1)
g.click('#resetStats'); put('stat.hearts',500)
g.click('#rigClose')
chk('the game shows 12 hearts', until(g.pg, "document.getElementById('hearts').children.length===12", 5000), g.ev("document.getElementById('hearts').children.length"))
chk_errors(g, 'GPU stall')
done(g)
