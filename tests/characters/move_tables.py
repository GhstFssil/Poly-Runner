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
# Overspeed Drag set: past top speed while driving the details use and name it; unset (-1) they use Friction
S = "d => { var c = {'stat.fric': 12, 'stat.overDrag': d, 'stat.dashMax': 200, 'stat.top': 100}; var t = h => { var e = document.createElement('div'); e.innerHTML = h; return e.textContent; }; return [t(__moveStatsHTML(c)), t(__moveScenHTML(c, {slope: 0, dir: 0, speed: 150, mode: 'run'}))]; }"
a, b = g.ev(S, 4), g.ev(S, -1)
chk('the Dodecadash row uses Overspeed Drag (halved: 2 Zips/s2, 50 s)', '−250 s' in a[0], a[0][a[0].find('Dodecadash ('):][:60])
chk('unset, it uses Friction (halved: 6 Zips/s2, 16.7 s)', '−616.7 s' in b[0], b[0][b[0].find('Dodecadash ('):][:60])
chk('Down, W Held names Overspeed Drag only when set', 'Overspeed Drag takes its place' in a[0] and 'friction takes its place' in b[0])
chk('the calculator past top speed names Overspeed Drag only when set', 'Overspeed Drag (past top speed' in a[1] and 'friction (past top speed' in b[1])
chk('the Rig Editor test hook gives hold, holdT, takeSettings and both defaults', g.ev("()=>{var d=document.getElementById('rigHost').__rigdbg();return !!(d.hold&&d.holdT&&d.takeSettings&&d.DEFC&&d.DEFB)}"))
chk_errors(g); done(g)
