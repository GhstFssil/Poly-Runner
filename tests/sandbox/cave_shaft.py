# Cave Shaft: a cave joined to a shaft heads the way the shaft faces (plus its turn), as the editor draws it
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys,math

from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
for srot,turn in [(0,0),(90,0),(45,30)]:
  J={'width':9,'pieces':[{'t':'straight','len':300}],'objects':[
    {'type':'cave','id':1,'x':40,'z':-100,'rot':srot,'shape':'rect','width':8,'height':8,'angle':85,'length':30},
    {'type':'cave','id':2,'after':1,'turn':turn,'x':40,'z':-100,'rot':0,'shape':'rect','width':8,'height':8,'angle':10,'length':40}]}
  pg.evaluate("j=>__sbStart(j)",J); ticks(pg, 1.5)
  r=pg.evaluate("()=>__dbg().SB.caves.map(c=>c.shaft?['shaft',c.shaft.th*180/Math.PI]:c.end?['tunnel',(c.end.hd)*180/Math.PI]:['?'])")
  want=srot+turn; got=r[1][1] if r[1][0]=='tunnel' else None
  chk('shaft rot %d, turn %d: tunnel heads %d'%(srot,turn,want), got is not None and abs(((got-want)+180)%360-180)<0.5, r)
done(g)
