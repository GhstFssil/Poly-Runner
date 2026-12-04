# Comet's Water Skim: in Hover at 25 Zips or more, water holds her up (the sea and a lake); slower, or out of Hover, or
# another character, she sinks; already under the surface, she is not lifted out.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys, os
from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg; ok=True
S=lambda: pg.evaluate("__state()")
def start(lay, ch):
    pg.evaluate("j=>__sbStart(j)", lay); ticks(pg, 1.2); pg.evaluate("c=>__setChar(c)", ch); ticks(pg, 1.5)
    return pg.evaluate("__L3X()")
def run(x, y, z, zips, hover, hold=True, t=1500):
    pg.keyboard.up('KeyW'); pg.evaluate("__setPower(200)")
    if hover and not (pg.evaluate("__comet()")['hov']): pg.keyboard.press('Digit2')
    if not hover and pg.evaluate("__comet().hov"): pg.keyboard.press('Digit2')
    pg.evaluate("a=>{__pos(a[0],a[1],a[2]);__st({speed:a[3],vy:0,heading:0,yaw:0})}", [x, y, z, zips*2])
    if hold: pg.keyboard.down('KeyW')
    ys=[]; z0=pg.evaluate("__dbg().z")
    for i in range(t//100):   # a look every 0.1 s of game time; holding W, she is kept at the asked speed (W alone would keep speeding her up)
        ticks(pg, 0.1); s=S()
        if abs(s['z']-z0)>60 and abs(s['y'])<0.5: break   # drowned and back at the start: the run is over
        ys.append(round(s['y'],2)); z0=s['z']
        if hold: pg.evaluate("v=>__st({speed:v})", zips*2)
    pg.keyboard.up('KeyW'); s=S(); return ys, s
SEA={'version':2,'width':9,'terrain':'ocean','pieces':[{'len':800}],'objects':[{'type':'start','id':1,'s':10,'u':0}]}
X=start(SEA,'comet')
ys,s=run(X+80,-9,-200,30,True); print('sea, hover 30 Zips', ys[-5:], round(s['speed']/2,1))
chk('sea, Hover, 30 Zips: held up at the surface', all(abs(y+10)<0.6 for y in ys[3:]) and s['grounded'], (ys[-1], s['grounded']))
ys,s=run(X+80,-9,-200,15,True,hold=False); print('sea, hover 15', ys[-5:])
chk('sea, Hover, 15 Zips: she sinks', ys[-1] < -12, ys[-1])
ys,s=run(X+80,-9,-200,30,False); chk('sea, no Hover, 30 Zips: she sinks', ys[-1] < -12, ys[-1])
ys,s=run(X+80,-20,-200,40,True); chk('already under: not lifted out', max(ys) < -11, max(ys))
X=start(SEA,'molly'); ys,s=run(X+80,-9,-200,40,False); chk('Molly at 40 Zips: she sinks', ys[-1] < -12, ys[-1])
LAKE={'version':2,'width':9,'terrain':'grass','pieces':[{'len':800}],'objects':[{'type':'start','id':1,'s':10,'u':0},{'type':'lake','id':2,'x':120,'z':-300,'radius':500,'depth':30}]}
X=start(LAKE,'comet'); wy=pg.evaluate("(function(){var r=null;try{r=__l3?null:null}catch(e){}return r})()")
gb=pg.evaluate("a=>__gH(a[0],a[1])",[X+120,-300]); print('lake bed', round(gb,2))
ys,s=run(X+120,gb+40,-180,35,True,t=1500); print('lake, hover 35', ys[-6:])   # 1.5 s of game time: still over open water (by 2.3 s she reaches the shore)
chk('lake, Hover, 35 Zips: held up above the bed', ys[-1] > gb + 3 and max(ys[-4:])-min(ys[-4:]) < 0.05, (ys[-1], round(gb,2)))
done(g)
