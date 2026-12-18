# Big Minion rest: for 1.5 s after a Big Minion is damaged its touch does not hurt her; once the rest is over the same touch costs a heart
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg
J={'width':40,'pieces':[{'t':'straight','len':400}],'objects':[{'type':'bigminion','id':1,'x':0,'z':-60,'idle':True}]}
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
pg.evaluate("j=>__sbStart(j)",J); until(pg, "()=>__ens().filter(function(e){return e.act&&e.sbp}).length===1", 10000); ticks(pg, 0.5)
big=lambda: [e for e in pg.evaluate("__ens()") if e['act'] and e['sbp']][0]
pg.evaluate("document.getElementById('dvpower').click()"); pg.keyboard.press('Digit2'); until(pg, "()=>__ball()", 5000)
b=big()
# a stomp (Barrier up) costs it a heart: that starts its rest
pg.evaluate("([x,y,z])=>{__put(x,y,z);__vy(-6)}",[b['x'],b['fy']+b['H']+0.5,b['z']]); until(pg, "()=>__ens().filter(function(e){return e.act&&e.sbp})[0].hearts<3", 3000)
t0=pg.evaluate("performance.now()")
pg.keyboard.press('Digit2'); until(pg, "()=>!__ball()", 5000)       # Barrier down: its touch can hurt now
pg.evaluate("()=>__setHp(3)")
def touch():
    b=big(); pg.evaluate("([x,y,z])=>{__put(x,y,z);__spd(0)}",[b['x']+b['R']+0.3,b['fy'],b['z']]); ticks(pg, 0.1)
touch(); touch()
age=(pg.evaluate("performance.now()")-t0)/1000; hp=pg.evaluate("__dbg().hp")
print('rest age s',round(age,2),'hp',hp)
chk('under 1.5 s after its damage (rest on), it touches her and she keeps all hearts', age<1.4 and hp==3, (age, hp))
for i in range(40):                                   # keep touching until the rest is over (1.5 s) and a heart goes
    touch()
    if pg.evaluate("__dbg().hp")<3: break
age=(pg.evaluate("performance.now()")-t0)/1000; hp=pg.evaluate("__dbg().hp")
print('rest over: age s',round(age,2),'hp',hp)
chk('after the rest (1.5 s) the same touch costs a heart', hp<3 and age>=1.5, (age, hp))
chk_errors(g); done(g)
