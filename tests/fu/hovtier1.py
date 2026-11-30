# Comet: Hover's three animations by speed (comet.ho / h2 / h3 at hov.zip0 / zip1 / zip2), the ankle and back stars' own turn speeds per Hover speed and for Fly,
# the upgrade of older settings (one pose plus a lean, one star speed), and the Rig Editor's Hover speed picker
import sys, os, json, math; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from righ import *
g=Rig(w=1100,h=800,draw=False); pg=g.pg
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
C=lambda: pg.evaluate("__comet()")
# the upgrade, on its own
u=pg.evaluate("__cometUpgrade({'comet.ho.hp':5,'comet.ho.sp':-4,'comet.hov.lean':12,'comet.hov.top':80,'comet.hov.spinS':2})")
chk('upgrade: 20 and 40 Zip poses are the old pose plus the old lean there', u['comet.h2.hp']==8 and u['comet.h3.hp']==11 and u['comet.h2.sp']==-4 and u['comet.h3.sp']==-4, (u['comet.h2.hp'],u['comet.h3.hp']))
chk('upgrade: star speeds from the old one (back star at 0.7 of it), Fly too', u['comet.hov.spinA1']==2 and abs(u['comet.hov.spinB2']-1.4)<1e-9 and u['comet.fly.spinA']==2 and abs(u['comet.fly.spinB']-1.4)<1e-9)
u2=pg.evaluate("__cometUpgrade({'comet.ho.hp':5,'comet.h2.hp':1,'comet.hov.spinS':2,'comet.hov.spinA0':.5})")
chk('upgrade leaves settings that already have the new stats alone', u2['comet.h2.hp']==1 and 'comet.h3.hp' not in u2 and u2['comet.hov.spinA0']==.5 and 'comet.hov.spinB0' not in u2)
chk('upgrade leaves settings with no Comet stats alone', pg.evaluate("Object.keys(__cometUpgrade({'stat.top':80})).length")==1)
# in the game
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); pg.wait_for_timeout(3000)
pg.evaluate("__setChar('comet')"); pg.wait_for_timeout(2500)
pg.evaluate("__setPower(60)"); pg.keyboard.press('Digit2'); pg.wait_for_timeout(400)
chk('hover on', C()['hov'])
T=lambda z: pg.evaluate("z=>{__spd(z*2);return __comet().tier}", z)
chk('0 Zips: the first animation', T(0)==[1,0,0], T(0))
chk('10 Zips: half way to the second', T(10)==[.5,.5,0], T(10))
chk('20 Zips: the second', T(20)==[0,1,0], T(20))
chk('30 Zips: half way to the third', T(30)==[0,.5,.5], T(30))
chk('60 Zips: past the last, the last', T(60)==[0,0,1], T(60))
def rates():
    pg.evaluate("__spd(0)"); a=C()['fx']; t0=pg.evaluate("performance.now()"); pg.wait_for_timeout(1500); b=C()['fx']; t1=pg.evaluate("performance.now()")
    return [(b[0]-a[0])/(2*math.pi), (b[1]-a[1])/(2*math.pi)]
r=rates()
chk('defaults: the back star turns at 0.7 of the ankle stars', r[0]>0 and abs(r[1]/r[0]-.7)<.05, r)
pg.evaluate("()=>{localStorage.setItem('cometRig',JSON.stringify({'comet.hov.spinA0':0,'comet.hov.spinB0':2}));__setChar('molly');__setChar('comet')}"); pg.wait_for_timeout(2500)
pg.evaluate("__setPower(60)")
if not C()['hov']: pg.keyboard.press('Digit2'); pg.wait_for_timeout(400)
r=rates()
chk('Ankle Stars 0, Back Star 2: the ankle stars stop and the back star turns on its own', abs(r[0])<1e-6 and r[1]>0.5, r)
pg.evaluate("localStorage.removeItem('cometRig')")
chk('no page errors', not [e for e in g.errs if not e.startswith('C:')], g.errs[:3])
g.close()
# the Rig Editor
g=Rig(w=1100,h=800,draw=False); pg=g.pg; g.open()
D="document.getElementById('rigHost').__rigdbg()"
g.click('#pages button[data-pg="comet"]',1500); g.click('#modes2 button[data-m="cHover"]',800)
bt=g.ev("()=>Array.prototype.map.call(%s.querySelectorAll('#hovTiers button'),function(b){return b.textContent})"%R)
chk('Hover: three speed buttons, 0 / 20 / 40 Zips', bt==['0 Zips','20 Zips','40 Zips'], bt)
chk('the old lean and shared star speed rows are gone', g.ev("()=>!%s.querySelector('#s_comet_hov_lean')&&!%s.querySelector('#s_comet_hov_spinS')"%(R,R)))
chk('first speed: its pose rows and star speeds', g.ev("()=>!!%s.querySelector('#s_comet_ho_sp')&&!!%s.querySelector('#s_comet_hov_spinA0')&&!%s.querySelector('#s_comet_h2_sp')"%(R,R,R)))
pose=lambda: g.ev("()=>{var o=%s.poseFor('cHover',0);return o.Spine.q.toArray()}"%D)
p0=pose()
g.click('#hovTiers button[data-t="2"]',600)
chk('40 Zips picked: its own rows', g.ev("()=>!!%s.querySelector('#s_comet_h3_sp')&&!!%s.querySelector('#s_comet_hov_spinB2')&&!%s.querySelector('#s_comet_ho_sp')"%(R,R,R)))
g.typed('comet.h3.sp',30,500)
chk('a 40 Zip change shows in the preview there', g.P('comet.h3.sp')==30 and pose()!=p0)
g.click('#hovTiers button[data-t="0"]',600)
chk('and not on the first speed', pose()==p0)
g.click('#hovTiers button[data-t="1"]',600); g.typed('comet.hov.zip1',25,400)
chk('the speed is editable and the button follows', g.P('comet.hov.zip1')==25 and g.ev("()=>%s.querySelector('#hovTiers button[data-t=\"1\"]').textContent"%R)=='25 Zips')
g.click('#modes2 button[data-m="cFly"]',600)
chk('Fly has its own star speeds', g.ev("()=>!!%s.querySelector('#s_comet_fly_spinA')&&!!%s.querySelector('#s_comet_fly_spinB')"%(R,R)))
chk('defaults from the game', g.P('comet.h2.hp')==3 and g.P('comet.h3.hp')==6 and abs(g.P('comet.hov.spinB0')-1.05)<1e-9, (g.P('comet.h2.hp'),g.P('comet.h3.hp')))
chk('no page errors', not [e for e in g.errs if not e.startswith('C:')], g.errs[:3])
g.close()
print('ALL PASS' if ok else 'SOME FAILED')
