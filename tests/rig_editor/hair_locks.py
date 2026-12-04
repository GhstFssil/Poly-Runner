# Hair locks one by one (Rig Editor point editing stage 5, 2026-12-01): Molly's defaults are the old three bangs as lock0, lock1 and lock13 (lock1 and lock13
# mirror copies); a picked lock shows its own rows and changes alone; Ctrl+R / Ctrl+L mirror whole locks, but not ones with Keep Out of Mirroring; Add Lock places
# one where the cap is clicked; with Points on, its root dot drags it over the cap, the wheel lifts it, Ctrl+Right-click deletes it; Reset Part puts the hair back;
# old saves (Lock Count, side and back lengths, Bang Length) are converted once
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import sys, os, json
from rig import *
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
D="document.getElementById('rigHost').__rigdbg()"
IDS="()=>%s.locks().map(function(l){return l.id})"%D
LK="id=>JSON.parse(JSON.stringify(%s.lockData(id)))"%D
# the figure-space corners of one lock's triangles (from the built mesh), rounded, as a sorted list; mir: x negated
VERTS="""([i,mir])=>{var d=%s,l=d.hairLocks().filter(function(q){return q.i===i})[0];if(!l)return null;var p=d.sk.geometry.attributes.position.array,h=d.ranges.Hair[0],o=[];
  for(var t=l.t0;t<l.t1;t++){var tri=[];for(var k=0;k<3;k++){var v=h+3*t+k;tri.push([Math.round((mir?-p[3*v]:p[3*v])*2e3),Math.round(p[3*v+1]*2e3),Math.round(p[3*v+2]*2e3)].join(','));}o.push(tri.sort().join('|'));}
  return o.sort();}"""%D
def setL(i,k,v,w=900): g.ev("([i,k,v])=>{var d=%s;d.lockData(i)[k]=v;d.setP('hairVol',d.P.hairVol)}"%D,[i,k,v]); g.pg.wait_for_timeout(w)
def mirror(right=True,w=1200): g.ev("r=>{var d=%s;d.ui.sel='Hair';d.ptMirror(r)}"%D, right); g.pg.wait_for_timeout(w)
def scr(p): return g.ev("p=>{var d=%s,s=d.toScr(new THREE.Vector3().fromArray(p)),r=d.renderer.domElement.getBoundingClientRect();return [r.left+s[0],r.top+s[1]]}"%D, p)

g=Rig(w=1300,h=760); g.open()
g.click('#chips .chip[data-id="Hair"]',600)
chk('defaults: the old three bangs as lock0, lock1, lock13', g.ev(IDS)==['lock0','lock1','lock13'], g.ev(IDS))
chk('lock1 and lock13 are each other\'s mirror copies', g.ev(LK,'lock1').get('mi')=='lock13' and g.ev(LK,'lock13').get('mi')=='lock1')
chk('mirror copies are mirror images', g.ev(VERTS,['lock1',0])==g.ev(VERTS,['lock13',1]))
m=g.mesh(); chk('mesh sound', m['nan']==0 and m['wnan']==0, m)

g.ev("()=>%s.pickLock('lock1')"%D); g.pg.wait_for_timeout(500)
rows=g.ev("()=>['len','thick','curl','ang','up','a','b','flip','solo'].map(function(f){return !!%s.querySelector('#lk_'+f)})"%R)
chk('a picked lock shows its own rows (Length and Thickness in cm, Extra Curl, Angle, Lift, root, Wind the Other Way, Keep Out of Mirroring)', all(rows), rows)
b0=g.ev(VERTS,['lock0',0]); b13=g.ev(VERTS,['lock13',0]); b1=g.ev(VERTS,['lock1',0])
g.ev("()=>{var r=%s,n=r.querySelector('#lk_len').parentNode.querySelector('input.num');n.value='9';n.dispatchEvent(new Event('change'))}"%R); g.pg.wait_for_timeout(900)
chk('its own Length (typed, cm) changes it alone', g.ev(LK,'lock1')['len']==9 and g.ev(VERTS,['lock1',0])!=b1 and g.ev(VERTS,['lock13',0])==b13 and g.ev(VERTS,['lock0',0])==b0)
setL('lock1','thick',2)
chk('its own Thickness changes it alone', g.ev(VERTS,['lock13',0])==b13)
chk('only the picked lock is highlighted', g.ev("()=>{var d=%s,h=d.rigRoot.getObjectByName('hl').geometry.drawRange,l=d.hairLocks().filter(function(q){return q.i==='lock1'})[0];return h.count===(l.t1-l.t0)*3}"%D))
mirror(True)
chk('Ctrl+R: lock13 becomes lock1\'s mirror copy again', g.ev(VERTS,['lock1',0])==g.ev(VERTS,['lock13',1]) and g.ev(LK,'lock13')['len']==9, g.ev(LK,'lock13'))
setL('lock13','solo',1); setL('lock1','ang',20); s13=g.ev(LK,'lock13'); mirror(True)
chk('Keep Out of Mirroring: Ctrl+R leaves it alone', g.ev(LK,'lock13')==s13 and g.ev(IDS)==['lock0','lock1','lock13'], g.ev(IDS))
setL('lock13','solo',0); mirror(False)
chk('Ctrl+L: lock1 mirrors lock13 (Angle kept: it sweeps the same way on both sides)', g.ev(LK,'lock1')['ang']==0 and g.ev(VERTS,['lock1',0])==g.ev(VERTS,['lock13',1]))

# Add Lock: a click on the cap places one there
g.ev("()=>{var d=%s;d.ui.playing=false;d.ui.mode='rest';d.camera.position.set(0,1.95,1.2);d.controls.target.set(0,1.55,0);d.controls.update()}"%D); g.pg.wait_for_timeout(600)
hm=g.ev("()=>%s.hairmap()"%D)
top=scr(g.ev("p=>%s.headPt(p)"%D,[hm['cb']+0.03*hm['sx'],(hm['cen'][1]+hm['rd'][1]*0.8)*hm['sy'],hm['cc']+0.05*hm['sz']]))
g.ev("()=>%s.lockAdding(true)"%D); g.pg.mouse.move(top[0],top[1]); g.pg.mouse.down(); g.pg.mouse.up(); g.pg.wait_for_timeout(1000)
ids=g.ev(IDS); new=ids[-1] if len(ids)==4 else None
chk('Add Lock: a click on the cap adds lock14 there and selects it', new=='lock14' and g.ev("()=>%s.ui.lock"%D)=='lock14', (ids, g.status()))
g.pg.mouse.move(top[0]+15,top[1]); g.pg.mouse.down(); g.pg.mouse.up(); g.pg.wait_for_timeout(900)
chk('it stays on: a second click adds lock15 with the selected lock\'s stats', g.ev(IDS)[-1]=='lock15' and g.ev(LK,'lock15')['len']==g.ev(LK,'lock14')['len'], g.ev(IDS))
g.pg.keyboard.press('Escape'); g.pg.wait_for_timeout(300)
chk('Esc stops adding', g.ev("()=>%s.ui.adding"%D) is False)

# root dots (Points on): drag, wheel, Ctrl+Right-click
g.ev("()=>%s.toolSet('points')"%D); g.pg.wait_for_timeout(700)
rl=g.ev("()=>%s.rootList().map(function(q){return [q.id,q.w.toArray()]})"%D)
chk('a root dot for every lock', len(rl)==5, len(rl))
w15=[x[1] for x in rl if x[0]=='lock15'][0]; p=scr(w15); a0=g.ev(LK,'lock15')
chk('the root dot is found under the mouse', g.ev("p=>{var r=%s.renderer.domElement.getBoundingClientRect();return %s.rootAt([p[0]-r.left,p[1]-r.top])}"%(D,D),p)=='lock15')
g.pg.mouse.move(p[0],p[1]); g.pg.mouse.down(); g.pg.mouse.move(p[0]+15,p[1]+10,steps=5); g.pg.mouse.up(); g.pg.wait_for_timeout(900)
a1=g.ev(LK,'lock15')
chk('dragging its root dot slides it over the cap', (a1['a'],a1['b'])!=(a0['a'],a0['b']) and g.ev("()=>%s.ui.lock"%D)=='lock15', (a0['a'],a0['b'],a1['a'],a1['b']))
g.pg.mouse.wheel(0,-100); g.pg.wait_for_timeout(700)
chk('the wheel lifts it 1 mm', abs(g.ev(LK,'lock15')['up']-0.1)<1e-9, g.ev(LK,'lock15')['up'])
rl=g.ev("()=>%s.rootList().map(function(q){return [q.id,q.w.toArray()]})"%D); p=scr([x[1] for x in rl if x[0]=='lock15'][0])
g.pg.keyboard.down('Control'); g.pg.mouse.move(p[0],p[1]); g.pg.mouse.down(button='right'); g.pg.mouse.up(button='right'); g.pg.keyboard.up('Control'); g.pg.wait_for_timeout(900)
chk('Ctrl+Right-click on its root dot deletes it', 'lock15' not in g.ev(IDS) and g.ev("()=>%s.ui.lock"%D) is None, g.ev(IDS))
g.ev("()=>%s.toolSet(null)"%D)

g.click('#resetPart',900)
chk('Reset Part puts the hair back', g.ev(IDS)==['lock0','lock1','lock13'] and g.ev(LK,'lock1')['len']!=9 and g.ev("()=>%s.ui.lock"%D) is None)
errs=[e for e in g.errs if 'flatShading' not in e and 'ERR_FAILED' not in e and 'GPU stall' not in e]
chk('no errors', not errs, errs[:3])
g.close()

# old saves: converted once (the old ring of locks, Bang Length as the front length)
g=Rig(w=900,h=700,draw=False,storage={'runnerRig2':json.dumps({'hair.count':10,'hair.lenS':1.5,'hair.lenB':2,'fmt':2})}); g.open()
ids=g.ev(IDS); chk('an old save with 10 locks round her head becomes lock0 .. lock9', ids==['lock%d'%i for i in range(10)], ids)
chk('old Lock Count and lengths are gone from the stats', g.P('hair.count') is None and g.P('hair.lenS') is None)
g.close()
g=Rig(w=900,h=700,draw=False); g.open(); f0=g.ev(LK,'lock0')['len']; g.close()
g=Rig(w=900,h=700,draw=False,storage={'runnerRig2':json.dumps({'bangL':1.6,'fmt':2})}); g.open()
chk('old Bang Length: the front lock 1.6 times as long', abs(g.ev(LK,'lock0')['len']/f0-1.6)<1e-9, (g.ev(LK,'lock0')['len'],f0))
g.close()
print('ALL PASS' if ok else 'SOME FAILED')
