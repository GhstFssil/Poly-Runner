# Repo paths: the build and test scripts find the repo from their own location, so a clone in any folder builds and tests (no fixed /home/claude/poly-runner)
import os, sys, shutil, subprocess, re
T = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); REPO = os.path.dirname(T)
sys.path.insert(0, os.path.join(T, 'lib')); from check import chk, done

SCRIPTS = ['tests/setup.sh', 'tests/chk.py', 'tests/mk_test.py', 'tools/mk_pe_embed.py', 'tools/mk_electron.py', 'tools/package.py', 'tools/build.py', 'tools/rebuild.py']
for f in SCRIPTS:
    s = open(os.path.join(REPO, f)).read()
    chk('no fixed home folder in ' + f, not re.search(r'/home/\w+', s))

# a copy of the repo somewhere else: its own chk.py and mk_test.py work there, run from an unrelated folder
D = '/tmp/polyrun-work/elsewhere/clone'
shutil.rmtree(os.path.dirname(D), ignore_errors=True)
shutil.copytree(REPO, D, ignore=shutil.ignore_patterns('.git', 'node_modules', 'sweep-reports'))
r = subprocess.run(['python3', D + '/tests/chk.py'], capture_output=True, text=True, cwd='/')
chk('chk.py from the copy: build in sync', 'build in sync' in r.stdout, r.stdout[-200:] + r.stderr[-200:])
chk('chk.py from the copy: syntax OK', 'syntax OK' in r.stdout)
r = subprocess.run(['sh', D + '/tests/setup.sh'], capture_output=True, text=True, cwd='/')
chk('setup.sh from the copy builds the test copy', r.returncode == 0 and 'test copy ->' in r.stdout, r.stdout[-200:] + r.stderr[-200:])
shutil.rmtree(os.path.dirname(D), ignore_errors=True)
done()
