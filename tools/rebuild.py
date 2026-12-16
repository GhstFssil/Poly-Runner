# The step after every edit, in one: the Path Editor embed and the build (mk_pe_embed.py does both), the checks (tests/chk.py) and the test copy (tests/mk_test.py).
# Prints "ok", or only what failed (exit 1).   python3 tools/rebuild.py
import os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STEPS = [('tools/mk_pe_embed.py', []),
         ('tests/chk.py', ['build in sync', 'syntax OK', 'swallowed-code check: clean']),   # chk.py exits 0 even when a check fails: these lines say it passed
         ('tests/mk_test.py', [])]
for script, wanted in STEPS:
    r = subprocess.run([sys.executable, os.path.join(ROOT, script)], capture_output=True, text=True)
    if r.returncode or not all(w in r.stdout for w in wanted):
        print('FAILED: ' + script)
        print('\n'.join((r.stdout + r.stderr).strip().split('\n')[-30:]))
        sys.exit(1)
print('ok')
