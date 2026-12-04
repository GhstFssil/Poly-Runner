# Overall Scale: the Rig Editor's scale reaches the game (model, height, radius, slide height) and the stat card
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys,json

from rig import *
D="document.getElementById('rigHost').__rigdbg()"
g=Rig(draw=False)
m=g.ev("__molly()"); print('built-in on load: model box',[round(x,3) for x in m['bb']],'| phys',{k:round(v,3) for k,v in g.ev("__phys()").items() if k in('PLAYER_H','PLAYER_RADIUS','SLIDE_H','mollyScale')})
g.open()
for sc in [1.25,0.8,1]:
    g.typed('scale',sc,900); g.click('#exportGlb',4000)
    m=g.ev("__molly()"); ph=g.ev("__phys()")
    chk('scale %s saved: model, height, radius and slide height scale with it'%sc, 'Saved' in g.status() and abs(m['bb'][1]-3.6*sc)<0.01 and abs(ph['PLAYER_H']-3.6*sc)<0.01 and abs(ph['PLAYER_RADIUS']-0.5*sc)<0.01 and abs(ph['SLIDE_H']-sc)<0.01 and ph['mollyScale']==sc, (m['bb'],ph['PLAYER_H'],ph['PLAYER_RADIUS'],ph['SLIDE_H']))
g.ev(g.q('#statBox')+".open=true"); g.typed('scale',1.25,500)
card=g.ev(g.q('#statLive')+".innerText"); chk('editor card at 1.25 shows height 4.5', 'HEIGHT\n4.5' in card or 'HEIGHT | 4.5' in card.replace('\n',' | '), card.replace('\n',' | ')[:80])
chk_errors(g); done(g)
