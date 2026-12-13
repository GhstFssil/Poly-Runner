# Sparse grid: every Sandbox grid keeps the range of cells that hold anything, so a lookup skips the empty cells round them; Oceana Crags Act 1 starts in under 4.5 s (about 5.5 s before, about 3.1 s after) and she stands on its ground
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
t = pg.evaluate("(ids)=>{var t=performance.now();ids.forEach(function(i){var e=document.getElementById(i);if(e)e.click()});return t}", ['bTitle', 'bLevels', 'bLevel2', 'pcLast'])
until(pg, "()=>__dbg().playing", 60000)
ms = pg.evaluate("performance.now()") - t
d = pg.evaluate("(function(){var d=__dbg(),s=__state();return {y:d.y,ground:d.ground,grounded:s.grounded}})()")
chk('Oceana Crags Act 1 starts in under 4.5 s', ms < 4500, round(ms))
chk('she stands on its ground', d['grounded'] and abs(d['y'] - d['ground']) < 0.1, d)
chk_errors(g); done(g)
