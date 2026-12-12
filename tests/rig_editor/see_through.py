# See-through (Rig Editor): the switch draws a part faint (its own material group, dashed chip), clicks on it go through to the part under it, it is remembered (rigSee) and turns off again
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
D="document.getElementById('rigHost').__rigdbg()"
# a screen spot on the Hair: of the Hair triangles whose centre the click's own ray (camera through that pixel) picks as Hair, the one largest on screen;
# with the camera's place and a point on that ray, for pickRay
SPOT="""()=>{var d=%s,m=d.sk,r=d.ranges.Hair,b=d.renderer.domElement.getBoundingClientRect(),best=null,ba=0,i,k,v,c,q,a,x,y,ndc,rc=new THREE.Raycaster();m.updateMatrixWorld(true);
  for(i=r[0];i<r[0]+r[1];i+=3){q=[];c=new THREE.Vector3();for(k=0;k<3;k++){v=m.boneTransform(i+k,new THREE.Vector3()).applyMatrix4(m.matrixWorld);c.add(v);q.push(v.project(d.camera));}
    a=Math.abs((q[1].x-q[0].x)*(q[2].y-q[0].y)-(q[2].x-q[0].x)*(q[1].y-q[0].y));if(a<=ba)continue;
    c.multiplyScalar(1/3).project(d.camera);x=Math.round(b.left+(c.x+1)/2*b.width);y=Math.round(b.top+(1-c.y)/2*b.height);
    ndc=new THREE.Vector2((x-b.left)/b.width*2-1,-((y-b.top)/b.height)*2+1);rc.setFromCamera(ndc,d.camera);
    if(d.pickRay(rc.ray.origin.toArray(),rc.ray.at(1,new THREE.Vector3()).toArray())!=='Hair')continue;
    ba=a;best={x:x,y:y,cam:rc.ray.origin.toArray(),c:rc.ray.at(1,new THREE.Vector3()).toArray()};}
  return best}"""%D
def faint(): return g.ev("()=>{var d=%s,r=d.ranges.Hair;return d.groups().filter(function(q){return q[2]===1}).map(function(q){return [q[0],q[1]]})}"%D)
def chip(): return g.ev("()=>%s.querySelector('#chips .chip[data-id=\"Hair\"]').classList.contains('faint')"%R)
def pressed(): return g.ev(g.q('#seeThru')+".getAttribute('aria-pressed')")

g=Rig(draw=False); g.open()
if g.ev(D+".ui.playing"): g.click('#play')       # paused, so she holds still between finding the spot and clicking it
g.click('#chips .chip[data-id="Hair"]')
chk('off at first: no faint parts', faint()==[] and pressed()=='false' and not chip(), (faint(), pressed(), chip()))
s=g.ev(SPOT)
chk('a spot on the Hair is found', s is not None)
chk('a ray to the nearest hair picks the Hair', g.ev("a=>%s.pickRay(a[0],a[1])"%D, [s['cam'], s['c']])=='Hair')
g.click('#chips .chip[data-id="UpperTorso"]')
g.pg.mouse.click(s['x'], s['y']); g.settle()
chk('a click there selects the Hair', g.ev(D+".ui.sel")=='Hair', g.ev(D+".ui.sel"))

g.click('#chips .chip[data-id="Hair"]')
g.click('#seeThru')
hr=g.ev(D+".ranges.Hair")
chk('See-through draws the Hair alone with the faint material', faint()==[[hr[0],hr[1]]], (faint(), hr))
chk('the button shows on, the chip dashed', pressed()=='true' and chip(), (pressed(), chip()))
chk('the status says so', g.status()=='Hair is see-through: clicks go through it.', g.status())
under=g.ev("a=>%s.pickRay(a[0],a[1])"%D, [s['cam'], s['c']])
chk('the same ray goes through to another part', under not in (None, 'Hair'), under)
g.click('#chips .chip[data-id="UpperTorso"]')
g.pg.mouse.click(s['x'], s['y']); g.settle()
chk('a click there no longer selects the Hair', g.ev(D+".ui.sel")==under, (g.ev(D+".ui.sel"), under))
chk('kept in this browser (rigSee)', g.ev("()=>JSON.parse(localStorage.getItem('rigSee')||'{}').Hair")==1)
chk('never a stat', g.ev("()=>!/seeThru|rigSee/.test(JSON.stringify(%s.P))"%D))

g.pg.reload(); ready(g.pg); g.open()
chk('remembered after a reload', faint()==[[hr[0],hr[1]]] and chip(), (faint(), chip()))
g.click('#chips .chip[data-id="Hair"]')
chk('the button shows on for the Hair', pressed()=='true', pressed())
g.click('#seeThru')
chk('pressed again: solid, chip plain, nothing kept', faint()==[] and pressed()=='false' and not chip() and g.ev("()=>localStorage.getItem('rigSee')")=='{}', (faint(), pressed(), chip()))
chk('the status says so', g.status()=='Hair is solid again.', g.status())
chk_errors(g, 'GPU stall')
done(g)
