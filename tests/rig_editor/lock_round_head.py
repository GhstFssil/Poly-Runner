# Lock sliders: dragging a hair lock's "Root: Round the Head" slider follows the mouse to where it is let go (the panel is not rebuilt under the drag)
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=1280, h=900, draw=False); pg = g.pg
g.open()
D = "document.getElementById('rigHost').__rigdbg()"
g.ev(D + ".pickLock('lock1')"); g.settle()
S = g.q('#lk_b')
g.ev(S + ".scrollIntoView({block:'center'})"); frames(pg)
g.ev("()=>{var d=%s,L=d.lockData('lock1');L.b=0;%s.value=0}" % (D, S))
B = lambda: g.ev(D + ".lockData('lock1').b")
r = g.ev("()=>{var r=%s.getBoundingClientRect();return [r.left,r.top+r.height/2,r.width]}" % S)
at = lambda v: r[0] + r[2] * (v + 180) / 450.0   # the slider runs -180 to 270
pg.mouse.move(at(0), r[1]); pg.mouse.down()
for v in (40, 80, 120, 160):
    pg.mouse.move(at(v), r[1]); frames(pg)
pg.mouse.up(); g.settle()
chk('one drag takes the root round to about 160 degrees', abs(B() - 160) < 8, B())
note = g.ev("()=>%s.textContent" % g.q('#rExtra'))
chk('the note says which side the lock is now on (her right)', 'On her right' in note, note[:80])
chk('the slider still shows the value', abs(float(g.ev(S + ".value")) - B()) < .6)
chk_errors(g); done(g)
