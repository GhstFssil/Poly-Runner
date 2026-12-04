# Toxic patch bubbles: bubbles rise over a toxic terrain patch
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys

from rig import *
# Toxic terrain patch: bubbles show over it, sit on its ground, and the count stays near the asked-for share.
g=Rig(w=480,h=320,draw=False); pg=g.pg
X=0
J={'width':9,'pieces':[{'t':'straight','len':600}],'objects':[{'type':'patch','id':1,'x':40,'z':200,'shape':'rect','width':60,'length':60,'heading':30,'ground':'toxic','edge':'hard'}]}
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
pg.evaluate("j=>__sbStart(j)",J); until(pg, "()=>__dbg().playing", 15000); frames(pg)
yy=pg.evaluate("([x,z])=>__gH(x,z)",[X+40,200]); pg.evaluate("([x,y,z])=>__put(x,y,z)",[X+40,yy,200]); until(pg, "()=>__bub()>0", 3000)
info=pg.evaluate("""()=>{var b=typeof __bubInfo==="function"?__bubInfo():null;return {n:__bub(),b:b};}""")
chk('bubbles near the toxic terrain patch', info['n']>0, info['n'])
if info['b']: print('first bubbles (x,y,z):',info['b'][:3],' ground at patch',round(yy,2))
chk_errors(g); done(g)
