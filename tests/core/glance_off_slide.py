# Glance-off slide: held into a tall ledge face at a slant, she loses 30 Zips on the first hit only, not again every second while she slides along it
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg
J={'version':2,'width':9,'terrain':'grass','pieces':[{'len':400}],'objects':[{'type':'start','id':1,'s':10,'u':0},{'type':'ledge','id':2,'s':40,'u':0,'height':12,'thickness':12}]}
pg.evaluate("j=>__sbStart(j)", J); ticks(pg, 1.2)
y0=pg.evaluate("__gH(0,-27)")
pg.evaluate("a=>{__pos(0,a,-27);__st({speed:80,vy:0,heading:0.5,yaw:0.5});__sg(0,0);}", y0)
drops=0; last=80
for i in range(180):   # about 3 s, one frame at a time
    frames(pg, 1); s=pg.evaluate("__state().speed")
    if last-s>=50: drops+=1   # a bump takes 30 Zips (60 units) at once
    last=s
print('  speed drops of 25 Zips or more:', drops, 'speed now', last)
chk('a slide along the face costs the 30 Zips once, not every second', drops<=1, drops)
chk_errors(g); done()
