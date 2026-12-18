# Rig Editor rebuild timer: rebuild ms, the CPU time per function inside a source line range, and hashes of the geometry and the
# face sheet's pixels (equal hashes before and after a speed-up: the same model). Report only.
# Usage: python3 tests/tools/rig_rebuild_ms.py [--n 5] [--lines src/characters/rig-editor.html:505-1099] [--html aud.html]
import sys, os, argparse, hashlib, json
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tests', 'lib'))
from rig import *
a = argparse.ArgumentParser(); a.add_argument('--n', type=int, default=5); a.add_argument('--lines'); a.add_argument('--html')
a = a.parse_args()
g = Rig(draw=False, html=a.html); g.open(); pg = g.pg
D = "document.getElementById('rigHost').__rigdbg()"
def rebuild():
    pg.evaluate(D + ".setP('scale', %s.P.scale)" % D); g.settle()   # the same value again: only marks the model to be rebuilt
    return pg.evaluate(D + ".rebuildMs()")
rebuild()                                                          # the first one warms up and is not counted
cdp = None
if a.lines:
    src, rng = a.lines.rsplit(':', 1); lo, hi = [int(v) for v in rng.split('-')]
    text = open(os.path.join(ROOT, src)).read(); page = open('/tmp/polyrun-work/t/' + g.html).read()
    at = page.find(text[:300]); assert at >= 0, 'source file not found in the test copy'
    off = page.count('\n', 0, at)                                  # the profiler's line numbers count from 0
    cdp = g.ctx.new_cdp_session(pg); cdp.send('Profiler.enable'); cdp.send('Profiler.setSamplingInterval', {'interval': 100}); cdp.send('Profiler.start')
ms = sorted(rebuild() for _ in range(a.n))
print('rebuild ms: median %.1f, min %.1f, max %.1f (%d runs)' % (ms[len(ms) // 2], ms[0], ms[-1], len(ms)))
if cdp:
    pr = cdp.send('Profiler.stop')['profile']
    own = {}
    for i, dt in zip(pr['samples'], pr['timeDeltas']): own[i] = own.get(i, 0) + dt
    fn = {}
    for node in pr['nodes']:
        f = node['callFrame']; line = f['lineNumber'] - off + 1
        if f['url'].endswith(g.html) and lo <= line <= hi:
            k = '%s:%d' % (f['functionName'] or '(anonymous)', line); fn[k] = fn.get(k, 0) + own.get(node['id'], 0)
    print('own CPU ms per rebuild, functions in %s:' % a.lines)
    for k, v in sorted(fn.items(), key=lambda x: -x[1])[:15]: print('  %8.2f  %s' % (v / 1000.0 / a.n, k))
got = pg.evaluate("""()=>{var d=%s,g=d.sk.geometry,o={};Object.keys(g.attributes).sort().forEach(function(k){o[k]=Array.prototype.join.call(g.attributes[k].array,',');});
  if(g.index)o.index=Array.prototype.join.call(g.index.array,',');var c=d.faceSheet();return {geo:JSON.stringify(o),tris:g.attributes.position.count/3,face:c.toDataURL()};}""" % D)
h = lambda s: hashlib.sha1(s.encode()).hexdigest()[:12]
print('geometry %s (%d triangles), face pixels %s' % (h(got['geo']), got['tris'], h(got['face'])))
g.close()
