# Recorder count: while the Physics Recorder records, the Export button's frame count keeps up (about once a second)
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
pg.evaluate("()=>document.getElementById('dvrecBtn').click()")
N = "()=>[+/\\((\\d+) frames/.exec(document.getElementById('dvrecExp').textContent)[1], __physRec.rows().length]"
ticks(pg, 2.5)
n, rows = pg.evaluate(N)
chk('the button counts the frames as they are recorded', n > 0 and rows - n < rows * 0.6, (n, rows))
ticks(pg, 1.5)
m, rows2 = pg.evaluate(N)
chk('and goes on counting', m > n, (n, m, rows2))
chk_errors(g, 'GPU stall'); done(g)
