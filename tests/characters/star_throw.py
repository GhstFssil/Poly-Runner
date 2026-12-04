# Star Throw: throw timeline (held star leaves her hand), aim marker while charging, Comet's colours on the Power line and Segs (Molly keeps red)
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys
from rig import *
g=Rig(w=640,h=420,draw=False); pg=g.pg
C=lambda: pg.evaluate("__comet()")
pg.evaluate("document.getElementById('bDevT').click()"); pg.evaluate("document.getElementById('dtBlank').click(); document.getElementById('pcLast').click()"); pg.wait_for_timeout(2500)
c=C(); chk('Molly: red Segs, no Power line colour', c['segCol']=='ff2a1f' and c['line']=='', (c['segCol'],c['line']))
pg.evaluate("__setChar('comet')"); pg.wait_for_timeout(1500); c=C(); chk('Comet: her blue on Segs and the Power line', c['segCol']=='1fb2ff' and c['line'].startswith('rgb('), (c['segCol'],c['line']))
pg.evaluate("()=>{__put(0,__gH(0,-10),-10);__hd(0);__spd(0);__setPower(50)}"); pg.wait_for_timeout(500)
pg.keyboard.down('KeyE'); seen=[]
for i in range(12):
    pg.wait_for_timeout(120); c=C(); seen.append((c['thr'],c['held'],c['aim'],c['lvl']))
chk('charging: wind-up phase, star in hand, aim marker shown', seen[-1][:3]==(1,True,True), seen[-1])
pg.keyboard.up('KeyE'); tl=[]
for i in range(20):
    c=C(); tl.append((c['thr'],c['held'],len(c['stars']),c['aim'])); pg.wait_for_timeout(40)
ph=[t for i,t in enumerate(tl) if i==0 or t!=tl[i-1]]; chk('letting go: once the star flies it is out of her hand, the aim marker hides, phases run to 0', all(not t[1] for t in tl if t[2]>0) and any(t[2]>0 for t in tl) and all(not t[3] for t in tl) and ph[-1][0]==0 and not ph[-1][1], ph)
pg.evaluate("__setChar('molly')"); pg.wait_for_timeout(1200); c=C(); chk('back to Molly: red again', c['segCol']=='ff2a1f' and c['line']=='', (c['segCol'],c['line']))
chk_errors(g); done(g)
