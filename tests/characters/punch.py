# Brass's Punch (v210): tap Q/E punches for half a heart and knocks the mob back; held, each second (up to 2) adds half a heart, more knockback and a lunge;
# only what is within her reach straight ahead is hit; a punch breaks a Target; a charged punch kills a Minion; cooldown; no Power used; Molly's E still strafes
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys
from rig import *
g=Rig(w=640,h=420,draw=False); pg=g.pg
B=lambda: pg.evaluate("__brass()")
pg.evaluate("__setChar('brass')"); until(pg, "()=>__comet().char==='brass'", 10000); frames(pg)
pg.evaluate("document.getElementById('chBack').click()"); pg.evaluate("document.getElementById('bDevT').click()"); pg.evaluate("document.getElementById('dtBlank').click(); document.getElementById('pcLast').click()"); until(pg, "()=>__dbg().playing", 15000)
def start(objs):
    pg.evaluate("j=>__sbStart(j)",{'width':12,'pieces':[{'t':'straight','len':400}],'objects':objs}); ticks(pg, 1.5)
def put(x,z): pg.evaluate("([x,z])=>{__put(0+x,__gH(0+x,z),z);__setHd(0);__spd(0)}",[x,z]); ticks(pg, 0.2)
def wait_until(js,ms=8000):
    t=0
    while t<ms:
        if pg.evaluate(js): return True
        ticks(pg, 0.05); t+=50
    return False
mob=lambda: pg.evaluate("(function(){var e=__ens().filter(function(q){return q.act&&q.x>-9e6&&q.x<9e6})[0];return e?{h:e.hearts,dead:e.dead,z:e.z,x:e.x}:null})()")
chk('playing as Brass', B()['char']=='brass', B())
start([{'type':'bigminion','id':1,'x':0,'z':-30,'idle':True}]); put(0,-24.5)
m0=mob(); pg.evaluate("__setPower(10)")
pg.keyboard.down('KeyE'); ticks(pg, 0.06); pg.keyboard.up('KeyE'); ticks(pg, 0.5); m1=mob(); b=B()
chk('tap E: hits the Big Minion for half a heart', b['last']=='mob' and abs(m0['h']-m1['h']-0.5)<1e-6, (m0, m1, b))
chk('knocked away from her (back along -Z)', m1['z'] < m0['z']-0.5, m1['z']-m0['z'])
chk('no Power used', abs(pg.evaluate("__comet().power")-10)<1e-6)
pg.keyboard.press('KeyQ'); ticks(pg, 0.05); chk('Q during the cooldown does nothing', not B()['charging'])
wait_until("__brass().cool<=0 && __brass().ph===0")
put(0,mob()['z']+5.5); m1=mob()
pg.keyboard.down('KeyQ'); wait_until("__brass().lvl>=2",4000); ticks(pg, 0.3); chk('holds at full charge (2 s)', B()['charging'] and B()['lvl']==2)
pg.keyboard.up('KeyQ'); ticks(pg, 0.03); sp=B()['speed']; ticks(pg, 0.5); m2=mob()
chk('charged lunge: her speed jumps to about 15 Zips', sp>12, sp)
chk('2 s charged punch: 1.5 hearts', abs(m1['h']-m2['h']-1.5)<1e-6, (m1['h'], m2['h']))
d1=m1['z']-m0['z']; ticks(pg, 0.1)
wait_until("__brass().cool<=0 && __brass().ph===0")
put(0,mob()['z']+12); m3=mob(); pg.keyboard.press('KeyE'); ticks(pg, 0.5)
chk('out of reach (12 away): a miss', B()['last']=='miss' and mob()['h']==m3['h'], B()['last'])
wait_until("__brass().cool<=0 && __brass().ph===0")
put(0,mob()['z']-4); pg.keyboard.press('KeyE'); ticks(pg, 0.5)
chk('mob behind her: a miss', B()['last']=='miss', B()['last'])
start([{'type':'target','id':2,'x':0,'z':-30,'size':6,'height':3}]); put(0,-25.5)
for i in range(2):
    wait_until("__brass().cool<=0 && __brass().ph===0"); pg.keyboard.press('KeyE'); ticks(pg, 0.4)
chk('two plain punches break the Target', pg.evaluate("__dbg().SB.targets[0].on"), pg.evaluate("__dbg().SB.targets.map(function(t){return [t.on,t.hp]})"))
start([{'type':'minion','id':1,'x':0,'z':-30,'idle':True}]); put(0,-25)
wait_until("__brass().cool<=0 && __brass().ph===0")
pg.keyboard.down('KeyE'); wait_until("__brass().lvl>=1",3000); pg.keyboard.up('KeyE'); ticks(pg, 0.5)
chk('a 1 s charged punch kills a Minion', mob() is None or mob()['dead'], mob())
pg.evaluate("__setChar('molly')"); ticks(pg, 1.2); put(0,0); x0=pg.evaluate("__dbg().x"); pg.keyboard.press('KeyE'); ticks(pg, 0.4)
chk('Molly: E still strafes', abs(pg.evaluate("__dbg().x")-x0)>0.5)
errs=[e for e in g.errs if 'flatShading' not in e and 'ERR_FAILED' not in e and 'GPU stall' not in e]
chk('no page errors', not errs, errs[:3])
done()
g.close()
