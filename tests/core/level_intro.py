# Level Intro: an official level starts with the camera in front of her and "3, 2, 1, Go!"; she and the clock wait for Go!, then the camera is in its place behind her
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg
ready(pg); pg.evaluate("__intro(3)")
pg.evaluate("(ids)=>ids.forEach(function(i){document.getElementById(i).click()})", ['bLevels','bLevel1','pcLast'])
chk('the level is playing', until(pg,"()=>__dbg().playing"))
read="(()=>{var s=__state(),c=__intro();return {t:c[0],txt:c[1],hid:c[2],x:s.x,z:s.z,timer:document.getElementById('timer')&&document.getElementById('timer').textContent}})()"
pg.keyboard.down('w'); a=pg.evaluate(read); frames(pg,10); b=pg.evaluate(read)
chk('it counts down from 3', a['t']>2 and a['txt']=='3' and not a['hid'], a)
chk('holding W she waits, and so does the clock', abs(b['z']-a['z'])<0.01 and abs(b['x']-a['x'])<0.01 and b['timer']==a['timer'], (a,b))
chk('then Go!', until(pg,"()=>__intro()[0]===0&&__intro()[1]==='Go!'",60000))
chk('after Go! she runs (W held all along)', until(pg,"a=>Math.hypot(__state().x-a[0],__state().z-a[1])>3",30000,[a['x'],a['z']]))
chk('Go! goes away', until(pg,"()=>__intro()[2]",30000))
chk_errors(g); done()
