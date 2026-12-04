# Comet: pick her, Star Throw (tap, charge, auto-release, cooldown, no power), Hover (cost, drain, float, own stats, no toxic/plates), Fly (lift), a star kills a minion and breaks a target, Molly keeps strafe
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys
from rig import *
g=Rig(w=640,h=420,draw=False); pg=g.pg
C=lambda: pg.evaluate("__comet()")
pg.evaluate("__setChar('comet')"); pg.wait_for_timeout(1500)   # (picking her through Character Select is ui/character_select.py)
c=C(); chk('playing as Comet, saved', c['char']=='comet' and pg.evaluate("localStorage.getItem('pr_char')")=='comet', c['char'])
J={'width':9,'pieces':[{'t':'straight','len':400}],'objects':[{'type':'minion','id':1,'x':0,'z':-390},{'type':'target','id':2,'x':0,'z':-80,'size':6,'height':3},{'type':'plate','id':3,'x':0,'z':-10,'width':8,'length':8}]}
pg.evaluate("document.getElementById('chBack').click()"); pg.evaluate("document.getElementById('bDevT').click()"); pg.evaluate("document.getElementById('dtBlank').click(); document.getElementById('pcLast').click()"); pg.wait_for_timeout(2000)
pg.evaluate("j=>__sbStart(j)",J); pg.wait_for_timeout(2000)
def put(x,z): pg.evaluate("([x,z])=>{__put(0+x,__gH(0+x,z),z);__hd(0);__spd(0)}",[x,z])
def wait_until(js,ms=15000):
    t=0
    while t<ms:
        if pg.evaluate(js): return True
        pg.wait_for_timeout(100); t+=100
    return False
put(0,0); pg.evaluate("__setPower(50)")
pg.keyboard.down('KeyQ'); pg.wait_for_timeout(60); pg.keyboard.up('KeyQ'); pg.wait_for_timeout(100); c=C()
chk('tap Q: costs 1 power and starts the cooldown', c['power']==49 and c['cool']>0, (c['power'],round(c['cool'],2)))
pg.keyboard.down('KeyE'); pg.wait_for_timeout(60); pg.keyboard.up('KeyE'); pg.wait_for_timeout(100); c=C(); chk('E during the cooldown: no star, no cost', len(c['stars'])==0 and c['power']==49, (len(c['stars']),c['power']))
wait_until("__comet().cool<=0")
pg.keyboard.down('KeyE'); wait_until("__comet().lvl>=2"); pg.keyboard.up('KeyE'); pg.wait_for_timeout(60); c=C()
chk('held E to 2 s: power 50-1-1-4=44', c['power']==44, c['power'])
wait_until("__comet().cool<=0")
pg.evaluate("__setPower(20)"); pg.keyboard.down('KeyQ'); ok=wait_until("!__comet().charging",20000); c=C(); pg.keyboard.up('KeyQ')
chk('held Q past 3 s: released by itself at level 3, power 20-1-6=13', ok and c['lvl']==3 and c['power']==13, (ok,c['lvl'],c['power']))
wait_until("__comet().cool<=0")
pg.evaluate("__setPower(2)"); pg.keyboard.down('KeyQ'); ok=wait_until("!__comet().charging",8000); c=C(); pg.keyboard.up('KeyQ')
chk('power 2, held: released when it could not pay', ok and c['power']<2, (c['lvl'],c['power']))
wait_until("__comet().cool<=0"); pg.evaluate("__setPower(0)"); pg.keyboard.press('KeyQ'); pg.wait_for_timeout(150); chk('power 0: no throw, no cooldown', not C()['cool']>0)
# star vs minion and target: charged once (1 heart) kills the minion
wait_until("__comet().cool<=0"); J2={'width':9,'pieces':[{'t':'straight','len':400}],'objects':[{'type':'minion','id':1,'x':0,'z':-30}]}; pg.evaluate("j=>__sbStart(j)",J2); pg.wait_for_timeout(1500); pg.evaluate("__setPower(50)"); put(0,-14)
mh=lambda: pg.evaluate("(function(){var e=__ens().filter(function(q){return q.x>-9e6&&q.x<9e6})[0];return e?[e.hearts,e.dead]:null})()")
print('minion before:',mh())
pg.keyboard.down('KeyQ'); wait_until("__comet().lvl>=1"); pg.keyboard.up('KeyQ'); pg.wait_for_timeout(1500); m=mh(); chk('a 1 s charged star kills a minion', m and m[1], m)
wait_until("__comet().cool<=0"); pg.evaluate("j=>__sbStart(j)",J); pg.wait_for_timeout(1500); pg.evaluate("__setPower(50)"); put(0,-60)
for i in range(2):
    pg.keyboard.press('KeyQ'); pg.wait_for_timeout(600); wait_until("__comet().cool<=0")
print('target after two plain stars (half a heart each):',pg.evaluate("__dbg().SB.targets.map(function(t){return [t.on,t.hp]})"))
# hover
put(0,0); pg.evaluate("__setPower(20)"); pg.keyboard.press('Digit2'); pg.wait_for_timeout(300); c=C()
chk('2: Hover on, costs power, lifts her body', c['hov'] and c['power']<20 and c['bodyY']>0, (c['power'],c['bodyY'],c['top']))
put(0,-10); pg.wait_for_timeout(800); chk('hovering does not press a plate', not pg.evaluate("__dbg().SB.plates[0].on"))
p0=C()['power']; pg.wait_for_timeout(2000); p1=C()['power']; chk('Hover drains power', p1<p0, (p0,p1))
pg.evaluate("__setPower(60)"); put(0,0); pg.keyboard.down('Space'); pg.wait_for_timeout(1500); c=C(); pg.keyboard.up('Space')
chk('Space held while hovering lifts her (Fly)', c['vy']>0 and c['power']<60, (c['y'],c['vy'],c['power']))
pg.keyboard.press('Digit2'); pg.wait_for_timeout(200); chk('2 again: Hover off', not C()['hov'])
# Molly: strafe still on Q/E, Barrier on 2
pg.evaluate("__setChar('molly')"); pg.wait_for_timeout(1200); put(0,0); x0=pg.evaluate("__dbg().x"); pg.keyboard.press('KeyE'); pg.wait_for_timeout(300)
dx=round(pg.evaluate("__dbg().x")-x0,2); chk('Molly: E still strafes, no star', abs(abs(dx)-2)<0.05 and len(C()['stars'])==0, dx)
chk_errors(g); done(g)
