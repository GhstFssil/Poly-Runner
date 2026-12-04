# Rig Editor point editing, stage 3 (2026-11-30): in the Points tool, right-click on an edge adds a point there (the facets either side split), right-click on a
# facet adds a point joined to its corners, Ctrl+Right-click on a dot deletes the point and its edges and fills the hole flat. Added points get IDs <part>:n<k>,
# follow their parents when stats change, take edits like any point, and are saved (ptOps). Right-drag still pans.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import sys, os, json, math
from rig import *
g=Rig(w=1100,h=800,draw=False); g.open()
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
D="document.getElementById('rigHost').__rigdbg()"
def wait(ms=800): g.pg.wait_for_timeout(ms)
def ops(): return g.ev(D+".P.ptOps")
def ntri(part): return g.ev("p=>%s.ranges_()[p][1]/3"%D, part)
def pos(part, pid): return g.ev("a=>{var d=%s,i=d.ptv()[a[0]][a[1]];if(i===undefined)return null;var p=d.sk.geometry.attributes.position;return [p.getX(i),p.getY(i),p.getZ(i)]}"%D, [part,pid])
CLOSED="""p=>{var d=%s,r=d.ranges_()[p],a=d.sk.geometry.attributes.position,E={},i,k,bad=0,nan=0;
  function K(i){return Math.round(a.getX(i)*1e5)+','+Math.round(a.getY(i)*1e5)+','+Math.round(a.getZ(i)*1e5);}
  for(i=r[0];i<r[0]+r[1];i+=3){for(k=0;k<3;k++){if(!isFinite(a.getX(i+k)))nan++;var u=K(i+k),v=K(i+(k+1)%%3);if(u===v)continue;var e=u<v?u+'|'+v:v+'|'+u;E[e]=(E[e]||0)+1;}}
  for(var e in E)if(E[e]%%2)bad++;return {odd:bad,nan:nan}}"""%D   # every edge shared by an even number of facets: no holes
# a front facet of her left forearm, all corners with IDs, nearest the camera
FRONT="""s=>{var d=%s,r=d.ranges_().Forearm,a=d.sk.geometry.attributes.position,P=d.pidv(),best=null,st=document.getElementById('rigHost').shadowRoot.querySelector('#stage').getBoundingClientRect(),i,k;
  d.rigRoot.updateMatrixWorld(true);
  for(i=r[0];i<r[0]+r[1];i+=3){if(!(P[i]&&P[i+1]&&P[i+2])||P[i].indexOf(s)!==0)continue;var c=new THREE.Vector3(),q=[];
    for(k=0;k<3;k++){var v=new THREE.Vector3();d.sk.boneTransform(i+k,v);v.applyMatrix4(d.sk.matrixWorld);q.push(v);c.add(v.clone().multiplyScalar(1/3));}
    var n=new THREE.Vector3().subVectors(q[1],q[0]).cross(new THREE.Vector3().subVectors(q[2],q[0])).normalize();if(n.z<.7)continue;
    if(!best||c.z>best.z){var sc=q.map(function(v){return d.toScr(v);}),cs=d.toScr(c);best={z:c.z,ids:[P[i],P[i+1],P[i+2]],c:[st.left+cs[0],st.top+cs[1]],m:[st.left+(sc[0][0]+sc[1][0])/2,st.top+(sc[0][1]+sc[1][1])/2]};}}
  return best}"""%D
g.click('#pages button[data-pg="molly"]',2500)
g.ev("()=>{var d=%s;d.P.pts={};d.P.ptOps=[];d.setP('jit',d.P.jit)}"%D); wait()
g.click('#chips .chip[data-id="Forearm"]',600); g.click('#tools button[data-t="points"]',900)
g.ev("()=>{var c=%s.controls;c.target.set(0.25,1.05,0);c.object.position.set(0.25,1.05,1.2);c.update();}"%D); wait(400)   # close in on her left forearm, from the front
n0=ntri('Forearm'); c0=g.ev(CLOSED,'Forearm')
chk('the forearm starts closed', c0['odd']==0 and c0['nan']==0, c0)
f=g.ev(FRONT,'ForearmL:')
chk('found a front facet', f is not None, f)
g.pg.mouse.click(f['c'][0],f['c'][1],button='right'); wait()
o=ops()
chk('right-click on a facet adds a point joined to its corners', len(o)==1 and o[0]['k']=='f' and o[0]['id']=='ForearmL:n1' and sorted(o[0]['c'])==sorted(f['ids']), o)
chk('three facets where there was one', ntri('Forearm')==n0+2, (n0,ntri('Forearm')))
chk('the new point has a dot and is selected', pos('Forearm','ForearmL:n1') is not None and g.ev(D+".ui.pt")=='ForearmL:n1')
chk('still closed', g.ev(CLOSED,'Forearm')['odd']==0)
f2=g.ev(FRONT,'ForearmL:')
g.pg.mouse.click(f2['m'][0],f2['m'][1],button='right'); wait()
o=ops(); e=o[-1]
chk('right-click on an edge adds a point on it', len(o)==2 and e['k']=='e' and e['id']=='ForearmL:n2' and 0.2<e['f']<0.8, e)
chk('both facets beside the edge split', ntri('Forearm')==n0+4, ntri('Forearm'))
chk('still closed after the edge split', g.ev(CLOSED,'Forearm')['odd']==0)
def online(pid,a,b):
    P,A,B=pos('Forearm',pid),pos('Forearm',a),pos('Forearm',b)
    ab=[B[i]-A[i] for i in range(3)]; ap=[P[i]-A[i] for i in range(3)]; L=sum(x*x for x in ab) or 1; t=sum(ab[i]*ap[i] for i in range(3))/L
    return math.sqrt(sum((ap[i]-ab[i]*t)**2 for i in range(3)))
chk('the edge point lies on its edge', online('ForearmL:n2',e['a'],e['b'])<1e-5)
g.ev("()=>{var d=%s;d.setP('Forearm.dia',d.P['Forearm.dia']*1.2)}"%D); wait()
chk('and stays on it when the part grows', online('ForearmL:n2',e['a'],e['b'])<1e-5)
g.ev("()=>{var d=%s;d.setP('Forearm.dia',d.P['Forearm.dia']/1.2)}"%D); wait()
p0=pos('Forearm','ForearmL:n2'); g.ev("()=>%s.ptSel('ForearmL:n2')"%D)
g.pg.mouse.move(f2['m'][0]+80,f2['m'][1]); g.pg.mouse.wheel(0,-100); wait()
chk('an added point takes edits (wheel)', g.ev(D+".P.pts['ForearmL:n2']")==[0,0,0.1] and pos('Forearm','ForearmL:n2')!=p0)
# delete the facet point: back to the facet count before it
g.ev("()=>{var c=%s.controls;c.update();}"%D)
SP="""id=>{var d=%s,st=document.getElementById('rigHost').shadowRoot.querySelector('#stage').getBoundingClientRect();d.rigRoot.updateMatrixWorld(true);var q=d.ptList().filter(function(x){return x.id===id;})[0];if(!q)return null;var s=d.toScr(d.ptWorld(q.p));return [st.left+s[0],st.top+s[1]]}"""%D
wait(300); s1=g.ev(SP,'ForearmL:n1')
g.pg.keyboard.down('Control'); g.pg.mouse.click(s1[0],s1[1],button='right'); g.pg.keyboard.up('Control'); wait()
o=ops()
chk('Ctrl+Right-click on a dot deletes it', o[-1]=={'k':'d','id':'ForearmL:n1'} and pos('Forearm','ForearmL:n1') is None, o[-1])
chk('its three facets become one again', ntri('Forearm')==n0+2, ntri('Forearm'))
# delete an original corner: the hole is filled flat, the forearm stays closed
g.ev("()=>{var d=%s;d.P.ptOps=d.P.ptOps.concat([{k:'d',id:'ForearmL:max.3'}]);d.setP('jit',d.P.jit)}"%D); wait()
c2=g.ev(CLOSED,'Forearm')
chk('deleting a ring corner fills the hole: still closed, no broken points', pos('Forearm','ForearmL:max.3') is None and c2['odd']==0 and c2['nan']==0, c2)
chk('the other side is untouched', pos('Forearm','ForearmR:max.3') is not None)
# the hair: a two-sided shell
nh=ntri('Hair')
g.ev("()=>{var d=%s;d.P.ptOps=d.P.ptOps.concat([{k:'d',id:'Hair:cap.3.5'}]);d.setP('jit',d.P.jit)}"%D); wait()
ch=g.ev(CLOSED,'Hair')
chk('deleting a hair cap point fills both faces', ch['nan']==0 and ntri('Hair')<nh and ch['odd']==0, (nh,ntri('Hair'),ch))
g.ev("()=>{var d=%s;d.P.ptOps=d.P.ptOps.concat([{k:'d',id:'Hair:lock2.3.1'}]);d.setP('jit',d.P.jit)}"%D); wait()
chk('the hair locks still know their facets', all(l['t1']>=l['t0'] for l in g.ev("()=>%s.hairLocks().map(function(l){return {t0:l.t0,t1:l.t1}})"%D)) and g.ev("()=>%s.hairLocks().every(function(l){return l.t1>l.t0})"%D))
# right-drag pans, it adds nothing
k0=len(ops()); g.pg.mouse.move(550,300); g.pg.mouse.down(button='right'); g.pg.mouse.move(600,330,steps=5); g.pg.mouse.up(button='right'); wait()
chk('right-drag adds no point', len(ops())==k0)
# saved
saved=json.loads(g.ev("()=>localStorage.getItem('runnerRig2')") or '{}')
chk('added and deleted points are saved', len(saved.get('ptOps',[]))>=3, len(saved.get('ptOps',[])))
g.pg.reload(); wait(6000); g.open()
chk('and come back after a reload', len(ops())==len(saved['ptOps']) and pos('Forearm','ForearmL:n2') is not None)
g.ev("()=>{var d=%s;d.P.pts={};d.P.ptOps=[];d.setP('jit',d.P.jit)}"%D); wait()
chk('all gone: the forearm is as it was', ntri('Forearm')==n0)
chk('no page errors', not [x for x in g.errs if not x.startswith('C:')], g.errs[:5])
print('ALL PASS' if ok else 'SOME FAILED'); g.close()
