# Camera Zoom: each wheel notch moves the camera 10% in or out, held to 4 to 20 and saved (a saved value outside that is ignored); the camera stands that far from her, stretched by her speed up to 30%
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=320, h=200, draw=False); pg = g.pg
def play():
    pg.evaluate("(ids)=>ids.forEach(function(i){var e=document.getElementById(i);if(e)e.click()})", ['bLevels', 'bLevel1', 'pcLast']); until(pg, "()=>__dbg().playing", 30000); ticks(pg, 0.5)
def z(): return pg.evaluate("__state().camZoom")
def saved(): return pg.evaluate("localStorage.getItem('pr_camzoom')")
def wheel(dy, n=1): pg.evaluate("a=>{for(var i=0;i<a[1];i++)window.dispatchEvent(new WheelEvent('wheel',{deltaY:a[0],cancelable:true}))}", [dy, n])
# the camera's distance from the point it looks at (her head height, 2.3 up), against the zoom times the speed stretch
BOOM = "()=>{var T=__T(),c=T.camera.position,p=T.player.position,s=__state();var f=new T.THREE.Vector3(p.x,p.y+2.3,p.z);return [c.distanceTo(f), s.camZoom*s.camPull, s.camPull]}"
play()
z0 = z()
chk('nothing saved: the zoom starts at the default 8.5 (%.2f)' % z0, abs(z0 - 8.5) < 1e-6)
until(pg, "()=>Math.abs(__state().camPull-1)<0.002", 5000); frames(pg)
b = pg.evaluate(BOOM)
chk('standing still: the camera stands the zoom away from her (%.2f vs %.2f)' % (b[0], b[1]), abs(b[0] - b[1]) < 0.05 and abs(b[2] - 1) < 0.01)
wheel(100); z1 = z()
chk('a notch out: 10%% farther (%.3f), saved as %s' % (z1, saved()), abs(z1 - z0 * 1.1) < 1e-6 and saved() == '%.2f' % z1)
wheel(-100); z2 = z()
chk('a notch in: back to %.3f' % z2, abs(z2 - z0) < 1e-6)
wheel(100, 30)
chk('far out: held at 20 (%.3f, saved %s)' % (z(), saved()), abs(z() - 20) < 1e-6 and saved() == '20.00')
frames(pg, 3); b = pg.evaluate(BOOM)
chk('the camera follows the zoom (%.2f vs %.2f)' % (b[0], b[1]), abs(b[0] - b[1]) < 0.1)
wheel(-100, 40)
chk('far in: held at 4 (%.3f, saved %s)' % (z(), saved()), abs(z() - 4) < 1e-6 and saved() == '4.00')
wheel(100, 6); zr = z()
# her speed stretches the camera out (20% at her top speed, 30% at most), and it eases back when she stops
pg.keyboard.down('w'); ticks(pg, 4)
b = pg.evaluate(BOOM); sp = pg.evaluate("__state().speed")
chk('running (%.1f Zips): the camera pulls out (stretch %.3f)' % (sp / 2, b[2]), 1.02 < b[2] <= 1.3 + 1e-6)
chk('  and stands zoom times stretch away (%.2f vs %.2f)' % (b[0], b[1]), abs(b[0] - b[1]) < 0.3)
pg.keyboard.up('w')
MAXP = "()=>new Promise(function(r){var n=0,m=0;(function f(){__st({speed:5000});var c=__state().camPull;m=Math.max(m,c);if(++n>=900||c>1.295)return r(m);requestAnimationFrame(f)})()})"   # held far past her top speed until the stretch settles (900 frames at most); the largest stretch seen
cp = pg.evaluate(MAXP)
chk('far past her top speed: the stretch stops at 30%% (%.3f)' % cp, 1.25 < cp <= 1.3 + 1e-6)
pg.evaluate("__st({speed:0})")
chk('stopped: the stretch eases back to none', until(pg, "()=>Math.abs(__state().camPull-1)<0.01", 15000), pg.evaluate("__state().camPull"))
chk('the zoom is unchanged by speed (%.3f)' % z(), abs(z() - zr) < 1e-6)
# a saved zoom is read back on the next load; one outside 4 to 20 is ignored
pg.evaluate("localStorage.setItem('pr_camzoom','12.50')"); pg.reload(); ready(pg); play()
chk('saved 12.50: the next load starts there (%.3f)' % z(), abs(z() - 12.5) < 1e-6)
pg.evaluate("localStorage.setItem('pr_camzoom','50')"); pg.reload(); ready(pg); play()
chk('saved 50 (out of range): the default 8.5 instead (%.3f)' % z(), abs(z() - 8.5) < 1e-6)
chk_errors(g)
done(g)
