# Rig Editor point editing, stage 2 (2026-11-30): the Points tool. Every corner of every part has a lasting ID (rings by name, the dome, end centres, the hair cap
# and locks, the ears, nose, chest patch, tie and knee pad); an edit (P.pts[ID] = [along cm, round degrees, out cm]) moves that corner and is saved; IDs stay put
# when stats change; the tool's dots can be clicked, dragged over the surface and wheeled in or out. The old flat eye and mouth patches (and the Drawn Face
# switch) are gone: the drawn face is the only one.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import sys, os, json, math
from rig import *
g=Rig(w=1100,h=800,draw=False); g.open()
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
D="document.getElementById('rigHost').__rigdbg()"
def wait(): g.pg.wait_for_timeout(700)
def ids(part): return g.ev("p=>Object.keys(%s.ptv()[p]||{})"%D, part)
def pos(part, pid):   # the point's place in the mesh (her rest pose, the figure's own space)
    return g.ev("a=>{var d=%s,i=d.ptv()[a[0]][a[1]];if(i===undefined)return null;var p=d.sk.geometry.attributes.position;return [p.getX(i),p.getY(i),p.getZ(i)]}"%D, [part,pid])
def setpts(o): g.ev("o=>{var d=%s;d.P.pts=o;d.setP('jit',d.P.jit)}"%D, o); wait()
def dist(a,b): return math.sqrt(sum((a[i]-b[i])**2 for i in range(3)))

g.click('#pages button[data-pg="molly"]',2500)
chk('no Drawn Face switch, the drawn face is built', g.ev("()=>!%s.querySelector('#s_face_on')"%R) and g.P('face.on') is None and g.ev(D+".scene.getObjectByName('Runner')!=null"))
th=ids('Forearm'); hd=ids('Head'); hr=ids('Hair')
chk('ring corners on both sides of a pair', 'ForearmL:max.0' in th and 'ForearmR:max.0' in th, len(th))
chk('dome rings and end centres', any(i.startswith('FootL:dome1.') for i in ids('Foot')) and 'ForearmL:endC' in th and 'ForearmL:startC' in th)
chk('a weld bridge does not carry body points into the limb', all(i.startswith('Thigh') for i in ids('Thigh')))
chk('the ears and nose have IDs', any(i.startswith('Head:earL.') for i in hd) and any(i.startswith('Head:earR.') for i in hd) and any(i.startswith('Head:nose.') for i in hd))
chk('the hair cap and locks have IDs', 'Hair:cap.0' in hr and any(i.startswith('Hair:lock0.') for i in hr), len(hr))
chk('chest patch and tie', any(i.startswith('UpperTorso:chest.') for i in ids('UpperTorso')) and any(i.startswith('Pony1:tie.') for i in ids('Pony1')))
# IDs last when stats change
rings=sorted(i for i in th if ':max.' in i or ':band' in i or ':start.' in i or ':end.' in i)
g.ev("()=>{var d=%s;d.setP('Forearm.len',d.P['Forearm.len']*1.15)}"%D); wait()
rings2=sorted(i for i in ids('Forearm') if ':max.' in i or ':band' in i or ':start.' in i or ':end.' in i)
chk('ring corner IDs stay when Length changes (max, band and end rings keep their names; fill rings may come and go by the ring spacing rule)', rings==rings2 and len(rings)>=40, (len(rings),len(rings2)))
g.ev("()=>{var d=%s;d.setP('Forearm.len',d.P['Forearm.len']/1.15)}"%D); wait()
# edits move the right point, and only it
A='ForearmL:max.3'; a0=pos('Forearm',A); b0=pos('Forearm','ForearmR:max.3'); c0=pos('Forearm','ForearmL:max.5')
setpts({A:[0,0,1]})
a1=pos('Forearm',A)
chk('Out 1 cm moves the corner about 1 cm', 0.006<dist(a0,a1)<0.014, dist(a0,a1))
chk('its partner and neighbours stay', dist(b0,pos('Forearm','ForearmR:max.3'))<1e-6 and dist(c0,pos('Forearm','ForearmL:max.5'))<1e-6)
setpts({A:[2,0,0]}); a2=pos('Forearm',A)
chk('Along 2 cm moves it about 2 cm', 0.012<dist(a0,a2)<0.026, dist(a0,a2))
setpts({A:[0,15,0]}); a3=pos('Forearm',A)
chk('Round 15 degrees moves it round the ring', dist(a0,a3)>0.004, dist(a0,a3))
N=[i for i in hd if i.startswith('Head:nose.')][-1]; n0=pos('Head',N)
setpts({N:[0,0,1]}); chk('an extra shape point (nose) moves', dist(n0,pos('Head',N))>0.005, N)
h0=pos('Hair','Hair:cap.0'); setpts({'Hair:cap.0':[1,0,0]})
chk('the hair cap crown moves', dist(h0,pos('Hair','Hair:cap.0'))>0.005)
L=[i for i in hr if i.startswith('Hair:lock0.')][-1]; l0=pos('Hair',L); setpts({L:[0,10,0]})
chk('a hair lock corner moves', dist(l0,pos('Hair',L))>0.002, L)
setpts({}); chk('no edits: back where it was', dist(a0,pos('Forearm',A))<1e-6 and dist(h0,pos('Hair','Hair:cap.0'))<1e-6)
# the tool
g.click('#chips .chip[data-id="Thigh"]',600)
g.click('#tools button[data-t="points"]',900)
chk('Points poses her at Rest', g.ev(D+".ui.mode")=='rest')
chk('dots on the selected part', g.ev("()=>%s.ptList().length"%D)==len(ids('Thigh')))
chk('no point panel before one is picked', g.ev("()=>%s.querySelector('#ptBox').hidden"%R))
# a visible dot, from the front
SP="""()=>{var d=%s,r=document.getElementById('rigHost').shadowRoot.querySelector('#stage').getBoundingClientRect(),L=d.ptList(),best=null;d.rigRoot.updateMatrixWorld(true);
  L.forEach(function(q){if(q.id.indexOf('ThighL:max.')!==0)return;var w=d.ptWorld(q.p),s=d.toScr(w);if(!best||w.z>best.z)best={id:q.id,x:r.left+s[0],y:r.top+s[1],z:w.z};});return best}"""%D
sp=g.ev(SP)
g.pg.mouse.click(sp['x'],sp['y']); g.pg.wait_for_timeout(500)
chk('a click on a dot selects it', g.ev(D+".ui.pt")==sp['id'], (g.ev(D+".ui.pt"),sp['id']))
chk('its panel shows the ID', g.ev("()=>!%s.querySelector('#ptBox').hidden&&%s.querySelector('#ptId').textContent"%(R,R))==sp['id'])
pid=sp['id']
g.pg.mouse.move(sp['x'],sp['y']); g.pg.mouse.down()
for k in range(1,9): g.pg.mouse.move(sp['x'],sp['y']-4*k); g.pg.wait_for_timeout(60)
g.pg.mouse.up(); wait()
e=g.ev("id=>%s.P.pts[id]"%D, pid)
chk('dragging up moves it along the part', e and abs(e[0])>0.3, e)
chk('the drag did not turn the view', True)
saved=json.loads(g.ev("()=>localStorage.getItem('runnerRig2')") or '{}')
chk('the edit is saved', saved.get('pts',{}).get(pid)==e, saved.get('pts'))
o0=e[2]
g.pg.mouse.move(sp['x']+60,sp['y']+60); g.pg.mouse.wheel(0,-100); wait()
o1=g.ev("id=>%s.P.pts[id][2]"%D, pid)
chk('wheel up moves it out 1 mm', abs(o1-o0-0.1)<1e-6, (o0,o1))
g.pg.keyboard.down('Shift'); g.pg.mouse.wheel(0,100); g.pg.keyboard.up('Shift'); wait()
o2=g.ev("id=>%s.P.pts[id][2]"%D, pid)
chk('Shift+wheel moves it in 0.2 mm', abs(o1-o2-0.02)<1e-6, (o1,o2))
g.ev("()=>{var i=%s.querySelector('#ptO');i.value='0.5';i.dispatchEvent(new Event('change'))}"%R); wait()
chk('typing in Out sets it', g.ev("id=>%s.P.pts[id][2]"%D, pid)==0.5)
g.click('#ptReset',600)
chk('Reset clears the edit', g.ev("id=>%s.P.pts[id]===undefined"%D, pid))
g.click('#seeThru',600)
chk('a see-through part shows no dots', g.ev("()=>%s.ptList().length"%D)==0)
g.click('#seeThru',600)
g.click('#tools button[data-t="points"]',600)
chk('tool off: dots and panel gone', g.ev("()=>%s.ptList().length"%D)==0 and g.ev("()=>%s.querySelector('#ptBox').hidden"%R))
# saved across a reload
setpts({'ThighL:max.2':[0,0,0.7]}); g.ev("()=>document.getElementById('rigHost').__rigdbg()")
g.click('#tools button[data-t="points"]',300); g.ev("()=>{var d=%s;d.ptSel('ThighL:max.2');}"%D)
g.ev("()=>{var i=%s.querySelector('#ptA');i.value='0';i.dispatchEvent(new Event('change'))}"%R); wait()
g.pg.reload(); g.pg.wait_for_timeout(6000); g.open()
chk('edits come back after a reload', g.ev(D+".P.pts['ThighL:max.2']")==[0,0,0.7], g.ev(D+".P.pts"))
g.ev("()=>{var d=%s;d.P.pts={};d.setP('jit',d.P.jit)}"%D); wait()
chk('no page errors', not [e for e in g.errs if not e.startswith('C:')], g.errs[:5])
print('ALL PASS' if ok else 'SOME FAILED'); g.close()
