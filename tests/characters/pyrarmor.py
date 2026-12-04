# Brass's Pyrarmor (2): costs 6 Power then 2 a second, comes off at 0 (or with too little Power, doesn't go on); armor shows (6 pieces); top speed 40 Zips;
# damage taken halved, rounded down to the half heart; toxic ground does nothing; her punch does double; spawn takes it off; Molly's 2 is still the Barrier
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import sys
from rig import *
g=Rig(w=640,h=420,draw=False); pg=g.pg
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
B=lambda: pg.evaluate("__brass()")
P=lambda: pg.evaluate("__comet().power")
hp=lambda: pg.evaluate("__dbg().hp")
pg.evaluate("__setChar('brass')"); pg.wait_for_timeout(1500)
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); pg.wait_for_timeout(2500)
J={'width':12,'pieces':[{'t':'straight','len':400}],'objects':[{'type':'toxic','id':7,'x':-200,'z':-60,'width':20,'length':20},{'type':'bigminion','id':1,'x':0,'z':-30,'idle':True}]}
def start(): pg.evaluate("j=>__sbStart(j)",J); pg.wait_for_timeout(1500)
def put(x,z,up=0): pg.evaluate("([x,z,u])=>{__put(x,__gH(x,z)+u,z);__hd(0);__spd(0)}",[x,z,up]); pg.wait_for_timeout(200)
def wait_until(js,ms=15000):
    t=0
    while t<ms:
        if pg.evaluate(js): return True
        pg.wait_for_timeout(100); t+=100
    return False
def fall():
    put(0,-100); put(0,-100,60); pg.wait_for_timeout(500); wait_until("__dbg().y-__dbg().ground<0.3"); pg.wait_for_timeout(500)
start(); put(0,-10)
chk('half-heart rule', [pg.evaluate("d=>__pyrDmg(d)",d) for d in (0.5,1,1.5,2,3)]==[0.5,1,1.5,2,3], 'off: unchanged')
pg.evaluate("__setPower(3)"); pg.keyboard.press('Digit2'); pg.wait_for_timeout(100)
chk('too little Power: no Pyrarmor', not B()['pyr'], (B()['pyr'], P()))
pg.evaluate("__setPower(10)"); pg.keyboard.press('Digit2'); pg.wait_for_timeout(100); b=pg.evaluate("(function(){var b=__brass();b.p=__comet().power;return b})()")
chk('2 puts it on for 6 Power', b['pyr'] and abs(b['p']+b['pyrUsed']-4)<0.05, (b['pyr'], P(), b['pyrUsed']))
chk('armor shows: 6 pieces', b['pyrN']==6, b['pyrN'])
chk('top speed 40 Zips', abs(b['top']-40)<1e-6, b['top'])
chk('damage halved to the half heart', [pg.evaluate("d=>__pyrDmg(d)",d) for d in (0.5,1,1.5,2,3)]==[0,0.5,0.5,1,1.5])
pg.wait_for_timeout(1000); b=B()
chk('drains 2 Power a second (game time)', b['pyrT']>0.2 and abs(b['pyrUsed']/b['pyrT']-2)<0.01, (b['pyrUsed'], b['pyrT']))
pg.evaluate("__setPower(10)"); put(0,-24.5); m0=pg.evaluate("__ens().filter(function(q){return q.act})[0].hearts")
pg.keyboard.press('KeyE'); pg.wait_for_timeout(500); m1=pg.evaluate("__ens().filter(function(q){return q.act})[0].hearts")
chk('tap punch in Pyrarmor: 1 heart', abs(m0-m1-1)<1e-6, (m0,m1))
h0=hp(); yy=pg.evaluate("__gH(-200,-60)"); t0=pg.evaluate("performance.now()")
while pg.evaluate("performance.now()")-t0<2500:
    pg.evaluate("__setPower(10)"); pg.evaluate("([x,y,z])=>__put(x,y,z)",[-200,yy,-60]); pg.wait_for_timeout(200)
chk('toxic ground does nothing in Pyrarmor', hp()==h0 and B()['pyr'], (h0,hp()))
pg.evaluate("__setPower(20)"); put(0,-100); h0=hp(); fall()
chk('a 1-heart fall takes half a heart', abs(h0-hp()-0.5)<1e-6, (h0,hp()))
pg.evaluate("__setPower(0.5)"); wait_until("!__brass().pyr"); b=B()
chk('comes off at 0 Power', not b['pyr'] and b['pyrN']==0 and abs(b['top']-70)<1e-6, b)
put(0,-100); h0=hp(); fall()
chk('off: the same fall takes a heart', abs(h0-hp()-1)<1e-6, (h0,hp()))
pg.evaluate("__setPower(10)"); pg.keyboard.press('Digit2'); pg.wait_for_timeout(100); start()
chk('a new start takes it off', not B()['pyr'])
pg.evaluate("__setChar('molly')"); pg.wait_for_timeout(1200); put(0,-10); pg.evaluate("__setPower(20)"); pg.keyboard.press('Digit2'); wait_until("__dbg().ballOn",3000)
chk('Molly: 2 is still the Barrier', pg.evaluate("__dbg().ballOn") and not B()['pyr'], B()['char'])
errs=[e for e in g.errs if 'flatShading' not in e and 'ERR_FAILED' not in e and 'GPU stall' not in e]
chk('no page errors', not errs, errs[:3])
print('ALL PASS' if ok else 'SOME FAILED')
g.close()
