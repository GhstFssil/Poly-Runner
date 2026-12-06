# Measured curves (Physics Engine phase 5): runs every measurement on the Test Track for Molly, Comet (and Hover), Brass (and Pyrarmor)
# and writes curves.json and report.html (charts and expected-against-measured tables) to /tmp/polyrun-work/physics-curves/.
# Usage: python3 tests/tools/physics_curves.py [--dial key=value ...] [--only molly,comet_hover] [--quick] [--out DIR] [--compare OLD.json]
#   --dial: a Dial Table key (stat.* or phys.*) for every run, e.g. --dial phys.termSlope=1 --dial stat.driveFade=50
#   --compare: a curves.json from an earlier run (another build or other dials), drawn dashed beside this one
import sys, os, json, argparse, datetime
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from rig import Rig
from curves import Curves, CONFIGS
ap = argparse.ArgumentParser()
ap.add_argument('--dial', action='append', default=[]); ap.add_argument('--only', default=''); ap.add_argument('--quick', action='store_true')
ap.add_argument('--out', default='/tmp/polyrun-work/physics-curves'); ap.add_argument('--compare', default='')
A = ap.parse_args()
dials = {}
for d in A.dial:
    k, v = d.split('='); dials[k.strip()] = float(v)
cfgs = [c for c in A.only.split(',') if c] or CONFIGS
g = Rig(w=480, h=320, draw=False)
try:
    cv = Curves(g, dials)
    res = {'made': datetime.datetime.now().isoformat(timespec='seconds'), 'dials': dials, 'configs': cv.all(cfgs, A.quick),
           'version': g.pg.evaluate("(document.querySelector('.ver')||{}).textContent||''")}
finally:
    errs = g.errs; g.close()
os.makedirs(A.out, exist_ok=True)
jp = os.path.join(A.out, 'curves.json'); json.dump(res, open(jp, 'w'), indent=1)
old = json.load(open(A.compare)) if A.compare else None
tpl = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'fixtures', 'physics_curves_report.html')).read()
hp = os.path.join(A.out, 'report.html')
open(hp, 'w').write(tpl.replace('/*DATA*/null', json.dumps(res)).replace('/*OLD*/null', json.dumps(old)))
for c, r in res['configs'].items():
    E, M = r['expected'], r['measured']
    print('%-12s mode %s  0->top %ss (expect %.3f)  coast %ss (%.3f)  brake %ss (%.3f)  jump %s (%.3f)  fall Term %s (%.3f) in %ss (%.3f)' % (
        c, 'on' if r['modeOn'] else 'NOT SET', M['tTop'], E['tTop'], M['tCoast'], E['tCoast'], M['tBrake'], E['tBrake'], M['jumpH'], E['jumpH'], M['fallTerm'], E['termV'], M['fallTTerm'], E['tTerm']))
if errs: print('page errors:', errs[:3])
print('wrote', jp, 'and', hp)
