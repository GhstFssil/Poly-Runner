# Free Look: each Caps Lock press flips it; on, the mouse turns only the camera, never her (standing or running); off, the camera swings back behind her and the mouse steers her again
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=320, h=200, draw=False); pg = g.pg
LEVEL = {'version': 2, 'width': 40, 'terrain': '', 'pieces': [{'len': 3000}], 'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0}]}   # one long flat path: nothing nudges her heading
pg.evaluate("j=>__sbStart(j)", LEVEL); until(pg, "()=>__dbg().playing", 30000); ticks(pg, 0.5)
def wrap(a): return (a + math.pi) % (2 * math.pi) - math.pi
def st(): return pg.evaluate("__state()")
def caps(): pg.keyboard.press('CapsLock'); frames(pg, 1)   # the key acts at once
def mouse(dx): pg.evaluate("d=>document.dispatchEvent(new MouseEvent('mousemove',{movementX:d,movementY:0}))", dx)
s = st()
chk('off at the start', not s['freeLook'] and not s['lookBack'])
caps(); s = st()
chk('Caps Lock: Free Look on', s['freeLook'] and not s['lookBack'])
h0, y0 = s['heading'], s['yaw']
mouse(200); frames(pg, 3); s = st()
chk('standing: the mouse turns the camera (%.3f) but not her (%.4f)' % (wrap(s['yaw'] - y0), wrap(s['heading'] - h0)), abs(wrap(s['yaw'] - y0)) > 0.1 and abs(wrap(s['heading'] - h0)) < 1e-4)
pg.keyboard.down('w'); ticks(pg, 1.5); s = st(); h1, y1 = s['heading'], s['yaw']
mouse(-300); ticks(pg, 1); s = st()
chk('running (%.1f Zips): the mouse turns the camera (%.3f), she keeps her way (%.4f)' % (s['speed'] / 2, wrap(s['yaw'] - y1), wrap(s['heading'] - h1)), s['speed'] > 4 and abs(wrap(s['yaw'] - y1)) > 0.1 and abs(wrap(s['heading'] - h1)) < 1e-3)
s = pg.evaluate("()=>{document.dispatchEvent(new KeyboardEvent('keydown',{code:'CapsLock'}));return __state()}")   # read at once: the swing back can finish within a few frames
chk('Caps Lock again: Free Look off, the camera swinging back', not s['freeLook'] and s['lookBack'])
ok = until(pg, "()=>!__state().lookBack", 5000); s = st()
chk('the camera is back behind her (off by %.4f)' % wrap(s['yaw'] - s['heading']), ok and abs(wrap(s['yaw'] - s['heading'])) < 0.03)
h2 = s['heading']
mouse(200); ticks(pg, 1); s = st()
chk('off, running: the mouse steers her again (turned %.3f)' % wrap(s['heading'] - h2), abs(wrap(s['heading'] - h2)) > 0.1)
pg.keyboard.up('w')
chk_errors(g)
done(g)
