# Rig Editor Draw with ringlets on: the centre line Draw fits a stroke to is the built lock's, which hangs straight below the head's widest line
# (it used to go on wrapping under the head, so the fitted Length, Extra Curl and Angle drew a lock that did not follow the stroke)
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g=Rig(w=1100,h=800,draw=False); g.open()
D="document.getElementById('rigHost').__rigdbg()"
# Ringlet Width 0: the strand runs along the centre line itself, so every point of that line should be on the built lock
g.ev("()=>{var d=%s,L=d.lockData('lock1');L.len=30;L.curl=0;L.ang=0;d.setP('hair.ringW',0);d.setP('hair.ring',1.5)}"%D); g.settle()
r=g.ev("""()=>{var d=%s,lk=d.hairLocks().filter(function(l){return l.i==='lock1'})[0],c=lk.path({len:30,curl:0,ang:0}),m=d.sk,
  r0=d.ranges.Hair[0],V=[],i,worst=0;for(i=r0+lk.t0*3;i<r0+lk.t1*3;i++)V.push(m.boneTransform(i,new THREE.Vector3()).applyMatrix4(m.matrixWorld));
  c.forEach(function(p){var w=new THREE.Vector3(p[0],p[1],p[2]).applyMatrix4(d.bones.Head.matrixWorld),b=1e9;V.forEach(function(v){b=Math.min(b,v.distanceTo(w));});worst=Math.max(worst,b);});return worst}"""%D)
chk('a ringlet\'s trial centre line runs along the built lock (within 2 cm)', r<.02, r)
errs=[e for e in g.errs if not e.startswith('C:')]
chk('no page errors', not errs, errs[:3])
done()
g.close()
