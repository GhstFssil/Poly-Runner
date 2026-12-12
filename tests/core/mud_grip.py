# Mud grip: on the mud ramp, slower than Mud Grip Speed (a built-in dial, 30 Zips) she cannot grip and the mud brakes her; the Uphill Floor stat no longer sets it
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
L = {'version': 2, 'width': 9, 'terrain': 'grass', 'pieces': [{'len': 800}], 'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0},
     {'type': 'hill', 'id': 2, 'x': 200, 'z': -200, 'radius': 60, 'height': 25},
     {'type': 'mud', 'id': 3, 'x': 230, 'z': -180, 'rot': 0, 'length': 60, 'width': 60}]}   # mud over the hill's east side
g = Rig(w=480, h=320, draw=False); pg = g.pg
pg.evaluate("j=>__sbStart(j)", L); ticks(pg, 1.2)
pg.evaluate("document.getElementById('dvinvBtn').click()")
row = pg.evaluate("()=>{var r=__physDials.rows.find(r=>r.k==='phys.mudGrip');return r?{built:!!r.set,d:r.d,v:r.v()}:null}")
chk('Mud Grip Speed is a built-in dial, 30 Zips', row and row['built'] and row['d'] == 30 and row['v'] == 30, row)
X0 = 245
LOW = "s=>new Promise(function(res){var lo=1e9,t0=window.__simT||0;(function f(){lo=Math.min(lo,Math.abs(__spd()));if((window.__simT||0)-t0>=s)return res(lo/2);requestAnimationFrame(f)})()})"
def climb(zips):   # from the hill's east side, uphill to the west (heading pi/2), W held for 1.2 s of game time: her lowest speed (Zips)
    pg.evaluate("a=>{__put(a[0],__gH(a[0],-215)+0.05,-215);__setHd(Math.PI/2);__yaw(Math.PI/2);__spd(a[1]*2)}", [X + X0, zips])
    pg.keyboard.down('KeyW'); lo = pg.evaluate(LOW, 1.2); pg.keyboard.up('KeyW'); ticks(pg, 0.5); return round(lo, 1)
X = pg.evaluate("__L3X()")
v = climb(20); chk('20 Zips up the mud ramp (Mud Grip Speed 30): she cannot grip: the mud brakes her (below 17 Zips within 1.2 s)', v < 17, v)
pg.evaluate("__physDials.set('phys.mudGrip',10)")
v = climb(20); chk('Mud Grip Speed 10: at 20 Zips she grips and climbs on (never below 18.5 Zips)', v > 18.5, v)
pg.evaluate("()=>{__physDials.reset();__cfgSet('stat.minUp',0)}")
v = climb(20); chk('Uphill Floor 0 does not change the mud ramp: at 20 Zips the mud still brakes her (below 17 Zips)', v < 17, v)
pg.evaluate("__cfgSet('stat.minUp',30)")
chk_errors(g); done(g)
