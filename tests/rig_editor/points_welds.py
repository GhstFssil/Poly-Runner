# Rig Editor point editing, stage 6 (2026-12-01): the hip and shoulder welds' own stats (Body Cut Back, Limb Cut Back, Cut Tilt, Bridge Bulge, Bridge Rows;
# 0 changes nothing: fu/points1.py) and their points: the cut edges and the bridge rows get lasting IDs under the limb (<limb key>:weld.<row>@<angle>), and the
# Points tool's edits, added / deleted points and Ctrl+R / Ctrl+L work on them. The skin stays closed at the hips throughout.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import sys, os, json
from rig import *
g=Rig(w=1100,h=800,draw=False); g.open()
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
D="document.getElementById('rigHost').__rigdbg()"
def wait(ms=900): g.pg.wait_for_timeout(ms)
def setp(pts, ops): g.ev("a=>{var d=%s;d.P.pts=a[0];d.P.ptOps=a[1];d.setP('jit',d.P.jit)}"%D, [pts,ops]); wait()
def stats(c): g.ev("c=>{var d=%s;for(var k in c)d.setP(k,c[k]);}"%D, c); wait()
# open edges / edges with more than two facets over a set of parts (the welded skin must stay closed)
MAN="""(ids)=>{var d=%s,a=d.sk.geometry.attributes.position.array,E={},open=0,bad=0,R=d.ranges_();
  function key(i){return Math.round(a[i*3]*2e5)+','+Math.round(a[i*3+1]*2e5)+','+Math.round(a[i*3+2]*2e5);}
  ids.forEach(function(id){var r=R[id];for(var v=r[0];v<r[0]+r[1];v+=3){for(var e=0;e<3;e++){var p=key(v+e),q=key(v+(e+1)%%3);if(p===q)continue;var k=p<q?p+'|'+q:q+'|'+p;E[k]=(E[k]||0)+1;}}});
  for(var k in E){if(E[k]===1)open++;else if(E[k]!==2)bad++;}return [open,bad];}"""%D
HIPS=['LowerTorso','Thigh']
def weldIds(seg='Thigh'): return sorted(k for k in g.ev("s=>Object.keys(%s.ptv()[s]||{})"%D, seg) if ':weld.' in k)
def vpos(seg,id): return g.ev("a=>{var d=%s,i=d.ptv()[a[0]][a[1]],p=d.sk.geometry.attributes.position;return i===undefined?null:[p.getX(i),p.getY(i),p.getZ(i)]}"%D,[seg,id])
def ntri(): return g.ev("()=>%s.sk.geometry.attributes.position.count/3"%D)
def dist(a,b): return sum((x-y)**2 for x,y in zip(a,b))**.5

g.click('#pages button[data-pg="molly"]',2500); setp({},[])
chk('hips closed at defaults', g.ev(MAN,HIPS)==[0,0], g.ev(MAN,HIPS))
W=weldIds(); WA=weldIds('UpperArm')
rows=lambda L: sorted(set(k.split(':weld.')[1].split('@')[0] for k in L))
chk('hip weld points: both cut edges, both sides', rows(W)==['b','l'] and any(k.startswith('ThighL:') for k in W) and any(k.startswith('ThighR:') for k in W), (len(W), rows(W)))
chk('shoulder weld points too', rows(WA)==['b','l'], (len(WA), rows(WA)))
chk('weld points have places with no edits (PTPOS)', all(g.ev("i=>!!%s.ptpos()[i]"%D, k) for k in W[:20]))
setp({},[]); chk('IDs last over a rebuild', weldIds()==W)
nL=len([k for k in W if k.startswith('ThighL:')]); nR=len([k for k in W if k.startswith('ThighR:')])
nC=len([k for k in W if k.startswith('ThighL:') and abs(g.ev("i=>%s.ptpos()[i][0]"%D,k))<1e-6])
chk('left and right hips have as many weld points (the centre line\'s are the left\'s)', nL-nC==nR, (nL,nC,nR))

# Bridge Rows and Bridge Bulge
t0=ntri(); stats({'wHip.rows':2})
W2=weldIds(); chk('Bridge Rows 2: rows r1 and r2', rows(W2)==['b','l','r1','r2'], rows(W2)); chk('more facets', ntri()>t0, (t0,ntri()))
chk('hips closed with rows', g.ev(MAN,HIPS)==[0,0], g.ev(MAN,HIPS))
r1=[k for k in W2 if k.startswith('ThighL:weld.r1@')][0]; p0=vpos('Thigh',r1)
stats({'wHip.bulge':2}); p1=vpos('Thigh',r1)
chk('Bridge Bulge moves the rows', p0 and p1 and dist(p0,p1)>.005, dist(p0,p1) if p0 and p1 else None)
chk('hips closed with bulge', g.ev(MAN,HIPS)==[0,0], g.ev(MAN,HIPS))
stats({'wHip.bulge':0,'wHip.rows':0}); chk('back to no rows: same facets', ntri()==t0, (t0,ntri()))

# Cut Back and Cut Tilt change the cut, the skin stays closed
for c in ({'wHip.cutBody':2},{'wHip.cutBody':0,'wHip.cutLimb':2},{'wHip.cutLimb':0,'wHip.tilt':20},{'wHip.tilt':0,'wShoulder.cutBody':1.5,'wShoulder.tilt':-15}):
    stats(c); chk('closed after %s'%c, g.ev(MAN,HIPS)==[0,0], g.ev(MAN,HIPS))
stats({'wHip.cutBody':2}); b2=vpos('Thigh',[k for k in weldIds() if k.startswith('ThighL:weld.b@')][0])
stats({'wHip.cutBody':0,'wShoulder.cutBody':0,'wShoulder.tilt':0}); chk('defaults again: same IDs', weldIds()==W)

# a point edit on a weld point (round the limb's axis, after the welds)
bL=[k for k in W if k.startswith('ThighL:weld.b@')][len([k for k in W if k.startswith('ThighL:weld.b@')])//2]
q0=vpos('Thigh',bL); setp({bL:[0,0,1.5]},[]); q1=vpos('Thigh',bL)
chk('edit moves the weld point out ~1.5 cm', q1 and 0.01<dist(q0,q1)<0.02, dist(q0,q1))
chk('closed with a weld point moved', g.ev(MAN,HIPS)==[0,0], g.ev(MAN,HIPS))

# added and deleted points on weld points
setp({},[]); t0=ntri()
lL=[k for k in W if k.startswith('ThighL:weld.l@')]
FAC="""s=>{var d=%s,r=d.ranges_().Thigh,P=d.pidv();for(var i=r[0];i<r[0]+r[1];i+=3)if(P[i]&&P[i+1]&&P[i+2]&&[P[i],P[i+1],P[i+2]].every(function(x){return x.indexOf(s)===0;}))return [P[i],P[i+1],P[i+2]];return null}"""%D
fc=g.ev(FAC,'ThighL:weld.')
chk('a bridge facet has three weld IDs', fc is not None, fc)
setp({},[{'k':'f','id':'ThighL:n1','c':fc,'w':[.3,.3,.4]}])
chk('facet add: two more facets', ntri()==t0+2, (t0,ntri())); chk('new point has a dot', 'ThighL:n1' in g.ev("()=>Object.keys(%s.ptv().Thigh)"%D))
chk('closed after a facet add', g.ev(MAN,HIPS)==[0,0], g.ev(MAN,HIPS))
setp({},[{'k':'e','id':'ThighL:n1','a':fc[0],'b':fc[1],'f':.5}])
chk('edge add on the bridge: closed', g.ev(MAN,HIPS)==[0,0], g.ev(MAN,HIPS)); chk('edge add: more facets', ntri()>t0, (t0,ntri()))
setp({},[{'k':'d','id':bL}])
chk('delete a body cut-edge point: closed (hole filled both sides)', g.ev(MAN,HIPS)==[0,0], g.ev(MAN,HIPS)); chk('fewer facets', ntri()<t0, (t0,ntri()))
setp({},[{'k':'d','id':lL[3]}])
chk('delete a limb cut-edge point: closed', g.ev(MAN,HIPS)==[0,0], g.ev(MAN,HIPS))

# Ctrl+R: the right hip's weld points take the left's edits
setp({bL:[0,5,1],lL[2]:[.5,0,-.5]},[])
g.click('#chips .chip[data-id="Thigh"]',600); g.pg.keyboard.press('Control+KeyR'); wait(1500)
P=g.ev(D+".P.pts"); last=g.ev(D+".ptMirror.last")
mR=[last['map'].get(bL), last['map'].get(lL[2])]
chk('both weld points matched on the right', all(m and m.startswith('ThighR:weld.') for m in mR), mR)
chk('right copies carry the edits', mR[0] in P and mR[1] in P and abs(P[mR[0]][2]-1)<1e-6 and abs(P[mR[1]][2]+.5)<1e-6, {k:P.get(k) for k in mR})
pa=vpos('Thigh',bL); pb=vpos('Thigh',mR[0])
chk('the two moved points are mirror images', pa and pb and dist([-pa[0],pa[1],pa[2]],pb)<.0005, dist([-pa[0],pa[1],pa[2]],pb) if pa and pb else None)
chk('closed after mirroring', g.ev(MAN,HIPS)==[0,0], g.ev(MAN,HIPS))
setp({},[])
print('ALL PASS' if ok else 'SOME FAILED')
g.close()
