# Wind: standing in it she is pushed the way it blows, never past its Top Speed; outside it nothing; its streaks show near her and not far off; On a Cycle it rests (no push, no streaks) and blows again
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=320, h=200, draw=False); pg = g.pg
LEVEL = {'version': 2, 'width': 9, 'terrain': 'grass', 'pieces': [{'len': 800}], 'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0},
         {'type': 'wind', 'id': 3, 'x': 60, 'z': 0, 'rot': 0, 'bend': 0, 'length': 300, 'width': 40, 'height': 20, 'strength': 10, 'topSpeed': 15},
         {'type': 'wind', 'id': 4, 'x': -200, 'z': 0, 'rot': 0, 'bend': 0, 'length': 300, 'width': 40, 'height': 20, 'strength': 10, 'topSpeed': 15, 'blows': 'cycle', 'onTime': 1, 'offTime': 2, 'phase': 0}]}
pg.evaluate("j=>__sbStart(j)", LEVEL); ticks(pg, 1.2)
pg.evaluate("document.getElementById('dvinvBtn').click()")
X = pg.evaluate("__L3X()")
def put(x, z): pg.evaluate("a=>{__put(a[0],__gH(a[0],a[1]),a[1]);__st({speed:0,vy:0})}", [x, z])
def wind(x, z): return pg.evaluate("a=>__wind(a[0],__gH(a[0],a[1])+1,a[1])", [x, z])
def st(): return pg.evaluate("__state()")
w = wind(X + 60, 0)
chk('in the wind: it blows -z at its Strength (20 u/s^2 = 10 Zips/s) up to its Top Speed (30 u/s = 15 Zips)', w and w['dz'] < -0.99 and abs(w['acc'] - 20) < 1e-6 and abs(w['top'] - 30) < 1e-6, w)
chk('beside it: no wind', wind(X + 150, 0) is None)
# standing in it, no keys: pushed along -z, her speed never past its Top Speed
put(X + 60, -20); ticks(pg, 0.3); z0 = st()['z']   # the strip runs from z 0 to -300
top = 0
for i in range(20):
    ticks(pg, 0.25); s = st(); top = max(top, s['speed'])
    if s['z'] < -270: break
chk('standing in it: pushed the way it blows (%.1f units)' % (z0 - s['z']), z0 - s['z'] > 30)
chk('her speed builds (%.1f Zips at most) but never past its Top Speed of 15 Zips' % (top / 2), top > 20 and top <= 30 + 0.5)
# outside it: still
put(X + 150, 0); ticks(pg, 1); s = st()
chk('outside it: no push (%.2f Zips)' % (s['speed'] / 2), s['speed'] < 0.2)
# streaks: near a wind they show, far from every wind none
put(X + 60, 0); ok = until(pg, "()=>__windFx()>5", 5000)
chk('next to her: streaks show (%s)' % pg.evaluate("__windFx()"), ok)
put(X + 300, 0); ok = until(pg, "()=>__windFx()===0", 5000)
chk('far from every wind: no streaks', ok, pg.evaluate("__windFx()"))
# On a Cycle (1 s on, 2 s off), at -200, out of streak reach of the steady wind: resting, no push and no streaks; then it blows again
C = [X - 200, 0]; ON = "a=>!!__wind(a[0],__gH(a[0],a[1])+1,a[1])"
put(*C); ok = until(pg, "a=>!__wind(a[0],__gH(a[0],a[1])+1,a[1])", 5000, C)
# (all in the page: if it starts blowing again before 20 resting frames, wait for its next rest, put her back and count afresh)
r = pg.evaluate("a=>new Promise(function(res){var n=0,mx=0,fx=-1,fresh=true;(function f(){if(!__wind(a[0],__gH(a[0],a[1])+1,a[1])){if(fresh){__put(a[0],__gH(a[0],a[1]),a[1]);__st({speed:0,vy:0});fresh=false;}else{mx=Math.max(mx,__state().speed);if(n++>=20)fx=__windFx();}}else{n=0;mx=0;fx=-1;fresh=true;}if(n>=20&&fx>=0)return res([mx,fx,n]);requestAnimationFrame(f)})()})", C)
chk('On a Cycle, resting: no push (%.2f Zips at most) and no streaks (%s)' % (r[0] / 2, r[1]), ok and r[0] < 0.2 and r[1] == 0, r)
ok = until(pg, ON, 5000, C)
chk('  then it blows again, and pushes her', ok and until(pg, "()=>__state().speed>2", 3000))
chk_errors(g)
done(g)
