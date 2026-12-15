# Installer Without Game: build-and-install.sh with no game/ folder beside it stops with a message before npm runs or anything in ~/PolyRunner changes
import os, sys, shutil, subprocess, tempfile
T = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); REPO = os.path.dirname(T)
sys.path.insert(0, os.path.join(T, 'lib')); from check import chk, done

tmp = tempfile.mkdtemp(prefix='installer-', dir='/tmp')
app, home, bin_ = (os.path.join(tmp, n) for n in ('app', 'home', 'bin'))
for d in (app, home + '/PolyRunner', bin_): os.makedirs(d)
shutil.copy(os.path.join(REPO, 'desktop', 'build-and-install.sh'), app)
open(home + '/PolyRunner/PolyRunner.AppImage', 'w').write('installed before')
# stand-ins for node and npm, so nothing is downloaded or built
for name, body in [('node', 'echo "22 12"'), ('npm', 'echo "$@" >> "%s/npm-calls"; [ "$1" = run ] && mkdir -p dist && echo new > dist/x.AppImage; true' % tmp)]:
    open(os.path.join(bin_, name), 'w').write('#!/bin/sh\n' + body + '\n'); os.chmod(os.path.join(bin_, name), 0o755)
r = subprocess.run(['bash', app + '/build-and-install.sh'], stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=60,
                   env={'HOME': home, 'PATH': bin_ + ':/usr/bin:/bin', 'NVM_DIR': tmp + '/no-nvm'})
out = r.stdout + r.stderr
chk('it stops with an error that names the missing game folder', r.returncode != 0 and 'game/index.html' in out, (r.returncode, out[-200:]))
chk('npm never runs', not os.path.exists(tmp + '/npm-calls'))
chk('the installed app is left as it was', open(home + '/PolyRunner/PolyRunner.AppImage').read() == 'installed before')
shutil.rmtree(tmp)
done()
