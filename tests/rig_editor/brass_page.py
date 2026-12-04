# Brass's Rig Editor page (stage 4): each hand's own punch poses (E: brass.pc / ps, Q: brass.qc / qs), Pyrarmor's changes to her idle / run (brass.ai / ar),
# the armor's shapes (brass.arm.*), the Climb Pose (brass.cl, and its mirror, taking turns) and Pull-Up Pose (brass.cu); in the game and in the Rig Editor
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import sys, os
from rig import *
g=Rig(w=900,h=640,draw=False); pg=g.pg
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
B=lambda: pg.evaluate("__brass()")
bone=lambda n: pg.evaluate("n=>__brassBone(n)", n)
kb=pg.keyboard
def wait_until(js,ms=15000):
    t=0
    while t<ms:
        if pg.evaluate(js): return True
        pg.wait_for_timeout(50); t+=50
    return False
def diff(a,b): return max(abs(x-y) for x,y in zip(a,b))
def rig(o):
    pg.evaluate("o=>{localStorage.setItem('brassRig',JSON.stringify(o));__setChar('molly');__setChar('brass')}", o); pg.wait_for_timeout(2500)
J={'width':12,'pieces':[{'t':'straight','len':400}],'objects':[{'type':'ledge','id':3,'x':0,'z':-60,'heading':0,'bend':0,'length':40,'thickness':12,'height':80}]}
pg.evaluate("localStorage.removeItem('brassRig');__setChar('brass')"); pg.wait_for_timeout(1500)
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); pg.wait_for_timeout(2500)
pg.evaluate("j=>__sbStart(j)",J); pg.wait_for_timeout(1500)
def still(): pg.evaluate("()=>{__put(0,__gH(0,-20),-20);__hd(0);__spd(0);__setPower(100)}"); pg.wait_for_timeout(300)
def charged(key, n):                                             # the bone while that hand is fully drawn back
    still(); wait_until("__brass().ph===0 && __brass().cool<=0",4000)
    kb.down(key); wait_until("__brass().ph===1",2000); pg.wait_for_timeout(400); q=bone(n); kb.up(key); wait_until("__brass().ph===0",4000); return q
rest_sR=bone('ShoulderR'); eR=charged('KeyE','ShoulderR'); qL=charged('KeyQ','ShoulderL')
chk('E: her right arm takes the Charging Pose', eR and diff(eR,rest_sR)>0.05, (rest_sR,eR))
rig({'brass.qc.aLp':170})
qL2=charged('KeyQ','ShoulderL'); eR2=charged('KeyE','ShoulderR')
chk("Q uses the left hand's own pose (brass.qc)", diff(qL,qL2)>0.05, (qL,qL2))
chk("and E's is untouched by it", diff(eR,eR2)<0.02, (eR,eR2))
# Pyrarmor: changes over her idle, and the armor's shapes
still(); sp0=bone('Spine')
rig({'brass.ai.sp':40}); still(); kb.press('Digit2'); wait_until("__brass().pyrB>0.99",4000); still(); sp1=bone('Spine'); b=B()
chk('Pyrarmor on: the Standing changes lay over her idle', b['pyr'] and diff(sp0,sp1)>0.1, (b['pyrB'],sp0,sp1))
chk('six armor pieces', b['armN']==6, b['armN'])
s0=b['armSig']; pg.evaluate("()=>{var o=JSON.parse(localStorage.getItem('brassRig'));o['brass.arm.sh.s']=0.3;localStorage.setItem('brassRig',JSON.stringify(o));__setChar('molly');__setChar('brass')}"); pg.wait_for_timeout(2500)
still(); kb.press('Digit2'); wait_until("__brass().pyr",3000); pg.wait_for_timeout(300); b=B()
chk('new armor stats: the pieces are built again', b['armN']==6 and b['armSig']!=s0 and ',0.3,' in b['armSig'], b['armSig'])
# climbing: the Climb Pose and its mirror take turns as she climbs, and she holds where she is when still
pg.evaluate("()=>{__put(0,__gH(0,-50.5),-50.5);__hd(0);__spd(0);__yaw(0,0.3);__setPower(100)}"); pg.wait_for_timeout(400)
kb.down('KeyW'); pg.wait_for_timeout(150); kb.press('Space'); wait_until("__brass().clm",2000); pg.wait_for_timeout(200); b=B()
chk('climbing: the Climb Pose takes over', b['clm'] and b['clmB']>0.9, b['clmB'])
ph=set()
for i in range(6): ph.add(round(B()['clmPh'],2)); pg.wait_for_timeout(40)
chk('climbing up: the cycle runs', len(ph)>3, ph)
kb.up('KeyW'); pg.wait_for_timeout(600); a=B()['clmPh']; pg.wait_for_timeout(400); c=B()
chk('still on the wall: she holds where she is', c['clm'] and abs(c['clmPh']-a)<0.02, (a,c['clmPh']))
errs=[e for e in g.errs if 'flatShading' not in e and 'ERR_FAILED' not in e and 'GPU stall' not in e and not e.startswith('C:')]
chk('no page errors (game)', not errs, errs[:3])
pg.evaluate("localStorage.removeItem('brassRig');__setChar('molly')"); g.close()
# the Rig Editor
g=Rig(w=1100,h=800,draw=False); pg=g.pg; g.open()
D="document.getElementById('rigHost').__rigdbg()"
vis=lambda m: g.ev("()=>{var b=%s.querySelector('#modes2 button[data-m=\"%s\"]');return !!b&&b.offsetParent!==null}"%(R,m))
chk('Molly page: no Brass animations', not vis('bPunch') and not vis('bClimb') and not vis('bArmor'))
g.click('#pages button[data-pg="brass"]',1500)
chk('Brass page: Punch, Pyrarmor and Wall Climb', vis('bPunch') and vis('bClimb') and vis('bArmor'))
chk("Brass's Moves: Punch, Pyrarmor and Wall Climb stats", g.ev("()=>['punch_reach','punch_lunge','pyr_cost','pyr_taken','climb_top','climb_jump'].every(function(k){return !!%s.querySelector('#s_brass_'+k)})"%R))
g.click('#modes2 button[data-m="bPunch"]',800)
pose=lambda m,ph,n: g.ev("([m,ph,n])=>{var o=%s.poseFor(m,ph);return o[n]&&o[n].q?o[n].q.toArray():null}"%D,[m,ph,n])
T=lambda: g.ev("()=>%s.modeDur?0:0"%D)
# the preview's charging moment: the in and 1 s of charge (phase through the punch)
dur=g.P('brass.punch.in')+1+g.P('brass.punch.swing')+g.P('brass.punch.hold')+g.P('brass.punch.out')+.45
phC=2*3.14159265*((g.P('brass.punch.in')+0.5)/dur)
r0=pose('bPunch',phC,'ShoulderR'); l0=pose('bPunch',phC,'ShoulderL')
chk('Punch: the right-hand rows show', g.ev("()=>!!%s.querySelector('#s_brass_pc_aRp')&&!%s.querySelector('#s_brass_qc_aRp')"%(R,R)))
g.typed('brass.pc.aRp',-90,300)
chk('a right-hand change shows in the preview', diff(r0,pose('bPunch',phC,'ShoulderR'))>0.05)
g.click('#bHands button[data-t="1"]',500)
chk('Left Hand (Q): its own rows', g.ev("()=>!!%s.querySelector('#s_brass_qc_aLp')&&!%s.querySelector('#s_brass_pc_aLp')"%(R,R)))
l1=pose('bPunch',phC,'ShoulderL'); g.click('#bMirror',400)
chk('Copy the right hand, mirrored: qc.aLp = pc.aRp', g.P('brass.qc.aLp')==-90 and diff(l1,pose('bPunch',phC,'ShoulderL'))>0.05, g.P('brass.qc.aLp'))
g.click('#resetAnim',400)
chk('Reset Animation: both hands back', g.P('brass.pc.aRp')==g.ev("()=>%s.DEF['brass.pc.aRp']"%D) and g.P('brass.qc.aLp')==g.ev("()=>%s.DEF['brass.qc.aLp']"%D))
g.click('#modes2 button[data-m="bArmor"]',1200)
arm=lambda: g.ev("()=>{var n=0,s=0;%s.rigRoot.traverse(function(o){if(o.userData&&o.userData.pyr){n++;s+=o.geometry.parameters.radius||0;}});return [n,s]}"%D)
a0=arm(); chk('Pyrarmor: the armor shows on the preview', a0[0]==6, a0)
g.typed('brass.arm.fa.s',0.3,600); a1=arm()
chk('Forearm size: the pieces are built again, bigger', a1[0]==6 and a1[1]>a0[1]+0.3, (a0,a1))
i0=pose('bArmor',1,'Spine'); g.typed('brass.ai.sp',30,300)
chk('Standing change shows in the preview', diff(i0,pose('bArmor',1,'Spine'))>0.1)
g.click('#bArms button[data-t="1"]',500)
chk('Running: its own rows', g.ev("()=>!!%s.querySelector('#s_brass_ar_sp')&&!%s.querySelector('#s_brass_ai_sp')"%(R,R)))
g.click('#modes2 button[data-m="bClimb"]',800)
chk('Wall Climb: armor still shown', arm()[0]==6)
c0=pose('bClimb',0,'ShoulderL'); c1=pose('bClimb',3.14159265,'ShoulderL')
chk('Climb Pose and its mirror take turns', diff(c0,c1)>0.05)
g.click('#bClms button[data-t="1"]',500)
chk('Pulling Up: its own rows', g.ev("()=>!!%s.querySelector('#s_brass_cu_sp')&&!%s.querySelector('#s_brass_cl_sp')"%(R,R)))
g.click('#modes button[data-m="run"]',600)
chk('other animations: no armor', arm()[0]==0)
g.click('#pages button[data-pg="comet"]',1500)
chk('Comet page: no Brass animations', not vis('bPunch'))
errs=[e for e in g.errs if not e.startswith('C:')]
chk('no page errors (Rig Editor)', not errs, errs[:3])
print('ALL PASS' if ok else 'SOME FAILED')
g.close()
