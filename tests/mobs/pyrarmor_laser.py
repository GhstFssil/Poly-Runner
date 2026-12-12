# Pyrarmor and a Roost Gazer's laser: in Pyrarmor a half-heart laser does nothing (rounded down to 0), so it does not flash her hurt either; out of it, the same spot costs her hearts
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg
pg.evaluate("__setChar('brass')"); until(pg, "()=>__comet().char==='brass'", 10000); frames(pg)
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
J={'width':40,'pieces':[{'t':'straight','len':400}],'terrain':'','objects':[{'type':'gazer','id':12,'x':-20,'z':-100,'mode':'idle','height':9}]}
pg.evaluate("j=>__sbStart(j)",J); ticks(pg, 1.5)
pg.evaluate("()=>{window.__flashes=0;new MutationObserver(function(){if(document.getElementById('hurt').classList.contains('on'))__flashes++}).observe(document.getElementById('hurt'),{attributes:true,attributeFilter:['class']})}")
pg.evaluate("()=>{__put(-20,0,-60);__setHp(3);__setPower(10)}"); pg.keyboard.press('Digit2'); ticks(pg, 0.1)
chk('Pyrarmor on', pg.evaluate("__brass().pyr"))
pg.evaluate("()=>{__flashes=0}")
for i in range(30):                                   # 6 s in laser range (it fires every 2 s), Power kept up
    pg.evaluate("()=>{__put(-20,0,-85);__setPower(10)}"); ticks(pg, 0.2)
r=pg.evaluate("()=>[__state().hp,__flashes,__brass().pyr]"); print('in Pyrarmor: hp, hurt flashes, still on:',r)
chk('in Pyrarmor: lasers take nothing', r[0]==3 and r[2], r)
chk('in Pyrarmor: no hurt flash for a laser that does nothing', r[1]==0, r)
pg.evaluate("()=>__setPower(0)"); until(pg, "()=>!__brass().pyr", 5000); pg.evaluate("()=>{__flashes=0}")
ok=until(pg, "()=>{__put(-20,0,-85);return __state().hp<3}", 10000); r=pg.evaluate("()=>[__state().hp,__flashes]"); print('out of Pyrarmor: hp, hurt flashes:',r)
chk('out of Pyrarmor: the same spot costs half a heart, with a hurt flash', ok and r[0]==2.5 and r[1]>=1, r)
errs=[x for x in g.errs if 'flatShading' not in x and 'ERR_FAILED' not in x and 'GL Driver' not in x and 'GPU stall' not in x]; chk('no page errors', not errs, errs[:3])
done(g)
