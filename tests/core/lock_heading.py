# Lock Heading: the Caps Lock press that turns Free Look on turns her (Molly, then Comet) once along the path under her; 1 s cooldown; a turn over 30 degrees above 20 Zips trips her
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from build import *
from check import chk as _chk, done, until, ticks, ready, frames
from rig import *
import sys, math
html = sys.argv[1] if len(sys.argv) > 1 else HTML
g = Rig(w=320, h=200, draw=False, html=html); pg = g.pg
pg.evaluate("(ids)=>ids.forEach(function(i){var e=document.getElementById(i);if(e)e.click()})", ['bLevels', 'bLevel1', 'pcLast']); until(pg, "()=>__dbg().playing", 30000); ticks(pg, 1)
def chk(name, c, L=None): return _chk(name, c, '' if c else ' %s' % lh())
def wrap(a): return (a + math.pi) % (2 * math.pi) - math.pi
def lh(): return pg.evaluate("__lh()")
def caps(): pg.keyboard.press('CapsLock'); frames(pg, 1)   # the key acts at once
p0 = lh()[0]
HOME = pg.evaluate("[__dbg().x,__dbg().y,__dbg().z]")
chk('a path under her at the start', p0 is not None)
pg.evaluate("(h)=>__st({speed:0,heading:h,yaw:h})", p0 + 0.35); caps(); L = lh()
chk('Free Look on, turned onto the path (off by %.3f)' % wrap(L[1] - p0), L[4] and abs(wrap(L[1] - p0)) < 0.02)
# from here she stays in Free Look while her heading is set (out of it, standing still, she turns to face the camera), then off and on again
def reon(): caps(); chk('  (off between)', not lh()[4]); caps()
CD = """(h)=>{function k(){document.dispatchEvent(new KeyboardEvent('keydown',{code:'CapsLock'}));}
  __st({heading:h,yaw:h}); k(); k(); var a=__lh(); __st({heading:h,yaw:h}); k(); k(); return [a, __lh()];}"""
until(pg, "()=>__lh()[2]<=0", 3000); A, L = pg.evaluate(CD, p0 + 0.35)
chk('press after the cooldown turns her (off by %.3f)' % wrap(A[1] - p0), A[4] and abs(wrap(A[1] - p0)) < 0.02)
chk('press again at once: no turn (cooldown %.0f ms left)' % L[2], L[4] and abs(wrap(L[1] - p0 - 0.35)) < 0.01 and L[2] > 900)
until(pg, "()=>__lh()[2]<=0", 3000)
pg.evaluate("(h)=>__st({heading:h,yaw:h})", p0 + 2.9); reon(); L = lh()
chk('facing back along the path: turns to the nearer way (off by %.3f)' % wrap(L[1] - p0 - math.pi), abs(wrap(L[1] - p0 - math.pi)) < 0.02)
until(pg, "()=>__lh()[2]<=0", 3000)
pg.evaluate("(h)=>__st({heading:h,yaw:h,speed:30*2})", p0 + 0.8); reon(); L = lh()
chk('45 degrees off at 30 Zips: she trips, heading kept', L[3] and abs(wrap(L[1] - p0 - 0.8)) < 0.01)
chk('off the path: no path heading', pg.evaluate("(function(){var p=[__dbg().x,__dbg().y,__dbg().z];__pos(p[0]+60,p[1],p[2]);var r=__lh()[0];__pos(p[0],p[1],p[2]);return r})()") is None)
# Comet: the same Lock Heading, on her feet and in Hover; a trip in Hover ends it. Leaving Hover faster than 40 Zips trips her too
pg.evaluate("__setChar('comet')"); ticks(pg, 2.5)
def calm(): pg.evaluate("__st({speed:0})"); until(pg, "!__lh()[3]", 15000); pg.evaluate("(p)=>__pos(p[0],p[1],p[2])", HOME); ticks(pg, 0.2)
def com(): return pg.evaluate("__comet()")
calm(); p0 = lh()[0] if lh()[0] is not None else p0
pg.evaluate("(h)=>__st({speed:0,heading:h,yaw:h})", p0 + 0.35); reon(); L = lh()
chk('Comet: turned onto the path (off by %.3f)' % wrap(L[1] - p0), not L[3] and abs(wrap(L[1] - p0)) < 0.02)
until(pg, "()=>__lh()[2]<=0", 3000); pg.evaluate("__setPower(60)"); pg.keyboard.press('Digit2'); ticks(pg, 0.3)
pg.evaluate("(h)=>__st({speed:0,heading:h,yaw:h})", p0 + 0.35); reon(); L = lh()
chk('Comet in Hover: turned onto the path (off by %.3f)' % wrap(L[1] - p0), com()['hov'] and abs(wrap(L[1] - p0)) < 0.02)
until(pg, "()=>__lh()[2]<=0", 3000)
pg.evaluate("(h)=>__st({heading:h,yaw:h,speed:30*2})", p0 + 0.8); reon(); L = lh()
chk('Comet in Hover, 45 degrees off at 30 Zips: trips, Hover off', L[3] and not com()['hov'] and abs(wrap(L[1] - p0 - 0.8)) < 0.01)
calm(); chk('  (Faceplant over)', not lh()[3])
def hovOff(z):
    pg.evaluate("__setPower(60)"); pg.keyboard.press('Digit2'); until(pg, "__comet().hov", 3000)
    if not com()['hov']: return 'Hover did not turn on'
    r = pg.evaluate("(z)=>{__st({speed:z*2}); document.dispatchEvent(new KeyboardEvent('keydown',{code:'Digit2'})); document.dispatchEvent(new KeyboardEvent('keyup',{code:'Digit2'})); return [__comet().hov, __lh()[3]];}", z)
    calm(); return r
r = hovOff(38); chk('Comet leaves Hover at 38 Zips: no Faceplant %s' % r, r == [False, False])
r = hovOff(42); chk('Comet leaves Hover at 42 Zips: Faceplant %s' % r, r == [False, True])
errs = [e for e in g.errs if 'flatShading' not in e and 'ERR_FAILED' not in e and 'GL Driver' not in e]
chk('no page errors %s' % errs[:2], not errs)
done(g)
