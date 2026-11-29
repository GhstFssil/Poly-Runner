# Comet: no Runner's Pose (Molly keeps it); charging a Star Throw gives her no drive (W; Sidestep still works) while she still turns to aim, keeps her momentum when moving, and a slope cannot start her sliding; steady flight does not spin her Hips
import sys; sys.path.insert(0,'/home/claude/poly-runner/tests')
from righ import *
g=Rig(w=480,h=320,draw=False); pg=g.pg
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
S=lambda: pg.evaluate("__state()")
J={'width':9,'pieces':[{'t':'straight','len':600}],'objects':[]}
pg.evaluate("__setChar('comet')"); pg.wait_for_timeout(1000)
pg.evaluate("document.getElementById('chBack').click()"); pg.evaluate("document.getElementById('bDevT').click()"); pg.evaluate("document.getElementById('dtBlank').click(); document.getElementById('pcLast').click()"); pg.wait_for_timeout(2000)
pg.evaluate("j=>__sbStart(j)",J); pg.wait_for_timeout(2500)
def put(): pg.evaluate("()=>{__put(0,__gH(0,-50),-50);__hd(0);__spd(0)}"); pg.wait_for_timeout(300)
put(); pg.keyboard.down('KeyS'); pg.wait_for_timeout(12000); r=pg.evaluate("__rp()"); pg.keyboard.up('KeyS'); pg.wait_for_timeout(200)
chk('Comet: holding S still gives no Runner\'s Pose', r[0]==0 and not r[1] and S()['speed']<0.5, (r, round(S()['speed'],2)))
pg.evaluate("__setPower(100)"); put()
pg.keyboard.down('KeyE'); pg.wait_for_timeout(200); pg.keyboard.down('KeyW'); pg.wait_for_timeout(1200)
s=S(); chk('charging: W does not move her', s['speed']<0.01 and pg.evaluate("__comet().charging"), round(s['speed'],3))
h0=s['heading']; pg.evaluate("document.dispatchEvent(new MouseEvent('mousemove',{movementX:300,movementY:0}))"); pg.wait_for_timeout(800)
s=S(); chk('charging: she still turns to aim', abs(s['heading']-h0)>0.3 and s['speed']<0.01, (round(s['heading']-h0,2), round(s['speed'],3)))
x0,z0=s['x'],s['z']; pg.mouse.down(button='right'); pg.wait_for_timeout(500); pg.mouse.up(button='right'); s=S()
chk('charging: Sidestep works', abs(s['x']-x0)+abs(s['z']-z0)>0.5, round(abs(s['x']-x0)+abs(s['z']-z0),3))
pg.keyboard.up('KeyE')
for i in range(40):
    pg.wait_for_timeout(300); s=S()
    if s['speed']>5: break
pg.keyboard.up('KeyW')
chk('after the throw W runs again', s['speed']>5, round(s['speed']/2,1))
pg.wait_for_timeout(2500); pg.evaluate("__setPower(100)"); put(); pg.evaluate("__spd(60)")
pg.keyboard.down('KeyE'); pg.wait_for_timeout(300); s=S(); pg.keyboard.up('KeyE')
chk('charging while moving keeps her momentum (30 Zips in, coasting)', s['speed']>40, round(s['speed']/2,1))
pg.wait_for_timeout(2500)
pg.evaluate("j=>__sbStart(j)",{'width':14,'pieces':[{'t':'straight','len':40},{'t':'straight','len':300,'dy':300},{'t':'straight','len':40}],'terrain':''}); pg.wait_for_timeout(3000)
def putS(): pg.evaluate("()=>{__put(0,__gH(0,-190),-190);__st({heading:Math.PI,speed:0})}"); pg.wait_for_timeout(100)   # facing downhill (straight uphill the fall line has nothing to turn her by)
putS(); pg.wait_for_timeout(1000); ctl=S()['speed']
pg.evaluate("__setPower(100)"); putS(); pg.keyboard.down('KeyE'); pg.wait_for_timeout(1000); s=S(); pg.keyboard.up('KeyE')
chk('on a 45-degree grade she slides when idle, but not while charging', ctl>1 and s['speed']<0.01, (round(ctl/2,1), round(s['speed'],3)))
pg.evaluate("j=>__sbStart(j)",J); pg.wait_for_timeout(2500)
pg.evaluate("__setChar('molly')"); pg.wait_for_timeout(3000); put(); pg.wait_for_timeout(500)
pg.keyboard.down('KeyS')
for i in range(120):
    if pg.evaluate("__rp()[1]"): break
    pg.wait_for_timeout(500)
r=pg.evaluate("__rp()"); pg.keyboard.up('KeyS'); pg.wait_for_timeout(300)
chk('Molly keeps Runner\'s Pose', r[1] and S()['speed']>40, (r, round(S()['speed']/2,1)))
pg.evaluate("__setChar('comet')"); pg.wait_for_timeout(3000)
# steady flight: the Jump clip is held still, so the mixer stops writing her bones; Comet's Hover lean must not pile up (it used to spin her Hips end over end)
HP="""()=>new Promise(res=>{var t=__T(),hb=t.player.getObjectByName('Hips'),out=[],n=0;function f(){var e=new t.THREE.Euler().setFromQuaternion(hb.quaternion,'XYZ');out.push([e.x,hb.position.y]);if(++n<8)requestAnimationFrame(f);else res(out)}requestAnimationFrame(f)})"""
put(); pg.evaluate("__setPower(100)"); pg.keyboard.press('Digit2'); pg.wait_for_timeout(300); pg.keyboard.down('KeyW'); pg.wait_for_timeout(500); pg.keyboard.down('Space')
seen=[]
for i in range(14):
    pg.wait_for_timeout(700); pg.evaluate("__setPower(100)"); seen+=pg.evaluate(HP)
pg.keyboard.up('Space'); pg.keyboard.up('KeyW'); c=pg.evaluate("__comet()")
xs=[q[0] for q in seen[-40:]]; ys=[q[1] for q in seen[-40:]]
chk('steady flight: Hips lean holds (no spin)', max(xs)-min(xs)<0.1 and max(abs(x) for x in xs)<0.8, (round(min(xs),2), round(max(xs),2)))
chk('steady flight: Hips height holds', max(ys)-min(ys)<0.05, (round(min(ys),3), round(max(ys),3)))
errs=[e for e in g.errs if 'GL Driver' not in e and 'flatShading' not in e and 'ERR_FAILED' not in e]; chk('no errors', not errs, errs[:3])
print('ALL PASS' if ok else 'SOME FAILED'); g.close()
