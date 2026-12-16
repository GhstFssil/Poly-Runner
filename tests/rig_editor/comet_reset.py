# Reset Comet's moves: the sliders of the Comet move being shown go back with the values
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g=Rig(draw=False); g.open()
g.click('#pages button[data-pg="comet"]'); g.click('[data-m="cThrow"]')
K='comet.throw.hold'
box=lambda: g.ev(g.q('#s_comet_throw_hold')+'.value')
was=box(); g.typed(K,0.9)
chk('her typed Follow-Through takes', float(g.P(K))==0.9 and float(box())==0.9, (g.P(K),box()))
g.click('#resetComet')
chk('after the reset the value and its slider are both back', float(g.P(K))==float(was) and box()==was, (g.P(K),box(),was))
chk_errors(g, 'GPU stall')
done(g)
