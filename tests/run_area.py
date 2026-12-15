# Run one area's tests one at a time, re-run any failure alone twice, and print a summary (pass / flaky / failing)
#   python3 tests/run_area.py <area> [<area> ...]     areas: core sandbox characters mobs ui levels path_editor rig_editor, or all
#   python3 tests/run_area.py <area> --only name,name  just those tests
#   python3 tests/run_area.py <area> --prev v213        run against an older build (from its tag) instead of the current one
# A test passes when it exits 0 and prints ALL PASS (tests/lib/check.py). One browser test at a time: each peaks at about 2.3 GB.
import sys, os, re, subprocess, time, glob
T = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(T)
AREAS = ['core', 'sandbox', 'characters', 'mobs', 'ui', 'levels', 'path_editor', 'rig_editor']
LAST = {'path_editor/fuzz.py'}                     # slow: run last
TIMEOUT = 420

def prev_build(tag):
    """Write the test copy of <tag>'s game and its Path Editor to /tmp; return the env that points tests at them."""
    d = '/tmp/polyrun-work/t'
    game = subprocess.run(['git', '-C', REPO, 'show', tag + ':poly-runner.html'], capture_output=True, text=True, check=True).stdout
    pe = subprocess.run(['git', '-C', REPO, 'show', tag + ':path-editor.html'], capture_output=True, text=True, check=True).stdout
    open('/tmp/polyrun-work/prev-game.html', 'w').write(game); open(d + '/prev-pe.html', 'w').write(pe)
    subprocess.run(['python3', os.path.join(T, 'mk_test.py'), '/tmp/polyrun-work/prev-game.html', d + '/prev.html'], check=True, capture_output=True)
    return dict(os.environ, POLY_HTML='prev.html', POLY_PE=d + '/prev-pe.html')

def run(f, env):
    t0 = time.time()
    try:
        r = subprocess.run(['python3', os.path.join(T, f)], capture_output=True, text=True, timeout=TIMEOUT, env=env, cwd='/tmp')
        out, code = r.stdout + r.stderr, r.returncode
    except subprocess.TimeoutExpired as e:
        out, code = (e.stdout or b'').decode(errors='replace') + '\nTIMEOUT after %d s' % TIMEOUT, -1
    ok = code == 0 and 'ALL PASS' in out
    return ok, out, time.time() - t0

def where(out):
    """The deepest traceback line in the test's own file (not a tests/lib helper), with its code: Playwright's last line alone doesn't say which wait failed."""
    L, at = out.split('\n'), None
    for i, l in enumerate(L):
        m = re.match(r'\s*File "(.*)", line (\d+)', l)
        if m and m.group(1).startswith(T + os.sep) and not m.group(1).startswith(os.path.join(T, 'lib') + os.sep):
            at = 'at tests/%s:%s: %s' % (os.path.relpath(m.group(1), T), m.group(2), L[i + 1].strip() if i + 1 < len(L) else '')
    return at

def tail(out, n=12):
    L = [l for l in out.strip().split('\n') if l.startswith('FAIL') or 'Error' in l or 'Traceback' in l or 'TIMEOUT' in l]
    L = (L or out.strip().split('\n'))[-n:]
    at = where(out)
    return '\n'.join(('      ' + l[:220]) for l in L + ([at] if at else []))

def main(argv):
    only, prev, areas = None, None, []
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == '--only': only = set(x.strip().replace('.py', '') for x in argv[i + 1].split(',')); i += 2; continue
        if a == '--prev': prev = argv[i + 1]; i += 2; continue
        areas += AREAS if a == 'all' else [a]; i += 1
    if not areas: print(__doc__ or open(__file__).read().split('\n')[1]); sys.exit(2)
    for a in areas:
        if a not in AREAS: print('unknown area', a, '- one of', ' '.join(AREAS)); sys.exit(2)
    env = prev_build(prev) if prev else dict(os.environ)
    files = [os.path.relpath(f, T) for a in areas for f in sorted(glob.glob(os.path.join(T, a, '*.py')))]
    if only: files = [f for f in files if os.path.basename(f)[:-3] in only]
    files = [f for f in files if f not in LAST] + [f for f in files if f in LAST]
    res = {'pass': [], 'flaky': [], 'failing': []}
    print('running %d tests%s, one at a time' % (len(files), ' on ' + prev if prev else ''), flush=True)
    for f in files:
        ok, out, dt = run(f, env)
        if ok:
            res['pass'].append(f); print('pass    %-48s %5.0fs' % (f, dt), flush=True); continue
        print('FAIL    %-48s %5.0fs\n%s' % (f, dt, tail(out)), flush=True)
        again = [run(f, env)[0] for _ in range(2)]
        kind = 'flaky' if any(again) else 'failing'
        res[kind].append(f); print('  re-runs: %s -> %s' % (' '.join('pass' if x else 'fail' for x in again), kind), flush=True)
    print('\n%d pass, %d flaky, %d failing' % tuple(len(res[k]) for k in ('pass', 'flaky', 'failing')))
    for k in ('flaky', 'failing'):
        for f in res[k]: print('  %-7s %s' % (k, f))
    if res['failing'] and not prev:
        print('Next (CLAUDE.md Testing): run the failing ones on the previous build: --prev <tag> --only <names>')
    sys.exit(0 if not res['flaky'] and not res['failing'] else 1)

if __name__ == '__main__': main(sys.argv[1:])
