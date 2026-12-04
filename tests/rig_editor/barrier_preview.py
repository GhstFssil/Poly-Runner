# Barrier preview (Rig Editor): clicks don't pick parts in Barrier mode, the cycle slider is off, the Barrier rolls while playing and Pause stops it, and Reset This Animation rebuilds it at its default size
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
D="document.getElementById('rigHost').__rigdbg()"
ROLL=D+".barrier.children[0].rotation.x"
RAD=D+".barrier.children[0].children[0].geometry.parameters.radius"
def rolls(ms):
    a=g.ev(ROLL); return until(g.pg, "a=>%s!==a"%ROLL, ms, a)

g=Rig(draw=False); g.open()
g.click('#modes2 [data-m="barrier"]')
chk('Barrier mode shows the Barrier', until(g.pg, "()=>!!%s.barrier&&%s.barrier.visible"%(D,D), 5000))
sel0=g.ev(D+".ui.sel")
box=g.ev("(function(){var r="+g.q('#stage canvas')+".getBoundingClientRect();return [r.left,r.top,r.width,r.height]})()")
for fy in [0.3,0.45,0.6,0.75]: g.pg.mouse.click(box[0]+box[2]*0.5, box[1]+box[3]*fy)
chk('clicks on the preview don\'t pick a part', g.ev(D+".ui.sel")==sel0, (sel0, g.ev(D+".ui.sel")))
chk('the cycle slider is off', g.ev(g.q('#phase')+".disabled"))

g.typed('barrier.preview',60)
if not g.ev(D+".ui.playing"): g.click('#play')
chk('it rolls while playing', rolls(3000))
g.click('#play')
chk('Pause stops the roll', g.ev(D+".ui.playing")==False and not rolls(800))
g.click('#play')

DEF=g.ev(D+".DEF['barrier.radius']")
g.typed('barrier.radius',2.5)
chk('a new size rebuilds it', until(g.pg, "()=>%s===2.5"%RAD, 5000), g.ev(RAD))
g.click('#resetAnim')
chk('Reset This Animation rebuilds it at the default size', until(g.pg, "r=>%s===r"%RAD, 5000, DEF), (g.ev(RAD), DEF))
chk('the stat and its box show the default', g.P('barrier.radius')==DEF and float(g.ev(g.q('#s_barrier_radius')+".value"))==DEF)
chk('it stays in Barrier mode', g.ev(D+".ui.mode")=='barrier' and g.status()=='Animation reset.', (g.ev(D+".ui.mode"), g.status()))
chk_errors(g, 'GPU stall')
done(g)
