# View 3D camera readout and carrying: G carries the selection on the crosshair line and G drops it (one undo step);
# Also: the camera readout (X, Y, Z, facing X / -X / Z / -Z) at the top left of the 3D View
# Shift+wheel sets the distance; Esc cancels; right-click drops onto the ground and the camera follows; a group keeps its spacing;
# a ground-sitting stamp dropped in the air is saved at a fixed height (and the note says so first)
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys, math, json

from rig import *
g=Rig(w=1600,h=900,draw=False); pg=g.pg
S="document.getElementById('peHost').shadowRoot"; PE="document.getElementById('peHost').__pe"
pg.click('#bDevT'); pg.click('#dtPath'); pg.wait_for_timeout(2000)
g.ev(S+".getElementById('peL1').click()"); pg.wait_for_timeout(1500)
g.ev(S+".getElementById('pe3D').click()"); pg.wait_for_timeout(2500)
def js(): return g.ev(PE+".json()")
def obj(i): return [o for o in json.loads(js())['objects'] if o['id']==i][0]
objs=g.ev("JSON.parse(%s.json()).objects.map(function(o){return [o.type,o.id]})"%PE)
trees=[o[1] for o in objs if o[0]=='tree']; A,B=trees[0],trees[1]
r=g.ev("(function(){var r=document.getElementById('stage').getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})()")
def dbg(): return g.ev("__v3dbg()")
def marks(): pg.wait_for_timeout(1800); g.ev("__v3dbg({selT:0})"); pg.wait_for_timeout(300); return dbg()['marks']
g.ev(PE+".pickId(%d,false)"%A); pg.wait_for_timeout(500); pg.keyboard.press('f'); pg.wait_for_timeout(300)
m0=marks()[0]; j0=js()
pg.keyboard.press('g'); pg.wait_for_timeout(200); c=dbg()['carry']; chk('G picks it up (expect 1 stamp)', c and c['n']==1, (c and c['n'],))
d0=c['dist']; pg.mouse.move(r[0],r[1]); pg.keyboard.down('Shift'); pg.mouse.wheel(0,-100); pg.mouse.wheel(0,-100); pg.keyboard.up('Shift'); pg.wait_for_timeout(200); dn=dbg()['carry']['dist']
chk('Shift+wheel brings it nearer (expect True)', dn<d0*0.9, (dn<d0*0.9,))
pg.keyboard.down('Shift'); pg.mouse.wheel(100,0); pg.keyboard.up('Shift'); pg.wait_for_timeout(200); d1=dbg()['carry']['dist']; chk('sideways wheel (deltaX) works too (expect True)', d1>dn*1.05, (d1>dn*1.05,))
y0=dbg()['yaw']; a0=dbg()['carry']['at']; g.ev("__v3dbg({yaw:%f})"%(y0+0.4)); pg.wait_for_timeout(200)
chk('turning the camera carries it along the crosshair line (expect True)', math.hypot(dbg()['carry']['at'][0]-a0[0],dbg()['carry']['at'][2]-a0[2])>1, (math.hypot(dbg()['carry']['at'][0]-a0[0],dbg()['carry']['at'][2]-a0[2])>1,))
pg.keyboard.press('Escape'); pg.wait_for_timeout(300); chk('Esc cancels: no carry, layout unchanged (expect None True)', dbg()['carry'] is None and js()==j0, (dbg()['carry'],js()==j0,))
# G, turn, G: dropped where the crosshair line put it, one undo step
g.ev("__v3dbg({yaw:%f,pitch:-0.5})"%y0); pg.wait_for_timeout(200)
pg.keyboard.press('g'); pg.wait_for_timeout(100); g.ev("__v3dbg({yaw:%f})"%(y0+0.3)); pg.wait_for_timeout(300)
at=dbg()['carry']['at']; pg.keyboard.press('g'); pg.wait_for_timeout(200)
o=obj(A); chk('G drops it (expect no carry, moved)', dbg()['carry'] is None and js()!=j0, (dbg()['carry'],js()!=j0,))
m1=marks()[0]
chk('it stands where it was carried (expect ~0, and under 0.75: near the ground it stays on it)', abs(m1[2]-at[2])<0.1 and abs(m1[1]-0.2-at[1])<0.75, (round(m1[2]-at[2],2),round(m1[1]-0.2-at[1],2),))
chk('selection kept (expect the one carried)', g.ev(PE+'.selIds()')==[A], (g.ev(PE+".selIds()"),))
pg.keyboard.press('Control+z'); pg.wait_for_timeout(300); chk('one Ctrl+Z puts it back (expect True)', js()==j0, (js()==j0,))
# in the air: the note warns first, the drop fixes its Y; right-click: onto the ground, the camera follows
g.ev(PE+".pickId(%d,false)"%A); pg.wait_for_timeout(300); pg.keyboard.press('f'); pg.wait_for_timeout(300)
pg.keyboard.press('g'); pg.wait_for_timeout(100); g.ev("__v3dbg({pitch:0.2})"); pg.wait_for_timeout(400)
chk('note: would be saved at a fixed height (expect 1)', dbg()['carry']['fixed']==1, (dbg()['carry']['fixed'],'|',g.ev(S+".getElementById('pe3DMsg').textContent")[-70:],))
pg.keyboard.press('g'); pg.wait_for_timeout(300); chk('dropped in the air: a true Y is saved (expect True)', 'yAbs' in obj(A), ('yAbs' in obj(A), obj(A).get('yAbs'),))
pg.keyboard.press('Control+z'); pg.wait_for_timeout(300)
g.ev(PE+".pickId(%d,false)"%A); g.ev("__v3dbg({pitch:-0.5})"); pg.wait_for_timeout(300); pg.keyboard.press('f'); pg.wait_for_timeout(300)
pg.keyboard.press('g'); pg.wait_for_timeout(100); g.ev("__v3dbg({pitch:0.15})"); pg.wait_for_timeout(300); cy0=dbg()['y']; ay=dbg()['carry']['at'][1]
pg.mouse.click(r[0],r[1],button='right'); pg.wait_for_timeout(300)
chk('right-click: dropped, no Y saved (expect None False)', dbg()['carry'] is None and 'yAbs' not in obj(A), (dbg()['carry'],'yAbs' in obj(A),))
m2=marks()[0]; d=dbg(); chk('camera came down with it (expect True)', d['y']<cy0-0.5, (d['y']<cy0-0.5,))
dx,dy,dz=m2[0]-d['x'],m2[1]-0.2-d['y'],m2[2]-d['z']; L=math.sqrt(dx*dx+dy*dy+dz*dz); cp=math.cos(d['pitch']); dr=[-math.sin(d['yaw'])*cp,math.sin(d['pitch']),-math.cos(d['yaw'])*cp]
chk('still in the crosshair (expect < 0.05)', 1-(dx*dr[0]+dy*dr[1]+dz*dr[2])/L<0.05 and g.ev(PE+'.selIds()')==[A], (round(1-(dx*dr[0]+dy*dr[1]+dz*dr[2])/L,4),' still selected:',g.ev(PE+".selIds()"),))
pg.keyboard.press('Control+z'); pg.wait_for_timeout(300); chk('undo (expect True)', js()==j0, (js()==j0,))
# a group keeps its spacing
g.ev(PE+".pickId(%d,false)"%A); g.ev(PE+".pickId(%d,true)"%B); pg.wait_for_timeout(300); pg.keyboard.press('f'); pg.wait_for_timeout(300)
mm=marks(); sp0=(mm[1][0]-mm[0][0],mm[1][2]-mm[0][2])
pg.keyboard.press('g'); pg.wait_for_timeout(100); g.ev("__v3dbg({yaw:%f})"%(dbg()['yaw']+0.25)); pg.wait_for_timeout(200); pg.keyboard.press('g')
mm=marks(); sp1=(mm[1][0]-mm[0][0],mm[1][2]-mm[0][2]); chk('group moved, spacing kept (expect ~0)', math.hypot(sp1[0]-sp0[0],sp1[1]-sp0[1])<0.05 and js()!=j0, (round(math.hypot(sp1[0]-sp0[0],sp1[1]-sp0[1]),2),' moved:',js()!=j0,))
for yw,f in ((0,'-Z'),(math.pi/2,'-X'),(math.pi,'Z'),(-math.pi/2,'X')):     # the camera readout: always there, with the way it faces
    g.ev("__v3dbg({yaw:%f})"%yw); pg.wait_for_timeout(300); w=dbg()['where']; chk('readout facing %s'%f, w.endswith('facing '+f) and w.startswith('X '), w)
chk_errors(g); done(g)
