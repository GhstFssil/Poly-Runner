# Jump buffer: Space pressed just before she lands (within 0.15 s) still jumps the moment she lands; pressed earlier, it is forgotten
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
from phys import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
LEVEL = {'version': 2, 'width': 9, 'terrain': 'grass', 'pieces': [{'len': 3000}], 'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0}]}
T = Phys(pg, LEVEL); P0, H0 = T.P0, T.H0
def step(n): pg.evaluate("n=>__fstep(n,1000/60,null)", n)
def live(): return pg.evaluate("__physDials.live()")
def drop():   # stand still, then hang her 6 units over flat ground with no speed
    T.still(); T.put(P0[0], T.ground(*P0) + 6, P0[1], air=True)
    step(1)
drop(); N = 0
while not live()['grounded'] and N < 300: step(1); N += 1
chk('a 6-unit drop lands (%d frames)' % N, 10 < N < 300)
def press_before(frames):   # drop, press Space `frames` frames before the landing, then watch 40 frames: did she go up again?
    drop(); step(N - frames)
    pg.keyboard.down('Space'); pg.keyboard.up('Space')
    up = False
    for i in range(frames + 40):
        step(1)
        if live()['vy'] > 0: up = True; break
    return up
chk('Space 0.1 s before landing: she jumps when she lands', press_before(6))
chk('Space 0.4 s before landing: forgotten, no jump', not press_before(24))
chk_errors(g); done(g)
