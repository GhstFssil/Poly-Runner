# Leg Twist: (tL / tR) turns each leg round the thigh's own length at the hip, + toes out, in every animation;
# the knee stays put; the other leg is untouched; all twists load as 0; the game's mirror swaps them.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys
from rig import *
g=Rig(w=1100,h=760); g.open(); pg=g.pg; bad=[]
D="document.getElementById('rigHost').__rigdbg()"
def setmode(m, page_btn='#modes'):
    g.ev("m=>document.getElementById('rigHost').shadowRoot.querySelector('#modes [data-m=\"'+m+'\"],#modes2 [data-m=\"'+m+'\"]').click()",m); pg.wait_for_timeout(400)
    g.ev("()=>{var d=%s;d.ui.playing=false;d.ui.phase=0.37}"%D); pg.wait_for_timeout(250)
def legs():   # per leg: knee position, foot direction and the thigh's axis (hip minus knee), in the rig's own frame
    return g.ev("""()=>{var d=%s,R=d.rigRoot,o={};R.updateMatrixWorld(true);var rq=R.getWorldQuaternion(new THREE.Quaternion()).invert();['L','R'].forEach(function(S){
      var k=d.bones['Knee'+S].getWorldPosition(new THREE.Vector3()),h=d.bones['Hip'+S].getWorldPosition(new THREE.Vector3());R.worldToLocal(k);R.worldToLocal(h);
      var q=d.bones['Ankle'+S].getWorldQuaternion(new THREE.Quaternion()),f=new THREE.Vector3(0,0,1).applyQuaternion(rq.clone().multiply(q));
      o[S]={k:k.toArray(),f:f.toArray(),ax:h.sub(k).normalize().toArray()};});return o;}"""%D)
def turn(a,b,u):   # signed angle (deg) from foot a to foot b round the axis u
    import math
    cr=[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
    return math.degrees(math.atan2(sum(x*y for x,y in zip(u,cr)), sum(x*y for x,y in zip(a,b))-sum(x*y for x,y in zip(a,u))*sum(x*y for x,y in zip(b,u))))
def setk(k,v):
    for kk in (['m.jump.%d.%s'%(i,k[-2:]) for i in range(7)] if k.startswith('m.jump.*') else [k]): g.ev("a=>{var d=%s;d.setP(a[0],a[1])}"%D,[kk,v])
    pg.wait_for_timeout(300)
dist=lambda a,b: sum((x-y)**2 for x,y in zip(a,b))**.5
fresh=[g.P(k) for k in ('runM.tL','idle.tR','step.tL','m.jump.2.tL','m.fall.0.tR','dA.tL','comet.ho.tL','brass.cl.tR')]
print('fresh',fresh)
if fresh!=[0]*8: bad.append(('not 0 on load',fresh))
def case(name, mode, key, page_btn='#modes'):
    setmode(mode, page_btn); a=legs(); setk(key,30); b=legs(); setk(key,0)
    S=key[-1]; O='R' if S=='L' else 'L'; out=1 if S=='L' else -1
    dy=turn(a[S]['f'],b[S]['f'],a[S]['ax'])
    r=(name, 'turn', round(dy,1), 'knee moved', round(dist(a[S]['k'],b[S]['k']),5), 'other foot', round(dist(b[O]['f'],a[O]['f']),5))
    print(*r)
    if mode=='idle' and (b[S]['f'][0]-a[S]['f'][0])*a[S]['k'][0]<=0: bad.append((name,'toes not out'))
    if not (abs(dy*out-30)<0.5 and dist(a[S]['k'],b[S]['k'])<1e-4 and dist(b[O]['f'],a[O]['f'])<1e-5): bad.append(r)
case('idle','idle','idle.tL'); case('mid run','run','runM.tR'); case('fast run','runF','runF.tL'); case('sidestep','step','step.tR')
case('jump','jump','m.jump.*.tL'); case('jump R','jump','m.jump.*.tR'); case('drift','drift','dA.tL')
g.click('#pages button[data-pg="comet"]',1500); case('comet hover','cHover','comet.ho.tL','#modes2')
g.click('#pages button[data-pg="brass"]',1500); case('brass armor','bArmor','brass.ai.tR','#modes2')
rows=g.ev("()=>[...document.getElementById('rigHost').shadowRoot.querySelectorAll('#animSec label, #animSec .lab, #animSec')].map(e=>e.textContent).join(' ')")
if 'Left Leg Twist' not in rows or 'Right Leg Twist' not in rows: bad.append('no Leg Twist rows')
mir=pg.evaluate("window.__cometMirror({tL:5,tR:-7})"); print('mirror',mir)
if mir.get('tL')!=-7 or mir.get('tR')!=5: bad.append(('mirror',mir))
errs=[e for e in g.errs if 'flatShading' not in e and 'ERR_FAILED' not in e and 'GPU stall' not in e]
chk('Leg Twist turns only that foot, round the thigh, + toes out, in every animation; Comet mirrors it', not bad, bad[:4])
chk('no page errors', not errs, errs[:3]); done(g)
