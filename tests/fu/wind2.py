# Wind, part 2: the streaks show from up to 100 units outside a wind and through its whole height (so downward wind shows too);
# Up/Down runs -180 to 180, and past +-90 it tips over the top (-135 is -45 blowing the other way); Tilt With the Ground adds the
# ground's slope the way it blows. Path Editor round trip of both
import sys, os, json, math; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from righ import *
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
def W(**k):
    w={'type':'wind','x':60,'z':-50,'rot':0,'bend':0,'length':100,'width':20,'height':20,'strength':20,'topSpeed':30}; w.update(k); return w
def lay(*objs):
    o=[{'type':'start','id':1,'s':10,'u':0}]+[dict(x,id=i+10) for i,x in enumerate(objs)]
    return {'version':2,'width':9,'pieces':[{'len':600}],'objects':o}
g=Rig(w=640,h=400,draw=False); pg=g.pg
def start(j, wait=900): pg.evaluate("j=>__sbStart(j)", j); pg.wait_for_timeout(wait); return pg.evaluate("__L3X()")
gy=lambda x,z: pg.evaluate("a=>__gH(a[0],a[1])",[X+x,z])
wd=lambda x,y,z: pg.evaluate("a=>__wind(a[0],a[1],a[2])",[X+x,y,z])
tp=lambda x,z: (pg.evaluate("a=>{__tp(a[0],a[1]);__st({speed:0,heading:0,yaw:0,vy:0});}",[X+x,z]), pg.wait_for_timeout(1500))

# the streaks: the wind's east edge is at x 70; she stands 90 and 150 units past it
X=start(lay(W()))
tp(160,-100); n=pg.evaluate("__windFx()"); chk('streaks show from 90 units outside the wind (%s)'%n, n and n>3)
tp(220,-100); n=pg.evaluate("__windFx()"); chk('and none from 150 units outside it (%s)'%n, not n)
tp(60,-100)
ys=pg.evaluate("()=>{var F=__dbg().SB.windFx,r=[];F.s.forEach(function(t){if(t.age<t.life)r.push(t.y)});return r}")
g0=gy(60,-100); top=max(ys)-g0 if ys else 0
chk('streaks fill the whole height of the box (highest %.1f of 20 above the ground)'%top, top>12)

# downward wind shows, straight down and slanted
X=start(lay(W(upAngle=-90), W(x=-80, upAngle=-45)))
for x,lbl in [(60,'-90'),(-80,'-45')]:
    tp(x,-100); n=pg.evaluate("__windFx()"); chk('a downward wind (%s) shows its streaks (%s)'%(lbl,n), n and n>3)

# Up/Down past 90 tips over the top
X=start(lay(W(upAngle=-135), W(x=-80, upAngle=135), W(x=-200, upAngle=180)))
w=wd(60,gy(60,-100)+2,-100); s=math.sqrt(0.5)
chk('-135 is -45 blowing the other way (south and down)', w and abs(w['dz']-s)<1e-6 and abs(w['dy']+s)<1e-6, w)
w=wd(-80,gy(-80,-100)+2,-100); chk('135 is 45 blowing the other way (south and up)', w and abs(w['dz']-s)<1e-6 and abs(w['dy']-s)<1e-6, w)
w=wd(-200,gy(-200,-100)+2,-100); chk('180 blows flat, the other way', w and abs(w['dz']-1)<1e-6 and abs(w['dy'])<1e-6, w)
put=lambda x,z: pg.evaluate("a=>{__tp(a[0],a[1]);__st({speed:0,heading:0,yaw:0,vy:0});}",[X+x,z])
put(60,-100); pg.wait_for_timeout(600); h=pg.evaluate("__hd()")
chk('a saved -135 wind pushes her (now south, z %.1f)'%h[8], h[8]>-99.5)

# Tilt With the Ground: a hill under the wind; on its north face the ground climbs northward (the way it blows)
X=start(lay(W(z=0,length=200,width=40), W(x=-80,z=0,length=200,width=40,tiltWithGround=True), {'type':'hill','x':60,'z':-100,'r':60,'h':20}, {'type':'hill','x':-80,'z':-100,'r':60,'h':20}))
def slope(x,z): return math.atan2(gy(x,z-1)-gy(x,z+1),2)
z0=-70; sf=slope(60,z0); sg=slope(-80,z0)
wf=wd(60,gy(60,z0)+2,z0); wg=wd(-80,gy(-80,z0)+2,z0)
chk('the test hill climbs the way it blows (%.1f°)'%math.degrees(sg), sg>0.1)
chk('without it the wind blows flat on the slope', wf and abs(wf['dy'])<1e-6, wf)
chk('with it the wind tilts up with the ground (%.1f° vs %.1f°)'%(math.degrees(math.asin(wg['dy'])) if wg else 0, math.degrees(sg)), wg and abs(math.asin(wg['dy'])-sg)<0.05, wg)
z1=-130; wg=wd(-80,gy(-80,z1)+2,z1); s1=slope(-80,z1)
chk('and down with it past the top (%.1f°)'%math.degrees(s1), wg and s1<-0.1 and abs(math.asin(wg['dy'])-s1)<0.05, wg)
errs=[e for e in g.errs if 'flatShading' not in e and 'ERR_' not in e and 'GL Driver' not in e]; chk('no page errors', not errs, errs[:2])
g.close()

# Path Editor round trip
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(); pg.route('**/fonts.*/**', lambda r: r.abort())
    pg.goto('file:///home/claude/poly-runner/path-editor.html'); pg.wait_for_timeout(1200)
    j=lay(W(upAngle=-135,tiltWithGround=True), W(x=-80,upAngle=170))
    pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}",json.dumps(j)); pg.wait_for_timeout(400)
    o=[x for x in json.loads(pg.evaluate("document.getElementById('json').value"))['objects'] if x['type']=='wind']
    chk('Path Editor keeps Up/Down -135 and Tilt With the Ground', o[0].get('upAngle')==-135 and o[0].get('tiltWithGround') is True, o[0])
    chk('and leaves Tilt With the Ground off unless it is set', o[1].get('upAngle')==170 and 'tiltWithGround' not in o[1], o[1])
    b.close()
print('ALL PASS' if ok else 'SOME FAILED')
