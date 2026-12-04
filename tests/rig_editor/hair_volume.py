# Hair Volume (Rig Editor): the hair cap's edge stays welded to the head and only its inside swells. The same patches are built at every volume,
# the hair locks don't move, some cap triangles join an unmoved edge point to a moved one (the weld), and the crown rises with the volume.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import sys, os
from rig import *
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
D="document.getElementById('rigHost').__rigdbg()"
# the Hair part's triangles before the first hair lock (the hair cap), as rounded corner keys
TRIS="""()=>{var d=%s,p=d.sk.geometry.attributes.position.array,h=d.ranges.Hair[0],t1=d.hairLocks()[0].t0,o=[];
  for(var t=0;t<t1;t++){var tri=[];for(var k=0;k<3;k++){var v=h+3*t+k;tri.push([Math.round(p[3*v]*2e3),Math.round(p[3*v+1]*2e3),Math.round(p[3*v+2]*2e3)].join(','));}o.push(tri);}return o;}"""%D
LOCK="()=>{var d=%s,p=d.sk.geometry.attributes.position.array,h=d.ranges.Hair[0],l=d.hairLocks()[0],o=[];for(var v=h+3*l.t0;v<h+3*l.t1;v++)o.push(Math.round(p[3*v]*2e3),Math.round(p[3*v+1]*2e3),Math.round(p[3*v+2]*2e3));return o;}"%D
def setP(k,v,w=900): g.ev("([k,v])=>%s.setP(k,v)"%D,[k,v]); g.pg.wait_for_timeout(w)
g=Rig(w=900,h=700); g.open()
t1=g.ev(TRIS); l1=g.ev(LOCK)
setP('hairVol',1.5); t2=g.ev(TRIS); l2=g.ev(LOCK)
chk('same triangles at volume 1.5', len(t1)==len(t2), (len(t1),len(t2)))
chk('the hair locks stay put', l1==l2)
p1=set(k for t in t1 for k in t); 
moved=[i for i,(a,b) in enumerate(zip(t1,t2)) if a!=b]
weld=[i for i in moved if any(k in p1 for k in t2[i]) and any(k not in p1 for k in t2[i])]
chk('some cap triangles moved', len(moved)>10, len(moved))
chk('the cap edge is welded: moved triangles that keep an edge point on the head', len(weld)>=6, len(weld))
top=lambda T: max(int(k.split(',')[1]) for t in T for k in t)
chk('the crown rises', top(t2)>top(t1)+5, (top(t1),top(t2)))
setP('hairVol',1); chk('back to volume 1 builds the same', g.ev(TRIS)==t1)
m=g.mesh(); chk('mesh sound', m['nan']==0 and m['wnan']==0, m)
errs=[e for e in g.errs if 'flatShading' not in e and 'ERR_FAILED' not in e and 'GPU stall' not in e]
chk('no errors', not errs, errs[:3])
g.close()
print('ALL PASS' if ok else 'SOME FAILED'); sys.exit(0 if ok else 1)
