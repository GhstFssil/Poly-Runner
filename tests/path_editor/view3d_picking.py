# View 3D picking: click a stamp in 3D to select it (crosshair while the mouse is locked, the pointer when free),
# Shift+click adds, sky clears, Delete reaches the editor after a pick; column handles drag and are kept
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys, math

from rig import *
g=Rig(w=1600,h=900,draw=False); pg=g.pg
S="document.getElementById('peHost').shadowRoot"; PE="document.getElementById('peHost').__pe"
pg.click('#bDevT'); pg.click('#dtPath'); until(pg, "()=>{var h=document.getElementById('peHost');return !!(h&&h.__pe&&h.shadowRoot&&h.shadowRoot.getElementById('pePlay'))}", 15000)
g.ev(S+".getElementById('peL1').click()"); frames(pg, 3)
g.ev("localStorage.removeItem('polyrunner-pe-cols')")
g.ev(S+".getElementById('pe3D').click()"); frames(pg, 3)
objs=g.ev("JSON.parse(%s.json()).objects.map(function(o){return [o.type,o.id]})"%PE)
trees=[o[1] for o in objs if o[0]=='tree']; A,B=trees[0],trees[5]
def sel(): frames(pg, 3); return g.ev(PE+".selIds()")
def fly_to(i):                                                  # select it, F flies there (it ends under the crosshair), then clear
    g.ev(PE+".pickId(%d,false)"%i); frames(pg, 3); pg.keyboard.press('f'); frames(pg, 3); g.ev(PE+".clearSel()")
fly_to(A); chk('cleared (expect [])', sel()==[], (sel(),))
r=g.ev("(function(){var r=document.getElementById('stage').getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})()")
pg.mouse.click(r[0],r[1]); chk('free mouse: click at the middle selects it (expect A)', sel()==[A], (sel(),))
g.ev(PE+".clearSel()"); pg.keyboard.press(' '); frames(pg, 3); chk('locked', g.ev('__v3dbg().locked'), (g.ev("__v3dbg().locked"),))
pg.mouse.click(r[0]+200,r[1]+100); chk('locked: a click selects what is under the crosshair (expect A)', sel()==[A], (sel(),))
pg.keyboard.press('Delete'); frames(pg, 3); n1=len(g.ev("JSON.parse(%s.json()).objects"%PE)); chk('Delete while locked reaches the editor (expect one fewer)', n1==len(objs)-1, (n1,))
g.ev(S+".getElementById('pe3DMsg').textContent=''"); pg.keyboard.press('Control+z'); until(pg, "()=>%s.getElementById('pe3DMsg').textContent.indexOf('Rebuilt')>=0"%S, 8000)   # edits reach the 3D View after 0.6 s
chk('Ctrl+Z too (expect all back)', len(g.ev("JSON.parse(%s.json()).objects"%PE))==len(objs), (len(g.ev("JSON.parse(%s.json()).objects"%PE)),))
g.ev(PE+".pickId(%d,false)"%B); pg.keyboard.down('Shift'); pg.mouse.click(r[0],r[1]); pg.keyboard.up('Shift'); s2=sel(); chk('Shift+click adds (expect both)', sorted(s2)==sorted([A,B]), (sorted(s2)==sorted([A,B]),s2,))
pg.keyboard.down('Shift'); pg.mouse.click(r[0],r[1]); pg.keyboard.up('Shift'); chk('Shift+click again removes (expect B)', sel()==[B], (sel(),))
g.ev("__v3dbg({pitch:1.4})"); frames(pg, 3); pg.mouse.click(r[0],r[1]); chk('a click on the sky clears (expect [])', sel()==[], (sel(),))
for T in ('hill','crag','ledge','cave'):                         # terrain stamps have no mesh of their own: a click on their ground still finds them (a few clicks cycle the stack)
    ids=[o[1] for o in objs if o[0]==T]
    if not ids: continue
    g.ev("__v3dbg({pitch:-0.5})"); fly_to(ids[0]); got=[]
    for _ in range(4): pg.mouse.click(r[0],r[1]); got+=sel()
    chk('%s found by clicking its ground'%T, ids[0] in got, got)
pg.keyboard.press(' '); frames(pg, 3)
# column handles
def box(id): return g.ev("(function(){var r=%s.getElementById('%s').getBoundingClientRect();return [r.x,r.width,r.y+r.height/2]})()"%(S,id))
k0,s0,c0=box('keys')[1],box('side')[1],box('cv')[1]
def drag(x,y,dx):
    pg.mouse.move(x,y); pg.mouse.down(); pg.mouse.move(x+dx/2,y,steps=4); pg.mouse.move(x+dx,y,steps=4); pg.mouse.up(); frames(pg, 3)
gk=box('gripKeys'); drag(gk[0]+5,300,60); gs=box('gripSide'); drag(gs[0]+5,300,-50)
k1,s1,c1=box('keys')[1],box('side')[1],box('cv')[1]
chk('Shortcuts +60, Inspector -50, map gains (expect ~60 ~-50 ~-10)', abs(k1-k0-60)<=3 and abs(s1-s0+50)<=3 and abs(c1-c0+10)<=3, (round(k1-k0),round(s1-s0),round(c1-c0),))
gv=g.ev("(function(){var r=document.getElementById('v3Grip').getBoundingClientRect();return r.x+r.width/2})()"); drag(gv,300,-80)
chk('3D View narrower by ~80 (expect ~640)', abs(g.ev('__v3dbg().stageW')-640)<=5, (round(g.ev("__v3dbg().stageW")),))
chk('the column widths are kept', g.ev("localStorage.getItem('polyrunner-pe-cols')") is not None)
g.ev(S+".getElementById('pe3D').click()"); frames(pg, 3); chk('off: full width, grip hidden (expect 1600 True)', round(g.ev('__v3dbg().stageW'))==1600 and g.ev("document.getElementById('v3Grip').hidden"), (round(g.ev("__v3dbg().stageW")),g.ev("document.getElementById('v3Grip').hidden"),))
g.ev(S+".getElementById('pe3D').click()"); frames(pg, 3)
chk('on again keeps the widths (expect ~640 and the Shortcuts width)', abs(g.ev('__v3dbg().stageW')-640)<=5 and abs(box('keys')[1]-k1)<=2, (round(g.ev("__v3dbg().stageW")),round(box('keys')[1]),))
chk_errors(g); done(g)
