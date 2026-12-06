# Measured curves: on the Test Track, Molly's and Comet's (Hover) speed-up, coasting, braking, jump, fall and turns match what their stats say, the Uphill Floor holds on every ramp, and every measurement matches the stored run (tests/fixtures/physics_curves.json)
# Run with --record to write the fixture (only on a build whose movement is the reference).
import sys, os, json; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
from curves import Curves
FIX = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'fixtures', 'physics_curves.json')
REC = '--record' in sys.argv
g = Rig(w=480, h=320, draw=False)
cv = Curves(g); res = cv.all(['molly', 'comet_hover'])
F = 1 / 60
def near(m, e, rel=0.02, fr=0): return m is not None and e is not None and abs(m - e) <= max(abs(e) * rel, fr * F)
for c, r in res.items():
    E, M = r['expected'], r['measured']; n = c + ': '
    chk(n + 'the mode is on from the first run to the last', r['modeOn'])
    if E['driveFade'] == 0: chk(n + '0 to top speed takes top / ACCEL (within 2 frames)', near(M['tTop'], E['tTop'], 0, 2), (M['tTop'], E['tTop']))
    chk(n + 'coasting to a stop takes top / Friction (2%)', near(M['tCoast'], E['tCoast']), (M['tCoast'], E['tCoast']))
    chk(n + 'braking to a stop takes top / (Friction x Braking) (2%)', near(M['tBrake'], E['tBrake'], 0.02, 2), (M['tBrake'], E['tBrake']))
    chk(n + 'jump height is her Jump Height (2%)', near(M['jumpH'], E['jumpH']), (M['jumpH'], E['jumpH']))
    chk(n + 'time in the air is 2 x jump speed / gravity (within 2 frames)', near(M['airtime'], E['airtime'], 0, 2), (M['airtime'], E['airtime']))
    chk(n + 'a long fall tops out at Terminal Velocity (0.5%)', near(M['fallTerm'], E['termV'], 0.005), (M['fallTerm'], E['termV']))
    chk(n + 'it gets there in Terminal Velocity / gravity (within 2 frames)', near(M['fallTTerm'], E['tTerm'], 0, 2), (M['fallTTerm'], E['tTerm']))
    chk(n + 'Gravity Ramp 50 %/s gets there sooner', M['fallRampTTerm'] is not None and M['fallRampTTerm'] < M['fallTTerm'], (M['fallRampTTerm'], M['fallTTerm']))
    tr = [t for t in M['turn'] if t['radius'] is not None]
    chk(n + 'turn radius is speed squared / Grip (or speed / the fastest turn) at each speed (5%)', len(tr) == len(M['turn']) and all(near(t['radius'], t['expected'], 0.05) for t in tr), [(t['v'], t['radius'], t['expected']) for t in M['turn']])
    if E['minUp'] < E['top']:
        mins = {a: o['upFromTop']['min'] for a, o in M['ramps'].items()}
        chk(n + 'holding W up every ramp from top speed she never drops below the Uphill Floor (0.5 Zips for turn scrub)', all(v is not None and v >= E['minUp'] - 0.5 for v in mins.values()), (mins, E['minUp']))
def flat(o, p=''):
    if isinstance(o, dict):
        for k, v in o.items(): yield from flat(v, p + '.' + str(k))
    elif isinstance(o, list) and o and not isinstance(o[0], (int, float)):
        for i, v in enumerate(o): yield from flat(v, p + '[%d]' % i)
    else: yield p, o
got = {c: r['measured'] for c, r in res.items()}
if REC:
    json.dump(got, open(FIX, 'w'), indent=1); print('recorded', FIX)
else:
    old = json.load(open(FIX)); A = dict(flat(old)); B = dict(flat(json.loads(json.dumps(got))))
    diff = [k for k in A if k not in B or (isinstance(A[k], (int, float)) and not isinstance(A[k], bool) and (B[k] is None or abs(A[k] - B[k]) > max(1e-3, abs(A[k]) * 1e-4))) or (not isinstance(A[k], (int, float)) and A[k] != B[k])]
    chk('every measurement matches the stored run', not diff, [(k, A[k], B.get(k)) for k in diff[:6]])
chk_errors(g); done(g)
