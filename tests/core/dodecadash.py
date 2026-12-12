# Dodecadash: in the Barrier, standing still, S held then let go launches her at 20 Zips per second held, 120 at most; under 0.25 s nothing
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
LEVEL = {'version': 2, 'width': 9, 'terrain': 'grass', 'pieces': [{'len': 3000}], 'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0}]}
pg.evaluate("j=>__sbStart(j)", LEVEL); ticks(pg, 1.2)
pg.evaluate("document.getElementById('dvinvBtn').click()")
st = pg.evaluate("__state()"); P0 = [st['x'], st['z']]; H0 = st['heading']
NOKEYS = {'w': False, 's': False, 'a': False, 'd': False, 'jump': False}
def dash(frames):   # stand still in the Barrier, hold S for frames/60 s (fixed 1/60 s steps), let go; her speed in Zips one frame after
    pg.evaluate("a=>{__st({speed:0});__vy(0);__fstep(1,1000/60,a)}", NOKEYS)
    y = pg.evaluate("a=>__gH(a[0],a[1])", P0)
    pg.evaluate("a=>{__put(a[0],a[1],a[2]);__setHd(a[3]);__yaw(a[3]);__st({speed:0,ballOn:true,segs:100});__vy(0)}", [P0[0], y, P0[1], H0])
    k = dict(NOKEYS); k['s'] = True
    pg.evaluate("a=>__fstep(a[0],1000/60,a[1])", [frames, k])
    held = pg.evaluate("__physDials.live().speed")
    pg.evaluate("a=>__fstep(1,1000/60,a)", NOKEYS)
    return held, pg.evaluate("__physDials.live().speed")
h, v = dash(60)   # within 0.5 Zips: the frame after the launch already takes off a little rolling slowdown (about 0.35)
chk('charging she stays still (%.2f Zips)' % h, abs(h) < 0.01)
chk('1 s held: launched at 20 Zips (%.2f)' % v, abs(v - 20) < 0.5)
h, v = dash(150)
chk('2.5 s held: launched at 50 Zips (%.2f)' % v, abs(v - 50) < 0.5)
h, v = dash(480)
chk('8 s held: held to the Top Launch Speed, 120 Zips (%.2f)' % v, abs(v - 120) < 0.5)
h, v = dash(12)
chk('0.2 s held (under 0.25 s): no launch (%.2f Zips)' % v, abs(v) < 0.01)
chk_errors(g); done(g)
