# Near-vertical face: jumping into a sheer 30-unit face again and again never climbs it
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys,json,math

from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg
J={'width':9,'pieces':[{'t':'straight','len':400}],'objects':[{'type':'ledge','id':1,'x':-30,'z':-60,'heading':90,'bend':0,'length':60,'thickness':20,'height':30}]}
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
pg.evaluate("j=>__sbStart(j)",J); ticks(pg, 1.5)
gr=[(z,round(pg.evaluate("([x,z])=>__gH(x,z)",[0,z]),1)) for z in (-44,-46,-47,-48,-49,-50,-52)]; chk('the ledge is a sheer 30-unit face', gr[0][1]==0 and gr[-1][1]==30, gr)
pg.evaluate("__put(0,0,-42)"); ticks(pg, 0.3)
pg.keyboard.down('KeyW'); ys=[]
for i in range(16):
    pg.keyboard.press('Space'); ticks(pg, 0.45)
    d=pg.evaluate("(d=>({y: d.y, grounded: d.grounded, gr: d.gr}))(__dbg())"); ys.append((round(d['y'],1),0,d.get('grounded',d.get('gr'))))
pg.keyboard.up('KeyW')
chk('jumping into it 16 times does not climb it', max(y for y,z,gr in ys)<10, [y for y,z,gr in ys])
chk_errors(g); done(g)
