# Path Editor 3D View stage 2: click a stamp in 3D to select it (crosshair while the mouse is locked, the pointer when free),
# Shift+click adds, sky clears, Delete reaches the editor after a pick; column handles drag and are kept
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import sys, math

from rig import *
g=Rig(w=1600,h=900,draw=False); pg=g.pg
S="document.getElementById('peHost').shadowRoot"; PE="document.getElementById('peHost').__pe"
pg.click('#bDevT'); pg.click('#dtPath'); pg.wait_for_timeout(2000)
g.ev(S+".getElementById('peL1').click()"); pg.wait_for_timeout(1500)
g.ev("localStorage.removeItem('polyrunner-pe-cols')")
g.ev(S+".getElementById('pe3D').click()"); pg.wait_for_timeout(2500)
objs=g.ev("JSON.parse(%s.json()).objects.map(function(o){return [o.type,o.id]})"%PE)
trees=[o[1] for o in objs if o[0]=='tree']; A,B=trees[0],trees[5]
def sel(): pg.wait_for_timeout(250); return g.ev(PE+".selIds()")
def fly_to(i):                                                  # select it, F flies there (it ends under the crosshair), then clear
    g.ev(PE+".pickId(%d,false)"%i); pg.wait_for_timeout(500); pg.keyboard.press('f'); pg.wait_for_timeout(300); g.ev(PE+".clearSel()")
fly_to(A); print('cleared (expect []):',sel())
r=g.ev("(function(){var r=document.getElementById('stage').getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})()")
pg.mouse.click(r[0],r[1]); print('free mouse: click at the middle selects it (expect [%d]):'%A,sel())
g.ev(PE+".clearSel()"); pg.keyboard.press(' '); pg.wait_for_timeout(300); print('locked:',g.ev("__v3dbg().locked"))
pg.mouse.click(r[0]+200,r[1]+100); print('locked: a click selects what is under the crosshair (expect [%d]):'%A,sel())
pg.keyboard.press('Delete'); pg.wait_for_timeout(1500); n1=len(g.ev("JSON.parse(%s.json()).objects"%PE)); print('Delete while locked reaches the editor (expect %d):'%(len(objs)-1),n1)
pg.keyboard.press('Control+z'); pg.wait_for_timeout(2000); print('Ctrl+Z too (expect %d):'%len(objs),len(g.ev("JSON.parse(%s.json()).objects"%PE)))
g.ev(PE+".pickId(%d,false)"%B); pg.keyboard.down('Shift'); pg.mouse.click(r[0],r[1]); pg.keyboard.up('Shift'); s2=sel(); print('Shift+click adds (expect both):',sorted(s2)==sorted([A,B]),s2)
pg.keyboard.down('Shift'); pg.mouse.click(r[0],r[1]); pg.keyboard.up('Shift'); print('Shift+click again removes (expect [%d]):'%B,sel())
g.ev("__v3dbg({pitch:1.4})"); pg.wait_for_timeout(200); pg.mouse.click(r[0],r[1]); print('a click on the sky clears (expect []):',sel())
for T in ('hill','crag','ledge','cave'):                         # terrain stamps have no mesh of their own: a click on their ground still finds them (a few clicks cycle the stack)
    ids=[o[1] for o in objs if o[0]==T]
    if not ids: continue
    g.ev("__v3dbg({pitch:-0.5})"); fly_to(ids[0]); got=[]
    for _ in range(4): pg.mouse.click(r[0],r[1]); got+=sel()
    print(T,'found by clicking its ground (expect True):',ids[0] in got)
pg.keyboard.press(' '); pg.wait_for_timeout(200)
# column handles
def box(id): return g.ev("(function(){var r=%s.getElementById('%s').getBoundingClientRect();return [r.x,r.width,r.y+r.height/2]})()"%(S,id))
k0,s0,c0=box('keys')[1],box('side')[1],box('cv')[1]
def drag(x,y,dx):
    pg.mouse.move(x,y); pg.mouse.down(); pg.mouse.move(x+dx/2,y,steps=4); pg.mouse.move(x+dx,y,steps=4); pg.mouse.up(); pg.wait_for_timeout(300)
gk=box('gripKeys'); drag(gk[0]+5,300,60); gs=box('gripSide'); drag(gs[0]+5,300,-50)
k1,s1,c1=box('keys')[1],box('side')[1],box('cv')[1]
print('Shortcuts +60, Inspector -50, map gains (expect ~60 ~-50 ~-10):',round(k1-k0),round(s1-s0),round(c1-c0))
gv=g.ev("(function(){var r=document.getElementById('v3Grip').getBoundingClientRect();return r.x+r.width/2})()"); drag(gv,300,-80)
print('3D View narrower by ~80 (expect ~640):',round(g.ev("__v3dbg().stageW")))
print('kept:',g.ev("localStorage.getItem('polyrunner-pe-cols')"))
g.ev(S+".getElementById('pe3D').click()"); pg.wait_for_timeout(500); print('off: full width, grip hidden (expect 1600 True):',round(g.ev("__v3dbg().stageW")),g.ev("document.getElementById('v3Grip').hidden"))
g.ev(S+".getElementById('pe3D').click()"); pg.wait_for_timeout(1500)
print('on again keeps the widths (expect ~640 ~%d):'%round(k1),round(g.ev("__v3dbg().stageW")),round(box('keys')[1]))
print('errors',[e for e in g.errs if 'flatShading' not in e and 'ERR_FAILED' not in e and 'GL Driver' not in e][:4]); g.close()
