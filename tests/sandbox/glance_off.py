# Glance-off: run into a ledge used as a wall at a slant, she slides along its face instead of staying stuck on it, the camera swung by the bump or held into the wall
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g=Rig(w=320,h=200,draw=False); pg=g.pg
J={'width':40,'pieces':[{'len':600}],'objects':[{'type':'ledge','id':1,'x':12,'z':-10,'heading':0,'bend':0,'length':400,'thickness':6,'height':14}]}
def start(deg):
    pg.evaluate("j=>__sbStart(j)",J); ticks(pg,0.5)
    pg.evaluate("a=>{__put(0,__gH(0,-60),-60);__yaw(a)}", -math.radians(deg))
start(60); pg.keyboard.down('w'); t=trace(pg,4); pg.keyboard.up('w')
hit=next((s for s in t if s['x']>7), None)
chk('at 60 degrees she reaches the ledge', hit is not None, t[-1]['x'])
chk('and runs on along its face', hit is not None and t[-1]['z']<hit['z']-30, (hit and hit['z'], t[-1]['z']))
for deg in [45,70]:
    start(deg); W={'w':True,'s':False,'a':False,'d':False,'jump':False}; zs=[]
    for i in range(30):
        pg.evaluate("a=>{__yaw(a[0]);__fstep(10,1000/60,a[1])}",[-math.radians(deg),W]); s=pg.evaluate("__state()"); zs.append(s['z'])
    chk('camera held at %d degrees into it, she keeps moving along it' % deg, zs[-1]<zs[10]-30 and s['x']<9 and s['hp']==3, (round(zs[10],1), round(zs[-1],1), round(s['x'],2), s['hp']))
    pg.reload(); ready(pg)
chk_errors(g); done(g)
