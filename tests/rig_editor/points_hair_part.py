# Rig Editor point editing, stage 1 (2026-11-30): with the ring count fixed at 2 and Hair its own part, every runner's model is the same as before
# (triangles, colours and skin weights, compared order-free against points1_base.json); Hair is in the part list with its own mesh range; the
# See-through switch draws a part faint, lets clicks through it, and is the editor's own setting (not a saved stat).
# Run with --base on the old build to write points1_base.json.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import sys, os, json
from rig import *
BASE=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'fixtures','points1_base.json')
g=Rig(w=1100,h=800,draw=False); g.open()
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
D="document.getElementById('rigHost').__rigdbg()"
FP="""()=>{var d=%s,m=d.sk,g=m.geometry.attributes,p=g.position.array,c=g.color.array,si=g.skinIndex.array,sw=g.skinWeight.array,n=p.length/9,T=[],i,k;
  function r(x,q){return Math.round(x*q);}
  for(i=0;i<n;i++){var v=[];for(k=0;k<3;k++){var j=i*3+k,w='';for(var q=0;q<4;q++)if(sw[j*4+q]>.002)w+=si[j*4+q]+':'+r(sw[j*4+q],200)+' ';
    v.push(r(p[j*3],2e3)+','+r(p[j*3+1],2e3)+','+r(p[j*3+2],2e3)+'/'+r(c[j*3],200)+','+r(c[j*3+1],200)+','+r(c[j*3+2],200)+'/'+w.split(' ').sort().join(' '));}
    T.push(v.sort().join('|'));}
  T.sort();var h=0,s=T.join('#');for(i=0;i<s.length;i++)h=(h*31+s.charCodeAt(i))|0;return {n:n,h:h}}"""%D
fps={}
for pg in ('molly','comet','brass'):
    g.click('#pages button[data-pg="%s"]'%pg,2500)
    fps[pg]=g.ev(FP)
if '--base' in sys.argv:
    json.dump(fps,open(BASE,'w')); print('wrote',BASE,fps); g.close(); sys.exit(0)
base=json.load(open(BASE))
for pg in ('molly','comet','brass'):
    chk(pg+': model unchanged (triangles, colours, weights)', fps[pg]==base[pg], (fps[pg],base[pg]))
g.click('#pages button[data-pg="molly"]',2500)
chk('no Rings per Side of the Max row', g.ev("()=>!%s.querySelector('#s_rings')"%R) and g.P('rings') is None)
chk('Hair has its own chip and mesh range', g.ev("()=>!!%s.querySelector('#chips .chip[data-id=\"Hair\"]')"%R) and g.ev(D+".ranges.Hair")[1]>0, g.ev(D+".ranges.Hair"))
g.click('#chips .chip[data-id="Hair"]',800)
chk('the Hair panel holds the hair stats and no shape boxes', g.ev("()=>!!%s.querySelector('#s_hairVol')&&!!%s.querySelector('#addLock')&&%s.querySelector('details.fold[data-f=\"size\"]').hidden"%(R,R,R)))
g.click('#chips .chip[data-id="Head"]',800)
chk('the Head panel has no hair stats', g.ev("()=>!%s.querySelector('#s_hair_thick')"%R))
# See-through
saved0=g.ev("()=>localStorage.getItem('runnerRig2')")
CROWN="""()=>{var d=%s,m=d.sk,h=d.ranges.Hair[0],best=null,v=new THREE.Vector3();d.rigRoot.updateMatrixWorld(true);
  for(var i=h;i<h+3*d.hairLocks()[0].t0;i++){m.boneTransform(i,v);v.applyMatrix4(m.matrixWorld);if(!best||v.y>best[1])best=v.toArray();}
  return {o:[best[0],best[1]+1,best[2]+.01],t:[best[0],best[1]-.05,best[2]+.01]}}"""%D
ray=g.ev(CROWN)
chk('a click on the crown picks the Hair', g.ev("([o,t])=>%s.pickRay(o,t)"%D,[ray['o'],ray['t']])=='Hair')
g.click('#chips .chip[data-id="Hair"]',600)
g.click('#seeThru',600)
gr=g.ev(D+".groups()"); hr=g.ev(D+".ranges.Hair")
chk('See-through on Hair: its triangles drawn with the see-through material', g.ev(D+".seeThru()").get('Hair')==1 and [hr[0],hr[1],1] in gr, (gr,hr))
chk('the chip shows it', g.ev("()=>%s.querySelector('#chips .chip[data-id=\"Hair\"]').classList.contains('faint')"%R))
chk('See-through is not a saved stat', g.ev("()=>localStorage.getItem('runnerRig2')")==saved0)
chk('a click on the see-through hair goes through to the head', g.ev("([o,t])=>%s.pickRay(o,t)"%D,[ray['o'],ray['t']])=='Head')
g.pg.reload(); g.pg.wait_for_timeout(6000); g.open()
chk('remembered after a reload', g.ev(D+".seeThru()").get('Hair')==1 and len(g.ev(D+".groups()"))>1)
g.click('#chips .chip[data-id="Hair"]',600)
g.click('#seeThru',600)
chk('See-through off again: one solid run', not g.ev(D+".seeThru()").get('Hair') and len(g.ev(D+".groups()"))==1, g.ev(D+".groups()"))
errs=[e for e in g.errs if not e.startswith('C:')]
chk('no page errors', not errs, errs[:3])
print('ALL PASS' if ok else 'SOME FAILED')
g.close()
