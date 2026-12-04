# Rig Editor point editing, stage 4 (2026-11-30): Ctrl+R makes the selected part's right side the mirror image of its left (Ctrl+L the other way): a pair's other
# part, the other half of a middle part, the hair cap and locks. Point edits and added / deleted points are copied mirrored; the target side's own are replaced.
# Nothing mirrors by itself. The browser's own Ctrl+R / Ctrl+L are held off while the editor is open; the desktop app's Reload is F5.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import sys, os, json
from rig import *
g=Rig(w=1100,h=800,draw=False); g.open()
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
D="document.getElementById('rigHost').__rigdbg()"
def wait(ms=800): g.pg.wait_for_timeout(ms)
def setp(pts, ops): g.ev("a=>{var d=%s;d.P.pts=a[0];d.P.ptOps=a[1];d.setP('jit',d.P.jit)}"%D, [pts,ops]); wait()
# how far a part's mesh is from being its own mirror image (x to -x): the worst vertex's distance to the nearest mirrored vertex, in mm
ASYM="""p=>{var d=%s,r=d.ranges_()[p],a=d.sk.geometry.attributes.position,S=[],i,w=0;for(i=r[0];i<r[0]+r[1];i++)S.push([a.getX(i),a.getY(i),a.getZ(i)]);
  var G={};function K(x,y,z){return Math.round(x*200)+','+Math.round(y*200)+','+Math.round(z*200);}S.forEach(function(v){var k=K(v[0],v[1],v[2]);(G[k]=G[k]||[]).push(v);});
  S.forEach(function(v){var q=[-v[0],v[1],v[2]],b=1e9,X=Math.round(q[0]*200),Y=Math.round(q[1]*200),Z=Math.round(q[2]*200),dx,dy,dz;
    for(dx=-1;dx<=1;dx++)for(dy=-1;dy<=1;dy++)for(dz=-1;dz<=1;dz++)(G[(X+dx)+','+(Y+dy)+','+(Z+dz)]||[]).forEach(function(u){var e=Math.hypot(u[0]-q[0],u[1]-q[1],u[2]-q[2]);if(e<b)b=e;});
    if(b>w)w=b;});return Math.round(w*1e5)/100}"""%D
def key(k): g.pg.keyboard.press(k); wait(1200)
def ops(): return g.ev(D+".P.ptOps")
def pts(): return g.ev(D+".P.pts")
g.click('#pages button[data-pg="molly"]',2500); setp({},[])
for p in ('Forearm','Head','Hair'): chk(p+' starts symmetric', g.ev(ASYM,p)<0.05, g.ev(ASYM,p))
g.click('#chips .chip[data-id="Forearm"]',600)
FAC="""s=>{var d=%s,r=d.ranges_().Forearm,P=d.pidv();for(var i=r[0];i<r[0]+r[1];i+=3)if(P[i]&&P[i+1]&&P[i+2]&&P[i].indexOf(s)===0&&P[i].indexOf(':n')<0)return [P[i],P[i+1],P[i+2]];return null}"""%D
fc=g.ev(FAC,'ForearmL:')
L_ops=[{'k':'f','id':'ForearmL:n1','c':fc,'w':[0.2,0.3,0.5]},{'k':'e','id':'ForearmL:n2','a':fc[0],'b':'ForearmL:n1','f':0.4},{'k':'d','id':'ForearmL:max.5'}]
setp({'ForearmL:max.3':[1,10,0.5],'ForearmL:n1':[0,0,0.8],'ForearmR:max.1':[0,0,2]}, L_ops+[{'k':'d','id':'ForearmR:max.6'}])
chk('edited on one side only: not symmetric', g.ev(ASYM,'Forearm')>1, g.ev(ASYM,'Forearm'))
g.ev("()=>{window.__marker=1}"); key('Control+KeyR')
chk('Ctrl+R did not reload the page', g.ev("()=>window.__marker===1"))
chk('Ctrl+R: the forearms are mirror images', g.ev(ASYM,'Forearm')<0.05, g.ev(ASYM,'Forearm'))
o=ops(); p=pts()
M=g.ev(D+".ptMirror.last.map")
r=[x for x in o if x['id'].startswith('ForearmR')]
chk('the right side got mirrored copies of the left ops, its own are gone', [x['k'] for x in r]==['f','e','d'] and r[2]['id']==M['ForearmL:max.5'] and r[0]['c']==[M[c] for c in fc], (r,M.get('ForearmL:max.5')))
chk('the right side\'s own edit is replaced', 'ForearmR:max.1' not in p or p.get('ForearmR:max.1')==p.get('ForearmL:max.1'), p)
chk('the left side is untouched', [x for x in o if x['id'].startswith('ForearmL')]==L_ops and p['ForearmL:max.3']==[1,10,0.5])
# Ctrl+L the other way: change the right, copy it back
g.ev("()=>{var d=%s;d.P.pts['ForearmR:max.2']=[0,0,1.5];d.setP('jit',d.P.jit)}"%D); wait()
key('Control+KeyL')
M=g.ev(D+".ptMirror.last.map")
chk('Ctrl+L: the left now mirrors the right', g.ev(ASYM,'Forearm')<0.05 and pts().get(M['ForearmR:max.2'],[0,0,0])[2]==1.5, (g.ev(ASYM,'Forearm'),M.get('ForearmR:max.2')))
# a middle part: halves
setp({},[])
HL="""()=>{var P=%s.ptpos(),o=[];for(var k in P)if(k.indexOf('Head:max.')===0&&P[k][0]>.01)o.push(k);return o}"""%D
hl=g.ev(HL); nose=[k for k,v in g.ev(D+".ptpos()").items() if k.startswith('Head:nose.') and v[0]>0.002]
g.click('#chips .chip[data-id="Head"]',600)
fh=g.ev("""()=>{var d=%s,r=d.ranges_().Head,P=d.pidv(),X=d.ptpos();for(var i=r[0];i<r[0]+r[1];i+=3)if(P[i]&&P[i+1]&&P[i+2]&&[P[i],P[i+1],P[i+2]].every(function(k){return k.indexOf('Head:max')===0&&X[k][0]>.01||k.indexOf('Head:post')===0&&X[k][0]>.01;}))return [P[i],P[i+1],P[i+2]];return null}"""%D)
setp({hl[0]:[0.5,5,0.6], nose[0]:[0,0,0.4]},[{'k':'f','id':'Head:n1','c':fh,'w':[0.3,0.3,0.4]}])
chk('head edited on her left: not symmetric', g.ev(ASYM,'Head')>1, (hl[0],nose[0],fh))
key('Control+KeyR')
chk('Ctrl+R: the head\'s right half mirrors its left (ears, nose and added point too)', g.ev(ASYM,'Head')<0.05, (g.ev(ASYM,'Head'),ops()))
# the hair: a lock and the cap
setp({},[])
g.click('#chips .chip[data-id="Hair"]',600)
X=g.ev(D+".ptpos()")
lk=[k for k in X if k.startswith('Hair:lock') and k.endswith('.2.1') and X[k][0]<-0.02][0]
cp=[k for k in X if k.startswith('Hair:cap.3.') and X[k][0]<-0.02][0]
setp({lk:[0,15,0.5]},[{'k':'d','id':cp}])
chk('hair edited on her right: not symmetric', g.ev(ASYM,'Hair')>1, (lk,cp))
key('Control+KeyL')
chk('Ctrl+L: the hair\'s left mirrors its right (locks and cap)', g.ev(ASYM,'Hair')<0.05, (g.ev(ASYM,'Hair'),ops(),pts()))
chk('saved', len(json.loads(g.ev("()=>localStorage.getItem('runnerRig2')"))['ptOps'])==2)
setp({},[])
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','desktop','main.js')).read()
chk("the desktop app's Reload is F5", "label: 'Reload', accelerator: 'F5'" in src and "CmdOrCtrl+R" not in src)
chk('no page errors', not [x for x in g.errs if not x.startswith('C:')], g.errs[:5])
print('ALL PASS' if ok else 'SOME FAILED'); g.close()
