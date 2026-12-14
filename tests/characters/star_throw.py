# Star Throw: throw timeline (held star leaves her hand), aim marker while charging, Comet's colours on the Power line and Segs (Molly keeps red)
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys
from rig import *
g=Rig(w=640,h=420,draw=False); pg=g.pg
C=lambda: pg.evaluate("__comet()")
pg.evaluate("document.getElementById('bDevT').click()"); pg.evaluate("document.getElementById('dtBlank').click(); document.getElementById('pcLast').click()"); until(pg, "()=>__dbg().playing", 15000)
c=C(); chk('Molly: red Segs, no Power line colour', c['segCol']=='ff2a1f' and c['line']=='', (c['segCol'],c['line']))
pg.evaluate("__setChar('comet')"); ticks(pg, 1.5); c=C(); chk('Comet: her blue on Segs and the Power line', c['segCol']=='1fb2ff' and c['line'].startswith('rgb('), (c['segCol'],c['line']))
pg.evaluate("()=>{__put(0,__gH(0,-10),-10);__setHd(0);__spd(0);__setPower(50)}"); ticks(pg, 0.5)
pg.keyboard.down('KeyE')
ok=until(pg, "()=>{var c=__comet();return c.thr===1&&c.held&&c.aim}", 3000); c=C()
chk('charging: wind-up phase, star in hand, aim marker shown', ok, (c['thr'],c['held'],c['aim'],c['lvl']))
until(pg, "()=>__comet().lvl>=1", 3000)   # charged enough to throw
pg.keyboard.up('KeyE'); frames(pg, 1)   # the release is drawn (the aim marker hides on the game's next frame)
pg.evaluate("()=>{window.__tl=[];(function f(){var c=__comet();__tl.push([c.thr,c.held,c.stars.length,c.aim]);if(__tl.length<120)requestAnimationFrame(f)})()}")   # every frame after she lets go
until(pg, "()=>__tl.length>=120", 30000); tl=[tuple(t) for t in pg.evaluate("__tl")]
ph=[t for i,t in enumerate(tl) if i==0 or t!=tl[i-1]]; chk('letting go: once the star flies it is out of her hand, the aim marker hides, phases run to 0', all(not t[1] for t in tl if t[2]>0) and any(t[2]>0 for t in tl) and all(not t[3] for t in tl) and ph[-1][0]==0 and not ph[-1][1], ph)
pg.evaluate("__setChar('molly')"); ticks(pg, 1.2); c=C(); chk('back to Molly: red again', c['segCol']=='ff2a1f' and c['line']=='', (c['segCol'],c['line']))
chk_errors(g); done(g)
