# Movement details: the Rig Editor's tables follow its Dodecadash Top Launch Speed and Uphill Floor sliders, not the stats the game is running with
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=1280, h=900, draw=False); pg = g.pg
g.open()
g.ev(g.q('#moveBox') + ".open=true")
until(pg, "()=>/Dodecadash \\(/.test(%s.textContent)" % g.q('#moveLive'), 10000)
TXT = "()=>%s.textContent" % g.q('#moveLive')
r1 = g.slide('stat.dashMax', 200); r2 = g.slide('stat.minUp', 10)
chk('the two sliders exist and took their values', r1.startswith('200') and r2.startswith('10'), [r1, r2])
until(pg, "()=>window.__moveStatsHTML&&document.getElementById('rigHost').__rigdbg().P['stat.minUp']==10", 5000)
t = g.ev(TXT)
chk('the Dodecadash row shows the slider\'s 200 Zips', 'Dodecadash (200 Zips)' in t, t[t.find('Dodecadash'):][:60])
chk('the uphill floor shows the slider\'s 10 Zips', '10-Zip floor' in t, [s[:40] for s in t.split('Steeper than that')[1:2]])
chk_errors(g); done(g)
