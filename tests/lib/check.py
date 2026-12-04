# Shared pass/fail contract for every test: chk() prints a PASS/FAIL line, done() prints ALL PASS / SOME FAILED and exits 1 on any failure
import sys
__all__ = ['chk', 'done', 'passing', 'until', 'page_errors', 'chk_errors']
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
