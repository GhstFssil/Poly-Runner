# Reset Stats: stats typed in the Rig Editor reach the game when it closes, and Reset Stats puts back the shipped ones (in the editor and the game)
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys,json

from rig import *
g=Rig(draw=False, storage={'runnerRig2':json.dumps({'stat.grip':50,'stat.top':90})})
g.open(); g.ev(g.q('#statBox')+".open=true"); g.pg.wait_for_timeout(300)
g.typed('stat.grav',30); g.typed('stat.gripZ',12.5)
g.ev("(function(){var R=document.getElementById('rigHost').shadowRoot;var rows=R.querySelectorAll('#statRows .row');for(var i=0;i<rows.length;i++){var s=rows[i].querySelector('.seg');if(s){var l=rows[i].querySelector('label').textContent;var b=s.querySelector(/slopes/i.test(l)?'[data-v=\"1\"]':'[data-v=\"0\"]');b.click();}}})()"); g.pg.wait_for_timeout(300)
g.click('#rigClose',800)
p=g.ev("__phys()"); chk('closing the editor: the game takes gravity 30 and grip 12.5 Zips (x2 in units), slope fade on, wall fade off', p['GRAV']==60 and p['GRIP']==25 and p['SLOPE_FADE']==1 and p['WALL_FADE']==0, p)
# reset stats goes back to the shipped ones
g.ev("document.getElementById('dtRig').click()"); g.pg.wait_for_timeout(2500); g.ev(g.q('#statBox')+".open=true"); g.click('#resetStats',300)
SHIP=json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),'src','data','molly-settings.json')))
ks=['stat.top','stat.grav','stat.gripZ','stat.fadeSlope','stat.fadeWall','stat.wallGrip']; got={k:g.P(k) for k in ks}
chk('Reset Stats: back to the shipped stats', got=={k:SHIP[k] for k in ks}, got)
g.click('#rigClose',800); p=g.ev("__phys()")
chk('and the game takes them', p['GRAV']==SHIP['stat.grav']*2 and p['GRIP']==SHIP['stat.gripZ']*2 and p['RUN_SPEED']==SHIP['stat.top']*2, p)
chk_errors(g); done(g)
