# View 3D: the Path Editor's 3D View (replaces Live preview): free camera, Molly hidden, game paused, Space locks the mouse, WASD/Q/E fly,
# crosshair, the selection ringed and F flies to it, edits rebuild round the camera, layout 3D | Shortcuts | Inspector | map
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys, math

from rig import *
g=Rig(w=1600,h=900,draw=True); pg=g.pg
S="document.getElementById('peHost').shadowRoot"
pg.click('#bDevT'); pg.click('#dtPath'); until(pg, "()=>{var h=document.getElementById('peHost');return !!(h&&h.__pe&&h.shadowRoot&&h.shadowRoot.getElementById('pePlay'))}", 15000)
g.ev(S+".getElementById('peL1').click()"); frames(pg, 3)
g.ev(S+".getElementById('pe3D').click()"); frames(pg, 3)
d=g.ev("__v3dbg()")
chk('on, Molly hidden, paused (expect True False False)', d['on'] and not d['molly'] and not d['playing'], (d['on'],d['molly'],d['playing'],))
chk('crosshair shown, 3D View 45% wide (expect True ~720)', d['hair'] and abs(d['stageW']-720)<20, (d['hair'],round(d['stageW']),))
chk('sees farther (expect far 850, view 820)', d['far']==850 and d['view']==820, (d['far'],d['view'],'| chunks built',d['chunks'],))
lay=g.ev("(function(){var R=%s;function b(id){var r=R.getElementById(id).getBoundingClientRect();return [r.x,r.x+r.width];}return {k:b('keys'),s:b('side'),c:b('cv'),v3:R.querySelector('.app').classList.contains('v3')}})()"%S)
chk('order 3D | Shortcuts | side | map (expect True)', d['stageW']<=lay['k'][0]<lay['k'][1]<=lay['s'][0]<lay['s'][1]<=lay['c'][0] and lay['v3'], (d['stageW']<=lay['k'][0]<lay['k'][1]<=lay['s'][0]<lay['s'][1]<=lay['c'][0],'| .app.v3',lay['v3'],))
g.ev("__v3dbg({sp:400})"); pg.mouse.click(300,450); frames(pg, 3); pg.keyboard.press(' '); frames(pg, 3)
d0=g.ev("__v3dbg()"); chk('Space locks the mouse (expect True)', d0['locked'], (d0['locked'],))
if d0['locked']:
    pg.keyboard.down('w'); pg.wait_for_timeout(600); pg.keyboard.up('w'); d1=g.ev("__v3dbg()")   # key holds here are timed input (the 3D View flies on wall time)
    dx,dz=d1['x']-d0['x'],d1['z']-d0['z']; fx,fz=-math.sin(d0['yaw']),-math.cos(d0['yaw'])
    chk('W flies forward (expect True)', math.hypot(dx,dz)>2 and dx*fx+dz*fz>0, (math.hypot(dx,dz)>2 and dx*fx+dz*fz>0,round(dx,1),round(dz,1),round(d1['y']-d0['y'],1),))
    pg.keyboard.down('q'); pg.wait_for_timeout(400); pg.keyboard.up('q'); d2=g.ev("__v3dbg()"); chk('Q goes up (expect True)', d2['y']>d1['y']+1, (d2['y']>d1['y']+1,))
    pg.keyboard.down('e'); pg.wait_for_timeout(400); pg.keyboard.up('e'); d3=g.ev("__v3dbg()"); chk('E goes down (expect True)', d3['y']<d2['y']-1, (d3['y']<d2['y']-1,))
    chk('the paused game did not move her (expect False)', not g.ev('__dbg().playing'), (g.ev("__dbg().playing"),))
    pg.keyboard.press(' '); frames(pg, 3); chk('Space again frees the mouse (expect False)', not g.ev("__v3dbg()['locked']"), (g.ev("__v3dbg()['locked']"),))
    d4=g.ev("__v3dbg()"); pg.keyboard.down('w'); pg.wait_for_timeout(300); pg.keyboard.up('w'); d5=g.ev("__v3dbg()"); chk('unlocked, W does not fly (expect True)', abs(d5['x']-d4['x'])+abs(d5['z']-d4['z'])<0.01, (abs(d5['x']-d4['x'])+abs(d5['z']-d4['z'])<0.01,))
# the selection: a ring at the stamp; F flies to it
n=g.ev("(function(){var j=JSON.parse(document.getElementById('peHost').__pe.json());for(var i=0;i<j.objects.length;i++)if(j.objects[i].type==='tree')return i;return -1})()")
g.ev("document.getElementById('peHost').__pe.pick(%d)"%n); frames(pg, 3)
d=g.ev("__v3dbg()"); chk('selected stamp ringed (expect 1)', len(d['marks'])==1, (len(d['marks']),d['ids'],))
pg.keyboard.press('f'); frames(pg, 3); d=g.ev("__v3dbg()")
m=d['marks'][0] if d['marks'] else [0,0,0]; dist=math.dist([d['x'],d['y'],d['z']],m)
chk('F flies to it (expect 20-60 away, looking down)', 20<=dist<=60 and d['pitch']<0, (round(dist,1),round(d['pitch'],2),))
frames(pg, 3); d=g.ev("__v3dbg()"); chk('camera there, sun just ahead of it (expect True)', math.dist(d['cam'],[d['x'],d['y'],d['z']])<0.01 and math.hypot(d['sun'][0]-d['x'],d['sun'][1]-d['z'])<40, (math.dist(d['cam'],[d['x'],d['y'],d['z']])<0.01, math.hypot(d['sun'][0]-d['x'],d['sun'][1]-d['z'])<40,))
# an edit rebuilds round the camera, which stays put
before=g.ev("__v3dbg()"); g.ev(S+".getElementById('pe3DMsg').textContent=''"); g.ev("(function(){var H=document.getElementById('peHost');var j=JSON.parse(H.__pe.json());j.width=(j.width||9)+1;H.__pe.load(j);})()"); until(pg, "()=>%s.getElementById('pe3DMsg').textContent.indexOf('Rebuilt')>=0"%S, 8000)
after=g.ev("__v3dbg()"); msg=g.ev(S+".getElementById('pe3DMsg').textContent")
chk('rebuilt, camera kept (expect True)', math.dist([before['x'],before['z']],[after['x'],after['z']])<0.01, (math.dist([before['x'],before['z']],[after['x'],after['z']])<0.01,'|',msg[:40],))
# fly far: the world is built round the camera, not round her
g.ev("__v3dbg({x:__v3dbg().x+700})"); frames(pg, 3)
near=g.ev("(function(){var d=__v3dbg();return d.chunks})()"); chk('chunks still built after flying 700 away', near>0, (near,))
# off: back to the editor alone
g.ev(S+".getElementById('pe3D').click()"); frames(pg, 3)
d=g.ev("__v3dbg()"); chk('off: Molly back, crosshair gone, full width, far back (expect False True False 1600 700)', not d['on'] and d['molly'] and not d['hair'] and round(d['stageW'])==1600 and round(d['far'])==700, (d['on'],d['molly'],d['hair'],round(d['stageW']),round(d['far']),))
chk('.app.v3 gone (expect False)', not g.ev(S+".querySelector('.app').classList.contains('v3')"), (g.ev(S+".querySelector('.app').classList.contains('v3')"),))
chk_errors(g); g.close()
# Play in Sandbox straight from the 3D View: she runs, seen from behind, at full width
g=Rig(w=1600,h=900,draw=False); pg=g.pg
pg.click('#bDevT'); pg.click('#dtPath'); until(pg, "()=>{var h=document.getElementById('peHost');return !!(h&&h.__pe&&h.shadowRoot&&h.shadowRoot.getElementById('pePlay'))}", 15000)
g.ev(S+".getElementById('peL1').click()"); frames(pg, 3)
g.ev(S+".getElementById('pe3D').click()"); frames(pg, 3)
g.ev(S+".getElementById('pePlay').click()"); until(pg, "()=>__dbg().playing", 10000); frames(pg, 5)
d=g.ev("__v3dbg()"); chk('Play from the 3D View (expect False True True 1600 False)', not d['on'] and d['molly'] and d['playing'] and round(d['stageW'])==1600 and not d['hair'], (d['on'],d['molly'],d['playing'],round(d['stageW']),d['hair'],))
chk_errors(g); done(g)
