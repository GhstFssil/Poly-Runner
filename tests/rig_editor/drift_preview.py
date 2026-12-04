# Drift preview: in the Rig Editor, the drift preview is her fast run with the lean, its stats change it, and a saved model plays the drift clips in the game while drifting
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys
from rig import *
SP=sys.argv[1] if len(sys.argv)>1 else '/tmp'
g=Rig(w=1100,h=760); g.open(); pg=g.pg
g.click('#modes2 button[data-m="drift"]',400); g.click('#views button[data-v="front"]',300)
n=g.ev(R+".querySelectorAll('#animKey input[type=range]').length"); t=g.ev(R+".querySelector('#animNote').textContent"); chk('drift has its stats and its note', n>0 and t.startswith('What she does while drifting'), (n,t[:50]))
g.ev(g.q('#play')+".click()"); pg.wait_for_timeout(300)
pg.screenshot(path=SP+'/drift_a.png')
a,b=g.typed('dA.aLp',120,300), g.typed('dA.hp',20,300); chk('typed drift changes take, held to their range (arm raise 90 at most)', a=='120|90' and b=='20|20', (a,b))
pg.screenshot(path=SP+'/drift_b.png')
g.click('#exportGlb',0); until(g.pg, "()=>/Saved\\.|could not/.test(%s.textContent)"%g.q('#status'), 30000); chk('Save to Game', g.status().startswith('Saved'), g.status())
g.click('#rigClose',300)
pg.evaluate("document.getElementById('dtBlank').click(); document.getElementById('pcLast').click()"); pg.wait_for_timeout(2500)
pg.evaluate("()=>{__put(0,__gH(0,-10),-10);__hd(0)}"); pg.keyboard.down('KeyW')
for i in range(8): pg.evaluate("__spd(90)"); pg.wait_for_timeout(100)
pg.keyboard.down('KeyA'); r=[]
for i in range(8): pg.evaluate("__spd(90)"); pg.wait_for_timeout(150); r.append(pg.evaluate("__lean()")[2:])
pg.keyboard.up('KeyA'); pg.keyboard.up('KeyW')
chk('drifting in the game plays the saved drift clips [driftBlend, body z, has clips, model has run drift, drift clip weight]', r[-1][0]>0.95 and r[-1][2] and r[-1][3] and r[-1][4]>0.95, r[-1])
chk_errors(g); done(g)
