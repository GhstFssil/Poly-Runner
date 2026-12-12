# Physics Engine: a fixed set of inputs at a fixed timestep moves her exactly as the recorded run (tests/fixtures/physics_same.json) did
# Run with --record to write the fixture (only on a build whose movement is the reference). Each case places her, sets her speed,
# heading and keys, then runs frames of exactly 1/60 s (the test copy's __fstep), noting her state every 5 frames.
import sys, os, json; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
FIX = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'fixtures', 'physics_same.json')
REC = '--record' in sys.argv
g = Rig(w=480, h=320, draw=False); pg = g.pg
LEVEL = {'version': 2, 'width': 9, 'terrain': 'grass', 'pieces': [{'len': 800}], 'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0},
         {'type': 'hill', 'id': 2, 'x': 200, 'z': -200, 'radius': 60, 'height': 25}]}
pg.evaluate("j=>__sbStart(j)", LEVEL); ticks(pg, 1.2)
pg.evaluate("document.getElementById('dvinvBtn').click()")   # Invulnerable: nothing in the cases should cost hearts
pg.evaluate("""()=>{var a=12345;Math.random=function(){a|=0;a=a+0x6D2B79F5|0;var t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};}""")   # the same random numbers on every run
X = pg.evaluate("__L3X()"); st = pg.evaluate("__state()"); P0 = [st['x'], st['z']]; H0 = st['heading']
C = [X + 200, -200]
NOKEYS = {'w': False, 's': False, 'a': False, 'd': False, 'jump': False}
def place(x, z, dy=0, speed=0, h=H0, yaw=None, ball=False, air=False):
    y = pg.evaluate("a=>__gH(a[0],a[1])", [x, z]) + dy
    pg.evaluate("a=>{__put(a[0],a[1],a[2]);__setHd(a[3]);__yaw(a[4]);__st({speed:a[5],ballOn:a[6],segs:100});if(a[7])__vy(0);}", [x, y, z, h, h if yaw is None else yaw, speed, ball, air])
def run(n, keys=None):
    out = []
    k = dict(NOKEYS); k.update(keys or {})
    for i in range(0, n, 5):
        pg.evaluate("a=>__fstep(a[0],1000/60,a[1])", [5, k]); k = None
        s = pg.evaluate("__state()")
        out.append([round(s['x'], 6), round(s['y'], 6), round(s['z'], 6), round(s['speed'], 6), round(s['heading'], 6), round(s['vy'], 6), s['grounded']])
    return out
def keys(n, **k): return run(n, k)
T = {}
place(*P0); T['flat run'] = keys(180, w=True)
T['coast'] = keys(90); T['brake'] = keys(60, s=True)
place(*P0, speed=60, yaw=H0 + 1); T['steer'] = keys(120, w=True)
place(*P0, speed=70); T['drift'] = keys(60, w=True, a=True) + keys(30, w=True)
place(*P0, speed=200); T['past top speed'] = keys(120, w=True)
place(C[0] + 55, C[1], h=3.14159265 / 2); T['uphill run'] = keys(180, w=True)
place(C[0] + 55, C[1], speed=50, h=3.14159265 / 2); T['uphill coast'] = keys(120)
place(C[0] + 15, C[1], h=-3.14159265 / 2); T['downhill run'] = keys(150, w=True)
place(C[0] + 15, C[1], speed=20, h=-3.14159265 / 2); T['downhill coast'] = keys(120)
place(C[0] + 35, C[1], speed=40, h=0); T['across the slope'] = keys(120, w=True)
place(C[0] + 35, C[1], h=0.5); T['standing on the slope'] = keys(90)
place(*P0, speed=40); T['jump'] = keys(10, w=True, jump=True) + keys(80, w=True)
place(*P0, dy=40, air=True); T['fall'] = keys(120)
place(*P0, ball=True); T['Barrier roll'] = keys(120, w=True)
place(*P0, dy=30, ball=True, air=True); T['Barrier slam'] = keys(60, s=True)
pg.evaluate("__st({ballOn:false})"); pg.evaluate("__unhold()")
if REC:
    json.dump(T, open(FIX, 'w'), separators=(',', ':')); print('recorded', FIX, sum(len(v) for v in T.values()), 'samples')
    chk('recorded', True)
else:
    R = json.load(open(FIX))
    for name, rows in R.items():
        got = T.get(name, [])
        bad = next((i for i, (a, b) in enumerate(zip(rows, got)) if any(abs(p - q) > 1e-5 if isinstance(p, float) or isinstance(q, float) else p != q for p, q in zip(a, b))), None)
        chk(name + ': same as the recorded run', len(got) == len(rows) and bad is None, '' if bad is None else 'first differs at frame %d: %s vs %s' % (bad * 5 + 5, rows[bad], got[bad]))
chk_errors(g)
done(g)
