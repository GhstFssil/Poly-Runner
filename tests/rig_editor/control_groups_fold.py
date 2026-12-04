# Rig Editor: the selected part's control groups fold (Collapse All / Open All, or one at a time), and which are open is remembered (rigFold)
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import sys, os
from rig import *
g=Rig(w=1100,h=800,draw=False); g.open()
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
def opens(): return g.ev("()=>Array.prototype.map.call(%s.querySelectorAll('.editor details.fold'),function(d){return d.open?1:0})"%R)
o=opens()
chk('seven groups, all open at first', len(o)==7 and all(o), o)
g.click('#foldAll',300); chk('Collapse All folds every group', not any(opens()), opens())
hs=g.ev("()=>{var e=%s.querySelector('#rSize input');return e?(e.checkVisibility()?1:0):-1}"%R); chk('a folded group hides its sliders', hs==0, hs)
g.click('#openAll',300); chk('Open All opens every group', all(opens()))
g.click('details.fold[data-f="bulges"] > summary',300)
chk('one group folds on its own', opens()==[1,1,1,1,1,0,1], opens())
g.click('#chips .chip[data-id="Head"]',600)
chk('it stays folded on another part', opens()[5]==0 and g.ev("()=>%s.querySelector('#partTitle').textContent"%R)!='')
g.pg.reload(); g.pg.wait_for_timeout(6000); g.open()
chk('remembered after a reload', opens()[5]==0, opens())
g.click('#openAll',200)
g.close()
print('ALL PASS' if ok else 'SOME FAILED')
