# Oceana Crags Act 2's ground ('crags2', Level 4): Crags 1's rock shelf and spikes, endless east, west and north (-Z), to a jagged east-west shore averaging Z +100
# with inlets 30 to 100 across, then Crags 1's sea (following her east and west); no Sink (nothing poisoned); the path is a deck at Crags 1's height; the Path Editor offers it
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import sys, os
from rig import *
g=Rig(w=640,h=420,draw=False); pg=g.pg
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
c2=lambda x,z: pg.evaluate("([x,z])=>__c2(x,z)",[x,z])
xs=list(range(-6000,6000,7))
sh=pg.evaluate("xs=>xs.map(function(x){return __c2(x,0)[2]})", xs)
mean=sum(sh)/len(sh)
chk('the shore averages Z +100', abs(mean-100)<2, round(mean,2))
chk('and is jagged (not a straight line)', max(sh)-min(sh)>20, (round(min(sh),1), round(max(sh),1)))
# inlets: along a line 25 inland of the shore, runs of water
row=pg.evaluate("xs=>xs.map(function(x){var r=__c2(x,0);return __c2(x,r[2]-25)[1]>0})", list(range(-6000,6000)))
runs=[]; n=0
for w in row+[False]:
    if w: n+=1
    elif n: runs.append(n); n=0
chk('inlets cut into the shore', len(runs)>=15, len(runs))
chk('inlets 30 to 100 across (measured 25 in, so a little narrower)', runs and max(runs)<=100 and min(runs)>=5 and sum(1 for r in runs if r>=25)>=len(runs)//2, (min(runs) if runs else 0, max(runs) if runs else 0))
deep=pg.evaluate("xs=>xs.filter(function(x){var r=__c2(x,0);return __c2(x,r[2]-60)[1]>0}).length", list(range(-6000,6000,3)))
chk('some inlets reach 60 inland', deep>0, deep)
# the rock and the sea
far=[c2(x,z)[0] for x,z in [(0,-300),(20000,-300),(-20000,-300),(0,-20000),(15000,-15000),(-30000,-8000)]]
chk('rock on every side, however far: never below the shelf', all(h>=34.9 for h in far), far)
hs=pg.evaluate("()=>{var m=0,n=0;for(var x=-2000;x<2000;x+=8)for(var z=-2000;z<-100;z+=8){var h=__c2(x,z)[0];if(h>m)m=h;if(h>100)n++;}return [m,n]}")
chk('spikes rise from the shelf, as on Crags 1', hs[0]>200 and hs[1]>500, hs)
sp=pg.evaluate("()=>{var w=0,n=0;for(var x=-1000;x<1000;x+=4)for(var z=-1000;z<-100;z+=4){var r=__c2(x,z);n++;if(r[1]<-50&&Math.abs(r[0]-35-r[3])>3.01&&r[0]<329.9)w++;}return [w,n]}")
chk("inland (over 50 from the shore): Crags 1's shelf (35) plus its spikes, at the same density", sp[0]==0, sp)
sea=[c2(x,400)[0] for x in (-9000,0,7777)]
chk('past the shore: the sea floor, far below the water', all(h<-100 for h in sea), sea)
sl=[c2(0,c2(0,0)[2]+d)[0] for d in (1,20,50)]
chk('the shore slopes down into the water', sl[0]>sl[1]>sl[2] and sl[2]<30, sl)
# in the game
pg.evaluate("__setChar('molly')"); pg.wait_for_timeout(800)
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); pg.wait_for_timeout(2500)
J={'width':12,'terrain':'crags2','pieces':[{'t':'straight','len':600,'ov':1}],'objects':[]}
pg.evaluate("j=>__sbStart(j)",J); pg.wait_for_timeout(2500)
d=pg.evaluate("(function(d){return [d.level, d.SB.terrain, d.SB.waterY, d.y]})(__dbg())")
chk('a crags2 layout loads, sea at Crags 1 water height', d[0]==3 and d[1]=='crags2' and d[2]==30, d)
chk('the path is a deck at Crags 1 height (40)', abs(pg.evaluate("__gH(0,-200)")-40)<0.6, pg.evaluate("__gH(0,-200)"))
chk('off the path: the rock', abs(pg.evaluate("__gH(300,-300)")-c2(300,-300)[0])<0.6, (pg.evaluate("__gH(300,-300)"), c2(300,-300)))
hp0=pg.evaluate("__dbg().hp")
for i in range(12):
    pg.evaluate("()=>{var x=500,z=-500;__put(x,__gH(x,z),z);__spd(0)}"); pg.wait_for_timeout(250)
chk('nothing poisoned: standing on the rock costs nothing', pg.evaluate("__dbg().hp")==hp0, (hp0, pg.evaluate("__dbg().hp")))
pg.evaluate("()=>{__put(8000,__gH(8000,-400),-400);__spd(0)}"); pg.wait_for_timeout(1200)
sx=pg.evaluate("(function(d){return d.SB.sea4?d.SB.sea4.position.x:null})(__dbg())")
chk('the sea follows her east', sx is not None and abs(sx-8000)<=500, sx)
chk('far east the rock is still there', pg.evaluate("__gH(8000,-400)")>=34.9, pg.evaluate("__gH(8000,-400)"))
errs=[e for e in g.errs if not e.startswith('C:')]
chk('no page errors', not errs, errs[:3])
print('ALL PASS' if ok else 'SOME FAILED')
g.close()
