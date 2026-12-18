# Power refill: beating a minion with a stomp adds 5 to the Power Line, a Big Minion (2 stomps) 20
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg
J={'width':9,'pieces':[{'t':'straight','len':400}],'objects':[{'type':'minion','id':1,'x':0,'z':-60,'idle':True},{'type':'bigminion','id':2,'x':40,'z':-60,'idle':True}]}
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
pg.evaluate("j=>__sbStart(j)",J); until(pg, "()=>__ens().filter(function(e){return e.act&&e.sbp}).length===2", 10000); ticks(pg, 0.5)
pg.evaluate("document.getElementById('dvpower').click()"); pg.keyboard.press('Digit2'); until(pg, "()=>__ball()", 5000)
def mobs(): return [e for e in pg.evaluate("__ens()") if e['act'] and e['sbp']]
# in one page call: drop her on its head (feet 0.5 above, falling), then watch each frame until it is dead (or 4 s): the biggest rise of the Power Line from one frame to the next
RISE="a=>new Promise(function(res){var n=a[0],best=0,t0=performance.now(),m=__ens().filter(function(e){return e.i===n})[0];__put(m.x,m.fy+m.H+0.5,m.z);__vy(-6);var last=__dbg().segs;(function s(){var v=__dbg().segs;best=Math.max(best,v-last);last=v;var d=__ens().filter(function(e){return e.i===n})[0].dead;if(d||performance.now()-t0>4000)return res({rise:best,dead:d});requestAnimationFrame(s)})()})"
def beat(i):
    # drop her on its head until it is dead; the biggest rise of the Power Line from one frame to the next (the Barrier only drains it between)
    pg.evaluate("v=>__setPower(v)",30); ticks(pg, 0.1)
    best=0
    for n in range(6):
        e=[m for m in mobs() if m['i']==i][0]
        if e['dead']: break
        r=pg.evaluate(RISE,[i]); best=max(best,r['rise'])
        if r['dead']: break
        ticks(pg, 1.0)
    return best, [m for m in pg.evaluate('__ens()') if m['i']==i][0]['dead']
E=mobs(); m=[e for e in E if not e['big']][0]; b=[e for e in E if e['big']][0]
r1=beat(m['i']); print('minion',r1); chk('beating a minion adds 5 to the Power Line', r1[1] and abs(r1[0]-5)<0.5, r1)
r2=beat(b['i']); print('Big Minion',r2); chk('beating a Big Minion adds 20 to the Power Line', r2[1] and abs(r2[0]-20)<0.5, r2)
chk_errors(g); done(g)
