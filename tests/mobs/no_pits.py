# No Pits: an old layout with a trapped Big Minion loads and the minion stands on the ground (no hole is dug)
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys

from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
J={'width':9,'pieces':[{'t':'straight','len':300}],'objects':[{'type':'bigminion','id':4,'x':30,'z':-100,'trapped':True,'idle':True}]}
pg.evaluate("j=>__sbStart(j)",J); ticks(pg, 1.5)
r=pg.evaluate("()=>{var e=__en().filter(q=>q.sbp&&q.act&&q.big)[0];return e?{fy:e.fy,ground:__gh(e.x,e.z),flat:__l3(30,-100)}:null}")
chk('a trapped Big Minion from an old layout stands on flat ground (no pit)', r and abs(r['fy']-r['ground'])<0.5 and abs(r['flat'])<0.01, r)
chk_errors(g); done(g)
