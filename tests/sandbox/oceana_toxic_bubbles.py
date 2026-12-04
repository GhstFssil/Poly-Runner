# Oceana toxic bubbles: bubbles rise off Oceana's poisoned low ground, none on the path, under the cap
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys

from rig import *
# Oceana ground (terrain 'level2'): bubbles rise off the poisoned low ground near her (there were none before), none on the path, and they stay under the cap. (Hearts lost is shown but timing-dependent.)
g=Rig(w=480,h=320,draw=False); pg=g.pg
X=0
J={'width':20,'terrain':'level2','pieces':[{'t':'straight','len':1200}],'objects':[]}
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
pg.evaluate("j=>__sbStart(j)",J); until(pg, "()=>__dbg().playing", 15000); frames(pg)
res=[]
for x,z in [(1672,-1000),(1700,-900),(1620,-1150),(1672,-1300),(1550,-800),(0,-300)]:
    pg.evaluate("j=>__sbStart(j)",J); until(pg, "()=>__dbg().playing", 15000); frames(pg)
    yy=pg.evaluate("([x,z])=>__gH(x,z)",[X+x,z]); hp0=pg.evaluate("__dbg().hp")
    for k in range(16):   # up to 4 s (wall clock, like the toxic hurt), kept on the spot
        pg.evaluate("([x,y,z])=>__put(x,y,z)",[X+x,yy,z])
        if until(pg, "()=>__bub()>0", 250): break
    res.append((x,z,round(yy,1),pg.evaluate("__bub()"),hp0-pg.evaluate("__dbg().hp")))
cells=pg.evaluate("(function(){var m=__dbg().SB.toxCells,a=[];if(m)m.forEach(function(v){if(v)a.push(v[1])});a.sort(function(p,q){return p-q});return [m?m.size:0,a.length,a[0],a[a.length-1]]})()")
print('poisoned cells cached (looked at, poisoned, lowest y, highest y):',cells)
print('(x, z, ground y, bubbles, hearts lost):',res)
chk('bubbles at every poisoned spot', all(r[3]>0 for r in res[:5]))
chk('none on the plain path', res[5][3]==0)
chk('all under the cap of 500', all(r[3]<=500 for r in res))
chk_errors(g); done(g)
