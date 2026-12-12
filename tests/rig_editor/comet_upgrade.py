# cometUpgrade (Rig Editor): Comet settings saved before v208 (one Hover pose, a lean at top speed, one star turn speed) open as three Hover speeds and per-animation star turn speeds that look the same
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
import json
# an old save: the Hover pose's hips 5 and spine 3 degrees, a 10 degree lean at the 40 Zip top speed, Hover speeds 20 and 40 Zips, star turn speed 6
OLD={'comet.ho.hp':5,'comet.ho.sp':3,'comet.hov.lean':10,'comet.hov.top':40,'comet.hov.zip1':20,'comet.hov.zip2':40,'comet.hov.spinS':6}
g=Rig(draw=False, storage={'cometRig':json.dumps(OLD)}); g.open()
g.click('#pages button[data-pg="comet"]')
chk('on the Comet page', g.ev("()=>document.getElementById('rigHost').__char")=='comet')
P=lambda k: g.P('comet.'+k)
chk('the first Hover speed is the old pose, as it was', P('ho.hp')==5 and P('ho.sp')==3, (P('ho.hp'), P('ho.sp')))
chk('the second (20 of 40 Zips) is the pose plus half the lean', P('h2.hp')==10 and P('h2.sp')==3, (P('h2.hp'), P('h2.sp')))
chk('the third (at top speed) is the pose plus the whole lean', P('h3.hp')==15 and P('h3.sp')==3, (P('h3.hp'), P('h3.sp')))
A=[P('hov.spinA%d'%i) for i in range(3)]; B=[P('hov.spinB%d'%i) for i in range(3)]
chk('each Hover speed turns her stars at the old speed', A==[6,6,6], A)
chk('and the second star speed at 0.7 of it', all(abs(b-4.2)<1e-9 for b in B), B)
chk('Fly takes the same star speeds', P('fly.spinA')==6 and abs(P('fly.spinB')-4.2)<1e-9, (P('fly.spinA'), P('fly.spinB')))
chk('her Hover speeds themselves are kept', P('hov.zip1')==20 and P('hov.zip2')==40, (P('hov.zip1'), P('hov.zip2')))
chk_errors(g, 'GPU stall')
done(g)
