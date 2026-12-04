# Water Slowdown (stat.water, per character): her top speed loses that % fully under, in proportion to depth; 0 changes nothing;
# skimming on the surface (Comet's Water Skim) is not in the water.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import sys, os
from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg; ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
S=lambda: pg.evaluate("__state()")
LAKE={'version':2,'width':9,'terrain':'grass','pieces':[{'len':800}],'objects':[{'type':'start','id':1,'s':10,'u':0},{'type':'lake','id':2,'x':150,'z':-400,'radius':3000,'depth':40}]}
pg.evaluate("j=>__sbStart(j)", LAKE); pg.wait_for_timeout(1200); X=pg.evaluate("__L3X()")
pg.evaluate("document.getElementById('dvinvBtn').click()")   # Invulnerable: she does not run out of breath down there
pg.evaluate("__cfgSet('stat.top',40)"); pg.evaluate("__cfgSet('stat.accelT',1)")   # a quick climb to her top speed
def top_at(y_off, pct, t=1300):   # her steady speed (Zips) running W at a depth: place her y_off above the lake bed each step
    pg.evaluate("v=>__cfgSet('stat.water',v)", pct)
    gb=pg.evaluate("a=>__gH(a[0],a[1])",[X+150,-400])
    pg.evaluate("a=>{__pos(a[0],a[1],a[2]);__st({speed:0,vy:0,heading:Math.PI/2,yaw:Math.PI/2})}",[X+150,gb,-400])
    pg.keyboard.down('KeyW'); return steady()
def steady(pin=None):   # hold W till her speed settles (sim time depends on the frame rate here, so wait on the speed, not the clock)
    last=-1
    for i in range(80):
        pg.wait_for_timeout(250); v=S()['speed']/2
        if pin: pg.evaluate("a=>__pos(a[0],__gH(a[0],a[1]),a[1])",pin)   # back to the same spot each look, so the depth holds
        if i>3 and abs(v-last)<0.05: break
        last=v
    pg.keyboard.up('KeyW'); return round(v,1), 0
gb=pg.evaluate("a=>__gH(a[0],a[1])",[X+150,-400]); print('bed',round(gb,2))
base,_=top_at(0,0); half,_=top_at(0,50); full,_=top_at(0,100)
print('steady speeds at the bottom (fully under): 0% ->',base,' 50% ->',half,' 100% ->',full)
chk('0%: full top speed under water', abs(base-40)<1, base)
chk('50% fully under: half', abs(half-20)<1, half)
chk('100% fully under: she can not drive', full<1.5, full)
# half deep: a spot on the lake's slope where the bed is half her height under the surface, run along the shore so the depth holds
wy=pg.evaluate("a=>__wTop(a[0],a[1])",[X+150,-400]); H=3.6
d=0
for d in range(0,3000,5):
    if wy-pg.evaluate("a=>__gH(a[0],a[1])",[X+150+d,-400]) < H/2: break
lo,hi=d-5,d
for i in range(20):
    m=(lo+hi)/2
    if wy-pg.evaluate("a=>__gH(a[0],a[1])",[X+150+m,-400]) < H/2: hi=m
    else: lo=m
pg.evaluate("v=>__cfgSet('stat.water',v)", 50); gx=X+150+lo
pg.evaluate("a=>{__pos(a[0],__gH(a[0],a[1]),a[1]);__st({speed:0,vy:0,heading:0,yaw:0})}",[gx,-400]); pg.keyboard.down('KeyW'); hv=steady([gx,-400])[0]
dep=(wy-S()['y'])/H; print('half deep: depth',round(dep,2),'speed',hv)
chk('part deep, 50%: in proportion to depth', abs(hv-40*(1-0.5*dep))<1.5 and 0.1<dep<0.9, (hv, round(dep,2)))
# acceleration and friction at the bottom: the same share off her acceleration, onto her friction (x 1 + share); rates over sim time
def rate(pct, v0, drive):
    pg.evaluate("v=>__cfgSet('stat.water',v)", pct); gb=pg.evaluate("a=>__gH(a[0],a[1])",[X+150,-400])
    pg.evaluate("a=>{__pos(a[0],a[1],a[2]);__st({speed:a[3],vy:0,heading:Math.PI/2,yaw:Math.PI/2})}",[X+150,gb,-400,v0*2])
    if drive: pg.keyboard.down('KeyW')
    pg.wait_for_timeout(60); a=pg.evaluate("[window.__simT,__state().speed]")
    while True:
        pg.wait_for_timeout(30); b=pg.evaluate("[window.__simT,__state().speed]")
        if b[0]-a[0] >= 0.15: break
    pg.keyboard.up('KeyW'); return (b[1]-a[1])/(b[0]-a[0])/2
pg.evaluate("__cfgSet('stat.fric',40)")
a0,a5=rate(0,0,True),rate(50,0,True); f0,f5=-rate(0,30,False),-rate(50,30,False)
print('fully under, Zips/s: acceleration 0%%=%.1f 50%%=%.1f  friction 0%%=%.1f 50%%=%.1f'%(a0,a5,f0,f5))
chk('50% fully under: half the acceleration', abs(a5/a0-0.5)<0.05, round(a5/a0,3))
chk('50% fully under: friction x 1.5 (40 -> 60 Zips/s2; the slope'"'"'s pull, halved too, is a Zip or two at most)', abs((f5-f0)-20)<1.5, round(f5-f0,2))
def fall(pct):   # her downward acceleration in mid-water, fully under (Zips/s2)
    pg.evaluate("v=>__cfgSet('stat.water',v)", pct); gb=pg.evaluate("a=>__gH(a[0],a[1])",[X+150,-400])
    pg.evaluate("a=>{__pos(a[0],a[1],a[2]);__st({speed:0,vy:0})}",[X+150,gb+12,-400])
    pg.wait_for_timeout(60); a=pg.evaluate("[window.__simT,__state().vy]")
    while True:
        pg.wait_for_timeout(30); b=pg.evaluate("[window.__simT,__state().vy]")
        if b[0]-a[0] >= 0.15: break
    return -(b[1]-a[1])/(b[0]-a[0])/2
g0,g5=fall(0),fall(50); print('fully under, falling: 0%%=%.1f 50%%=%.1f Zips/s2'%(g0,g5))
chk('50% fully under: half the gravity', g0>5 and abs(g5/g0-0.5)<0.05, round(g5/g0,3))
pg.evaluate("__cfgSet('stat.water',50)")
pg.evaluate("j=>__sbStart(j)", {'version':2,'width':9,'pieces':[{'len':800}],'objects':[{'type':'start','id':1,'s':10,'u':0}]}); pg.wait_for_timeout(1200)
pg.keyboard.down('KeyW'); dry=steady()[0]
chk('dry ground: no slowdown', abs(dry-40)<1.5, dry)
SEA={'version':2,'width':9,'terrain':'ocean','pieces':[{'len':800}],'objects':[{'type':'start','id':1,'s':10,'u':0}]}
pg.evaluate("j=>__sbStart(j)", SEA); pg.wait_for_timeout(1200); pg.evaluate("__setChar('comet')"); pg.wait_for_timeout(1500); X=pg.evaluate("__L3X()")
pg.evaluate("__cfgSet('stat.water',100)"); pg.evaluate("__setPower(200)"); pg.keyboard.press('Digit2'); pg.wait_for_timeout(200)
pg.evaluate("a=>{__pos(a[0],a[1],a[2]);__st({speed:60,vy:0,heading:0,yaw:0})}",[X+80,-10,-200]); pg.keyboard.down('KeyW'); pg.wait_for_timeout(1500); s=S(); pg.keyboard.up('KeyW')
chk('Comet skimming (100% slowdown): on the surface is not in the water', s['speed']/2>25 and abs(s['y']+10)<0.6, (round(s['speed']/2,1), round(s['y'],2)))
print('ALL PASS' if ok else 'SOME FAILED'); g.close()
