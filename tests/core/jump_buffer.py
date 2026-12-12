# Jump buffer: Space pressed just before she lands (within 0.15 s) still jumps the moment she lands; pressed earlier, it is forgotten
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
LEVEL = {'version': 2, 'width': 9, 'terrain': 'grass', 'pieces': [{'len': 3000}], 'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0}]}
pg.evaluate("j=>__sbStart(j)", LEVEL); ticks(pg, 1.2)
pg.evaluate("document.getElementById('dvinvBtn').click()")
st = pg.evaluate("__state()"); P0 = [st['x'], st['z']]; H0 = st['heading']
NOKEYS = {'w': False, 's': False, 'a': False, 'd': False, 'jump': False}
def step(n): pg.evaluate("n=>__fstep(n,1000/60,null)", n)
def live(): return pg.evaluate("__physDials.live()")
def drop():   # stand still, then hang her 6 units over flat ground with no speed
    pg.evaluate("a=>{__st({speed:0});__vy(0);__fstep(1,1000/60,a)}", NOKEYS)
    y = pg.evaluate("a=>__gH(a[0],a[1])", P0) + 6
    pg.evaluate("a=>{__put(a[0],a[1],a[2]);__setHd(a[3]);__yaw(a[3]);__st({speed:0,ballOn:false,segs:100});__vy(0)}", [P0[0], y, P0[1], H0])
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
