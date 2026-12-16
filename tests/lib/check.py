# Shared pass/fail contract for every test: chk() prints a PASS/FAIL line, done() prints ALL PASS / SOME FAILED and exits 1 on any failure
import sys
__all__ = ['chk', 'done', 'passing', 'until', 'ready', 'pe_ready', 'ticks', 'frames', 'GAME_READY', 'PE_READY', 'page_errors', 'chk_errors', 'hurt_flashes', 'trace']
_fails = []
_n = 0

def chk(name, c, extra=''):
    """One check: PASS/FAIL <name> [extra]. Returns the result so a test can branch on it."""
    global _n
    _n += 1
    ok = bool(c)
    if not ok: _fails.append(str(name))
    print(('PASS ' if ok else 'FAIL ') + str(name) + ('' if extra == '' else ' ' + str(extra)), flush=True)
    return ok

def passing():
    """True while no check has failed."""
    return not _fails

def until(pg, js, ms=10000, arg=None):
    """Wait for a game state: True once the JS expression (or function of arg) is truthy, False after ms. Use instead of a plain sleep."""
    try:
        pg.wait_for_function(js, arg=arg, timeout=ms, polling=50)
        return True
    except Exception:
        return False

GAME_READY = "()=>typeof __dbg==='function'&&typeof __molly==='function'&&__molly().on&&!!document.querySelector('.scr.on')"

def ready(pg, ms=30000):
    """Wait for the game page to finish loading (hooks in, Molly's model loaded, a screen showing)."""
    ok = until(pg, GAME_READY, ms)
    if not ok: print('WAIT TIMEOUT ready: the game page did not load', flush=True)
    return ok

PE_READY = "()=>document.readyState==='complete'&&!!document.getElementById('load')&&typeof document.getElementById('load').onclick==='function'"

def pe_ready(pg, ms=15000):
    """Wait for the standalone Path Editor page to load (its handlers are synchronous: after that, read state straight after an action, or frames() before reading layout or pixels)."""
    ok = until(pg, PE_READY, ms)
    if not ok: print('WAIT TIMEOUT pe_ready: the Path Editor page did not load', flush=True)
    return ok

def ticks(pg, secs, ms=None):
    """Wait until secs of game time have been played (test copy's __simT; stands still while paused or in a menu).
    Use for 'let her run / fall / hold a key for a while': unlike a sleep it doesn't depend on the frame rate."""
    if not pg.evaluate("typeof __dbg==='function'&&__dbg().playing"):
        f = sys._getframe(1)
        print('WAIT NOT RUNNING ticks(%s) at %s:%d: the game is paused or in a menu; wait for a state instead' % (secs, f.f_code.co_filename.split('tests/')[-1], f.f_lineno), flush=True)
        return False
    t0 = pg.evaluate("window.__simT||0")
    ok = until(pg, "a=>(window.__simT||0)>=a", ms or max(15000, int(secs * 8000)), t0 + secs)
    if not ok: print('WAIT TIMEOUT ticks(%s): the game was not running' % secs, flush=True)
    return ok

def trace(pg, secs, ms=None):
    """Play secs of game time, sampling her state every frame: a list of __state() dicts, each with t (seconds of game time since the call)."""
    out = pg.evaluate("""([secs,cap])=>new Promise(function(done){var t0=window.__simT||0,w=performance.now(),out=[];(function f(){var s=__state();s.t=(window.__simT||0)-t0;out.push(s);if(s.t<secs&&performance.now()-w<cap)requestAnimationFrame(f);else done(out)})()})""", [secs, ms or max(15000, int(secs * 8000))])
    if out[-1]['t'] < secs: print('WAIT TIMEOUT trace(%s): the game was not running' % secs, flush=True)
    return out

def hurt_flashes(pg):
    """Start counting the hurt flashes from 0: each one adds to window.__flashes."""
    pg.evaluate("()=>{window.__flashes=0;if(window.__flashObs)return;var h=document.getElementById('hurt');window.__flashObs=new MutationObserver(function(){if(h.classList.contains('on'))__flashes++});__flashObs.observe(h,{attributes:true,attributeFilter:['class']})}")

def frames(pg, n=2):
    """Wait for n drawn frames (after a change to the preview or the page, before reading pixels or layout)."""
    pg.evaluate("n=>new Promise(function(r){(function f(k){if(k<=0)return r();requestAnimationFrame(function(){f(k-1)})})(n)})", n)
    return True

NOISE = ('flatShading', 'ERR_FAILED', 'GL Driver', 'GPU stall', 'ReadPixels', 'normalized normal')

def page_errors(g, *ignore):
    """A harness's page errors and console errors/warnings, without the known swiftshader and offline noise."""
    return [e for e in g.errs if not any(n in e for n in NOISE + ignore)]

def chk_errors(g, *ignore):
    """Check: no page errors (see page_errors)."""
    e = page_errors(g, *ignore)
    return chk('no page errors', not e, e[:3] if e else '')

def done(*close):
    """Close any harnesses passed in, print the verdict and exit (1 on any failure, or if nothing was checked)."""
    for g in close:
        try: g.close()
        except Exception as e: print('close failed:', e)
    good = _n > 0 and not _fails
    if _n == 0: print('FAIL no checks ran')
    print('ALL PASS' if good else 'SOME FAILED (%d of %d): %s' % (len(_fails), _n, ', '.join(_fails[:8])), flush=True)
    sys.exit(0 if good else 1)
