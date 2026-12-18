# Level Intro: she and the clock wait for Go!, so a breath held under water waits too
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg
LAKE={'version':2,'width':9,'terrain':'grass','pieces':[{'len':800}],'objects':[{'type':'start','id':1,'s':10,'u':0},{'type':'lake','id':2,'x':150,'z':-400,'radius':3000,'depth':40}]}
ready(pg); pg.evaluate("__intro(30)")      # a long intro
pg.evaluate("j=>__sbStart(j)", LAKE); frames(pg, 20); X=pg.evaluate("__L3X()")
gb=pg.evaluate("a=>__gH(a[0],a[1])",[X+150,-400])
pg.evaluate("a=>__pos(a[0],a[1],a[2])",[X+150,gb,-400])
chk('the intro is counting', until(pg,"()=>__intro()[0]>0"), pg.evaluate("__intro()"))
frames(pg, 90)
chk('under water but waiting for Go!, the breath has not started to run down', pg.evaluate("__br()[1]")<0.05, pg.evaluate("__br()"))
chk_errors(g); done()
