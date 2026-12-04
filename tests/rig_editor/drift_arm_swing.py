# Rig Editor drift: Arm Swing (dA.swingL / dA.swingR) scales each arm's run swing; 0 holds that arm still, the other keeps swinging; drifting right mirrors it
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import sys, os
from rig import *
import json
SHIP=json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),'src','data','molly-settings.json')))
g=Rig(w=1100,h=800,draw=False); g.open()
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
D="document.getElementById('rigHost').__rigdbg()"
def spread(mode, bone):   # how far a bone's rotation moves over a cycle (radians)
    return g.ev("""([m,b])=>{var d=%s,qs=[];for(var i=0;i<12;i++){var o=d.poseFor(m,i/12*2*Math.PI);qs.push(o[b].q.clone());}
      var mx=0;qs.forEach(function(a){qs.forEach(function(c){mx=Math.max(mx,a.angleTo(c));});});return mx;}"""%D, [mode,bone])
chk('defaults are the shipped ones (built-in 1, her run)', g.P('dA.swingL')==SHIP.get('dA.swingL',1) and g.P('dA.swingR')==SHIP.get('dA.swingR',1))
g.ev("()=>{var d=%s;d.setP('dA.swingL',1);d.setP('dA.swingR',1);}"%D); g.pg.wait_for_timeout(600)
L0=spread('drift','ShoulderL'); R0=spread('drift','ShoulderR')
chk('at 1 both arms swing', L0>0.2 and R0>0.2, (L0,R0))
g.click('#modes2 button[data-m="drift"]',600)
chk('the Drift page has the two Arm Swing rows', g.ev("()=>!!%s.querySelector('#s_dA_swingL')&&!!%s.querySelector('#s_dA_swingR')"%(R,R)))
g.typed('dA.swingL',0,400)
chk('Left Arm Swing 0: the left arm is still (shoulder and elbow)', spread('drift','ShoulderL')<1e-4 and spread('drift','ElbowL')<1e-4, (spread('drift','ShoulderL'),spread('drift','ElbowL')))
chk('the right arm still swings', abs(spread('drift','ShoulderR')-R0)<1e-4)
g.typed('dA.swingR',0.5,400)
chk('Right Arm Swing 0.5: about half the swing', abs(spread('drift','ShoulderR')/R0-.5)<.05, spread('drift','ShoulderR')/R0)
g.typed('dA.swingL',9,300); chk('a value past the slider is held to 5', g.P('dA.swingL')==5, g.P('dA.swingL'))
g.typed('dA.swingL',0,300)
m=g.mesh(); chk('the model still builds', m.get('nan',1)==0, m)
chk('no page errors', not [e for e in g.errs if not e.startswith('C:')], g.errs[:3])
g.close()
print('ALL PASS' if ok else 'SOME FAILED')
