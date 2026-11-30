# Brass's wall climb (in Pyrarmor): W + Space at a face too steep to walk grabs it (not without Pyrarmor, not on open ground); W climbs at up to 20 Zips;
# at a top she can stand on she pulls up onto it; Space jumps her off, away from it; S climbs down and lets go on the ground; A / D go sideways and past its edge she lets go;
# out of Power she lets go
import sys; sys.path.insert(0,'/home/claude/poly-runner/tests')
from righ import *
g=Rig(w=640,h=420,draw=False); pg=g.pg
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
B=lambda: pg.evaluate("(function(){var b=__brass(),d=__dbg();b.x=d.x;b.y=d.y;b.z=d.z;b.gt=__gt;return b})()")
kb=pg.keyboard
def wait_until(js,ms=15000):
    t=0
    while t<ms:
        if pg.evaluate(js): return True
        pg.wait_for_timeout(50); t+=50
    return False
pg.evaluate("__setChar('brass')"); pg.wait_for_timeout(1500)
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); pg.wait_for_timeout(2500)
J={'width':12,'pieces':[{'t':'straight','len':400}],'objects':[{'type':'ledge','id':3,'x':0,'z':-60,'heading':0,'bend':0,'length':40,'thickness':12,'height':20}]}
pg.evaluate("j=>__sbStart(j)",J); pg.wait_for_timeout(1500)
def wait_gt(sec):
    t0=pg.evaluate("__gt"); wait_until("__gt>=%f"%(t0+sec),20000)
def base(x=0, pyr=True):
    kb.up('KeyW'); kb.up('KeyS'); kb.up('KeyA'); kb.up('KeyD')
    pg.evaluate("([x])=>{__put(x,__gH(x,-50.5),-50.5);__hd(0);__spd(0);__yaw(0,0.3);__setPower(100)}",[x]); pg.wait_for_timeout(400)
    if pyr != B()['pyr']: kb.press('Digit2'); pg.wait_for_timeout(150)
def grab():
    kb.down('KeyW'); pg.wait_for_timeout(150); kb.press('Space'); pg.wait_for_timeout(150)
base(pyr=False); grab(); b=B()
chk('no Pyrarmor: W + Space does not grab', not b['clm'], b)
wait_until("__dbg().y<0.1 && Math.abs(__brass().speed)<1",5000)
base(); grab(); b=B()
chk('Pyrarmor: W + Space at the face grabs it', b['clm'] and b['nrm'][1]>0.9, (b['clm'], b['nrm']))
vmax=0; t0=b['gt']
while True:
    b=B(); vmax=max(vmax,b['clmV'][0])
    if not b['clm'] or b['gt']-t0>6: break
    pg.wait_for_timeout(30)
pg.wait_for_timeout(300); b=B()
chk('climbs at up to 20 Zips', 15<vmax<=20.01, vmax)
chk('pulls up onto the top', not b['clm'] and abs(b['y']-20)<0.2 and b['z']<-53.5, (b['clm'],b['y'],b['z']))
chk('took about 20 units at 20 Zips (under 1.5 game s)', b['gt']-t0<1.5, b['gt']-t0)
base(); grab(); wait_until("__dbg().y>8",4000); kb.press('Space'); pg.wait_for_timeout(100); b=B(); kb.up('KeyW'); pg.wait_for_timeout(300); b2=B()
chk('Space jumps her off, away from it', not b['clm'] and b2['z']>b['z']+0.5, (b['clm'], b['z'], b2['z']))
wait_until("__dbg().y<0.1",6000)
base(); grab(); wait_until("__dbg().y>6",4000); kb.up('KeyW'); wait_gt(0.5); y0=B()['y']; wait_gt(0.5); b=B()
chk('let go of W: she holds on', b['clm'] and abs(b['y']-y0)<0.3, (b['clm'], y0, b['y']))
kb.down('KeyS'); wait_until("!__brass().clm",4000); kb.up('KeyS'); b=B()
chk('S climbs down and lets go on the ground', not b['clm'] and b['y']<0.1, (b['clm'], b['y']))
base(3); grab(); kb.up('KeyW'); x0=B()['x']; kb.down('KeyD'); pg.wait_for_timeout(300); b=B()
chk('D goes sideways', b['clm'] and b['x']-x0>0.5, (b['clm'], x0, b['x']))
wait_until("__brass().nrm[0]>0.9 || !__brass().clm",6000); kb.up('KeyD'); b=B()
chk('round the corner: climbing its side face', b['clm'] and b['nrm'][0]>0.9 and b['x']>6, (b['clm'], b['nrm'], b['x'], b['z']))
kb.down('KeyA'); seen=False
for i in range(200):
    b=B()
    if not b['clm']: break
    if b['nrm'][1]>0.9 and abs(b['x'])<5: seen=True; break
    pg.wait_for_timeout(20)
kb.up('KeyA')
chk('and back round it onto the front face with A', seen and b['clm'], (b['clm'], b['nrm'], b['x'], b['z']))
wait_until("__dbg().y<0.1",6000)
base(); grab(); kb.up('KeyW'); pg.evaluate("__setPower(0.3)"); wait_until("!__brass().clm",3000); b=B()
chk('out of Power: she lets go', not b['clm'] and not b['pyr'], b)
wait_until("__dbg().y<0.1",6000)
kb.up('KeyW'); pg.evaluate("__put(0,__gH(0,-20),-20);__hd(0);__spd(0);__setPower(100)"); pg.wait_for_timeout(300)
if not B()['pyr']: kb.press('Digit2'); pg.wait_for_timeout(150)
grab(); b=B(); kb.up('KeyW')
chk('open ground: W + Space is just a jump', not b['clm'] and b['y']>0.3, (b['clm'], b['y']))
errs=[e for e in g.errs if 'flatShading' not in e and 'ERR_FAILED' not in e and 'GPU stall' not in e]
chk('no page errors', not errs, errs[:3])
print('ALL PASS' if ok else 'SOME FAILED')
g.close()
