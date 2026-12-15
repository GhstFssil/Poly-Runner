# Faceplant instead of damage: a hit that would cost a heart, into a ledge no higher than half her Collision Box Height, puts her on top skidding on her face; a higher one still bumps
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg
def run(H, zips):   # run head-on into a ledge H high; (hearts lost, Faceplant, her height, z)
    J={'version':2,'width':9,'terrain':'grass','pieces':[{'len':400}],'objects':[{'type':'start','id':1,'s':10,'u':0},{'type':'ledge','id':2,'s':40,'u':0,'height':H,'thickness':12}]}
    pg.evaluate("j=>__sbStart(j)", J); ticks(pg, 1.2)
    y0=pg.evaluate("__gH(0,-27)"); hp=pg.evaluate("__dbg().hp")
    pg.evaluate("a=>{__pos(0,a[0],-27);__st({speed:a[1]*2,vy:0,heading:0,yaw:0});__sg(0,0);}", [y0, zips])
    for i in range(30):
        frames(pg, 1); d=pg.evaluate("[__dbg().hp,__lh()[3],__state().y,__state().z,__state().speed]")
        if d[1] or d[0]<hp or d[3]<-45: break
    print('  ledge', H, 'at', zips, 'Zips:', hp, d)
    return hp-d[0], d[1], d[2]-y0, d[4]
lost,fp,up,spd=run(1.5, 70)
chk('1.5 ledge at 70 Zips: a Faceplant, no heart lost', fp and lost==0, (lost,fp))
chk('she is up on it and keeps her speed', up>1.2 and spd>125, (up,spd))
lost,fp,up,spd=run(3, 70)
chk('3 ledge at 70 Zips: bumps as before (a heart, no Faceplant)', not fp and lost==1, (lost,fp))
chk_errors(g); done()
