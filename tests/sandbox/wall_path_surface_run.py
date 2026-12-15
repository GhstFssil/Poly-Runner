# Surface Run on a wall path: running onto a path banked to 85° puts her on Surface Run (Stick = cos 85°), gravity slides her down its face, sliding off its low edge onto the ground she keeps her speed; a jump leaves straight out from the face
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
LEVEL = {'version': 2, 'width': 9, 'terrain': '', 'pieces': [{'len': 200}, {'len': 60, 'b0': 0, 'roll': 85}, {'len': 300, 'roll': 85}, {'len': 300, 'roll': 0}],
         'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0}]}
pg.evaluate("j=>__sbStart(j)", LEVEL); ticks(pg, 1.2)
pg.evaluate("document.getElementById('dvinvBtn').click()")
X = pg.evaluate("__L3X()"); H0 = pg.evaluate("__state()")['heading']
NK = {'w': False, 's': False, 'a': False, 'd': False, 'jump': False}
def place(z, zips):
    pg.evaluate("window.__unhold && __unhold()"); pg.evaluate("j=>__sbStart(j)", LEVEL); ticks(pg, 1.2); pg.evaluate("document.getElementById('dvinvBtn').click()")   # a fresh start each run (a fall can leave her face down)
    pg.evaluate("a=>{__st({speed:0});__vy(0);__fstep(1,1000/60,a)}", NK)
    y = pg.evaluate("a=>__gH(a[0],a[1])", [X, z])
    pg.evaluate("a=>{__put(a[0],a[1],a[2]);__setHd(a[3]);__yaw(a[3]);__st({speed:a[4],ballOn:false,segs:100});}", [X, y, z, H0, zips * 2])
place(-230, 60); kk = dict(NK); kk['w'] = True; tr = []
for i in range(150):
    pg.evaluate("a=>__fstep(a[0],1000/60,a[1])", [1, kk]); kk = None
    tr.append(pg.evaluate("()=>{var s=__sr(),h=__hd();return [s.on,+s.stick.toFixed(3),h[2]/2,__dbg().y,h[5]]}"))
on = [t for t in tr if t[0]]
chk('onto the wall: Surface Run, Stick = the cosine of its bank (80.5° to 85°)', len(on) > 5 and all(math.cos(math.radians(85)) - 0.01 < t[1] < math.cos(math.radians(80.5)) + 0.01 for t in on), (len(on), on[:1]))
chk('gravity slides her down its face', on[-1][3] < on[0][3] - 1, (on[0][3], on[-1][3]))
k0 = next(i for i, t in enumerate(tr) if t[0]); k1 = next(i for i in range(k0, len(tr)) if not tr[i][0]); after = tr[k1:k1 + 5]; on = tr[k0:k1]
chk('off its low edge onto the ground: she keeps her speed', len(after) == 5 and all(t[4] and t[2] > 55 for t in after), after)
place(-230, 60); kk = dict(NK); kk['w'] = True
for i in range(20):
    pg.evaluate("a=>__fstep(a[0],1000/60,a[1])", [1, kk]); kk = None
    if pg.evaluate("__sr().on"): break
pg.evaluate("a=>__fstep(a[0],1000/60,a[1])", [1, dict(NK, w=True, jump=True)])
pg.evaluate("a=>__fstep(a[0],1000/60,a[1])", [2, dict(NK, w=True, jump=False)])
st = pg.evaluate("()=>[__sr().on, __state().vy, __dbg().x - __L3X()]")
chk('a jump leaves straight out from the face: off it, moved out along the face\'s up (to the right: an 85° bank\'s face looks right), not straight up', not st[0] and st[2] > 0.5, st)
chk_errors(g)
done(g)
