# Stomp and damage tiers: with the Barrier, landing on the top quarter of a mob's head costs it a heart and bounces her; without it, the same bounce and no damage; lower on the head is no stomp and harmless
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys,json

from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg
X=0
J={'width':9,'pieces':[{'t':'straight','len':400}],'objects':[{'type':'minion','id':1,'x':0,'z':-60,'idle':True},{'type':'bigminion','id':2,'x':40,'z':-60,'idle':True}]}
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
def start():
    pg.evaluate("j=>__sbStart(j)",J); pg.wait_for_timeout(1200)   # wall time on purpose: a state wait here (both mobs awake) made the 120 ms drop below flaky
    E=[e for e in pg.evaluate("__ens()") if e['act'] and e['sbp']]; return E
def drop(e,dy,ball,vy0=-6):
    # her feet dy above the top of its head (negative: below the top), falling
    if ball and not pg.evaluate("__ball()"): pg.evaluate("document.getElementById('dvpower').click()"); pg.keyboard.press('Digit2'); until(pg, "()=>__ball()", 5000)
    hp0=pg.evaluate("__dbg().hp")
    pg.evaluate("([x,y,z])=>{__put(x,y,z);__vy(%f)}"%vy0,[e['x'],e['fy']+e['H']+dy,e['z']]); pg.wait_for_timeout(120)   # wall time on purpose: ticks(pg, 0.12) lets her land again and fails the below-the-top case
    vy=pg.evaluate("__vy()"); E2={q['i']:q for q in pg.evaluate("__ens()")}; q=E2[e['i']]
    return {'dead':q['dead'],'hearts':q['hearts'],'herVy':round(vy,1),'herHp':pg.evaluate("__dbg().hp"),'hp0':hp0}
E=start(); m=[e for e in E if not e['big']][0]; b=[e for e in E if e['big']][0]
print('minion H',round(m['H'],2),'big H',round(b['H'],2),'| stomp speeds (Zips)',m['stomp'],b['stomp'])
r=drop(m,0.5,True); print(r); chk('Barrier, minion, on its head: the stomp kills it and bounces her, unhurt', r['dead'] and r['herVy']>0 and r['herHp']==r['hp0'], r)
E=start(); m=[e for e in E if not e['big']][0]
r=drop(m,-0.45,True); print(r); chk('Barrier, minion, feet 0.45 below the top of its head: no stomp', not r['dead'] and r['hearts']==1 and r['herVy']<0, r)
E=start(); b=[e for e in E if e['big']][0]
r=drop(b,0.5,True); print(r); chk('Barrier, Big Minion, on its head: one heart and the bounce', r['hearts']==2 and r['herVy']>0 and r['herHp']==r['hp0'], r)
E=start(); b=[e for e in E if e['big']][0]
r=drop(b,0.5,False); print(r); chk('no Barrier, Big Minion, on its head: the bounce, no damage either way', r['hearts']==3 and r['herVy']>0 and r['herHp']==r['hp0'], r)
E=start(); m=[e for e in E if not e['big']][0]
r=drop(m,-0.45,False,-1); print(r); chk('no Barrier, minion, into the side of its head: no bounce, and its head does not hurt her', r['hearts']==1 and r['herVy']<0 and r['herHp']==r['hp0'], r)
chk_errors(g); done(g)
