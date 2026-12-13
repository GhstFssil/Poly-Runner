# Chunk streaming: moved far off, the Ground Chunks (100 x 100) build one a frame, the one under her first and then nearest first; those out of range drop out; two chunks meet with no seam (the same heights along their shared edge)
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import sys, math

from rig import *
html=sys.argv[1] if len(sys.argv)>1 else HTML
g=Rig(w=480,h=320,draw=False,html=html); pg=g.pg
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
pg.evaluate("j=>__sbStart(j)",{'width':12,'pieces':[{'t':'straight','len':3000}],'objects':[{'type':'hill','id':1,'x':200,'z':-2430,'radius':80,'height':25,'surface':'grass'}]}); ticks(pg, 0.5)
TILES="()=>{var o=[];__T().scene.children.forEach(function(m){if(m.userData&&m.userData.ci!==undefined)o.push([m.userData.ci,m.userData.cj])});return o}"
# far down the path, on flat ground (so she stands still), beside the hill; each frame, the Ground Chunks there
before=pg.evaluate("()=>{var b=("+TILES+")();__pos(30,__gH(30,-2430)+1,-2430);__st({vy:0,speed:0});window.__tl=[];(function f(){__tl.push(("+TILES+")());if(__tl.length<40)requestAnimationFrame(f)})();return b}")   # the chunks before the move, taken in the same step so no frame builds one in between
until(pg, "()=>__tl.length>=40", 20000)
tl=pg.evaluate("__tl"); x,z=pg.evaluate("[__dbg().x,__dbg().z]")
order=[]; seen=set(map(tuple,before))
for fr in tl:
    for t in map(tuple,fr):
        if t not in seen: seen.add(t); order.append(t)
def dist(t): return math.hypot((t[0]+0.5)*100-x,(t[1]+0.5)*100-z)
under=(math.floor(x/100),math.floor(z/100))
chk('new Ground Chunks build at her new place (%d in 40 frames)'%len(order), len(order)>=5)
chk('the chunk under her %s builds first (first: %s)'%(under,order[:1]), order[:1]==[under])
ds=[dist(t) for t in order]
chk('then nearest first (distances %s)'%[round(d) for d in ds[:8]], all(ds[i]<=ds[i+1]+1e-6 for i in range(len(ds)-1)))
far=[t for t in map(tuple,tl[-1]) if abs((t[1]+0.5)*100-z)>1500]
chk('the chunks round the start have dropped out (%d of %d left more than 1500 away)'%(len(far),len(before)), not far)
# seams: chunks (1,-25) and (2,-25) meet at x 200, through the hill's middle: their vertices on that edge stand at the same heights
pg.evaluate("__chunks(__dbg().x,__dbg().z)")
E=pg.evaluate("""u=>{var A={},B={},v=new (__T().THREE.Vector3)(),ex=(u[0]+1)*100;__T().scene.children.forEach(function(m){var d=m.userData;if(!d||d.ci===undefined||d.cj!==u[1]||(d.ci!==u[0]&&d.ci!==u[0]+1))return;var p=m.geometry.attributes.position;for(var i=0;i<p.count;i++){v.fromBufferAttribute(p,i).applyMatrix4(m.matrixWorld);if(Math.abs(v.x-ex)<1e-3)(d.ci===u[0]?A:B)[v.z.toFixed(2)]=v.y}});var n=0,w=0,t=-1e9;for(var k in A)if(k in B){n++;w=Math.max(w,Math.abs(A[k]-B[k]));t=Math.max(t,A[k])}return [n,w,t]}""",[1,-25])
chk('the two chunks across the hill share their edge (%d shared points up to %.1f high, biggest height gap %.4f)'%(E[0],E[2],E[1]), E[0]>=5 and E[2]>10 and E[1]<1e-3)   # 5: one every 25 along the edge
done(g)
