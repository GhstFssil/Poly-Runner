# Rig Editor Draw: fits a hair lock's own Length, Extra Curl and Angle to a stroke started on its root; it poses her at Rest and gives the old
# pose back when turned off. (Stretch and its Length dots were removed 2026-11-30: there is no Stretch button.)
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import sys, os, math
from rig import *
g=Rig(w=1100,h=800,draw=False); g.open()
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
D="document.getElementById('rigHost').__rigdbg()"
def stage(): return g.ev("()=>{var r=%s.querySelector('#stage').getBoundingClientRect();return [r.left,r.top]}"%R)
def drag(pts, button='left'):
    m=g.pg.mouse; m.move(pts[0][0],pts[0][1]); m.down(button=button)
    for p in pts[1:]: m.move(p[0],p[1],steps=3)
    m.up(button=button); g.pg.wait_for_timeout(900)
mode0=g.ev(D+".ui.mode"); sx,sy=stage()
chk('no Stretch button', g.ev("()=>!%s.querySelector('#tools button[data-t=\"stretch\"]')"%R))
g.ev(D+".pickLock('lock1')"); g.pg.wait_for_timeout(900)
# the lock's centre line sits inside the lock built on the model
r=g.ev("""()=>{var d=%s,lk=d.hairLocks().filter(function(l){return l.i==='lock1'})[0],L=d.lockData('lock1'),c=lk.path({len:L.len,curl:L.curl,ang:L.ang}),m=d.sk,
  r0=d.ranges.Hair[0],V=[],i,worst=0;for(i=r0+lk.t0*3;i<r0+lk.t1*3;i++)V.push(m.boneTransform(i,new THREE.Vector3()).applyMatrix4(m.matrixWorld));
  c.forEach(function(p){var w=new THREE.Vector3(p[0],p[1],p[2]).applyMatrix4(d.bones.Head.matrixWorld),b=1e9;V.forEach(function(v){b=Math.min(b,v.distanceTo(w));});worst=Math.max(worst,b);});return worst}"""%D)
chk('the lock\'s centre line runs inside the built lock (within 2 cm)', r<.02, r)
# Draw: a stroke traced along lock13 (lock1's mirror copy) with known changes is fitted back to lock13 alone
g.click('#tools button[data-t="draw"]',600)
chk('Draw on: posed at Rest', g.ev(D+".ui.mode")=='rest' and g.ev(D+".tool()")=='draw')
g.click('#views button[data-v="tq"]',600)
tgt={'len':9.5,'curl':110,'ang':20}
pts=g.ev("""(o)=>{var d=%s,lk=d.hairLocks().filter(function(l){return l.i==='lock13'})[0],r=document.getElementById('rigHost').shadowRoot.querySelector('#stage').getBoundingClientRect(),c=lk.path(o),out=[];
  d.rigRoot.updateMatrixWorld(true);for(var j=0;j+1<c.length;j++)for(var f=0;f<4;f++){var p=[0,1,2].map(function(q){return c[j][q]+(c[j+1][q]-c[j][q])*f/4}),v=new THREE.Vector3(p[0],p[1],p[2]).applyMatrix4(d.bones.Head.matrixWorld).project(d.camera);
  out.push([r.left+(v.x+1)/2*r.width,r.top+(1-v.y)/2*r.height]);}var e=c[c.length-1],v=new THREE.Vector3(e[0],e[1],e[2]).applyMatrix4(d.bones.Head.matrixWorld).project(d.camera);out.push([r.left+(v.x+1)/2*r.width,r.top+(1-v.y)/2*r.height]);return out}"""%D, tgt)
g.ev("()=>{var d="+D+",L=d.lockData('lock13');L.len=6;L.curl=0;L.ang=0;d.setP('hairVol',d.P.hairVol)}"); g.pg.wait_for_timeout(900)
cam0=g.ev(D+".camera.position.toArray()")
import time; t0=time.time(); drag(pts); dt=time.time()-t0
last=g.ev(D+".drawLast()")
got=g.ev("()=>JSON.parse(JSON.stringify("+D+".lockData('lock13')))"); l1=g.ev("()=>JSON.parse(JSON.stringify("+D+".lockData('lock1')))")
chk('the stroke is fitted to lock13, close on screen; lock1 unchanged', last and last['i']=='lock13' and last['rms']<4 and l1['curl']==0, last)
chk('the fitted changes are near the ones traced', abs(got['len']-9.5)<1.5 and abs(got['curl']-110)<35 and abs(got['ang']-20)<12, got)
chk('drawing does not turn the view; the lock is selected', g.ev(D+".camera.position.toArray()")==cam0 and g.ev(D+".ui.lock")=='lock13')
chk('the fit is quick (under 400 ms)', last['ms']<400, last['ms'])
drag([[sx+40,sy+60],[sx+120,sy+90]])
chk('a stroke away from any root changes nothing and says why', 'leaves the cap' in g.status() and g.ev("()=>"+D+".lockData('lock13').curl")==got['curl'], g.status())
drag([[sx+300,sy+300],[sx+420,sy+320]],'right')
chk('right-drag turns the view while Draw is on', g.ev(D+".camera.position.toArray()")!=cam0)
g.click('#pages button[data-pg="mobs"]',1500)
chk('the Mobs page turns the tools off', g.ev(D+".tool()") is None)
errs=[e for e in g.errs if not e.startswith('C:')]
chk('no page errors', not errs, errs[:3])
print('ALL PASS' if ok else 'SOME FAILED')
g.close()
