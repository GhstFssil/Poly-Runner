# Mud ramp: going up it below 30 Zips with no keys she cannot grip: she is dragged to a stop, turned round to face downhill and slid back down
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
import math
L = {'version': 2, 'width': 9, 'terrain': 'grass', 'pieces': [{'len': 800}], 'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0},
     {'type': 'hill', 'id': 2, 'x': 200, 'z': -200, 'radius': 60, 'height': 25},
     {'type': 'mud', 'id': 3, 'x': 230, 'z': -180, 'rot': 0, 'length': 60, 'width': 60}]}   # mud over the hill's east side
g = Rig(w=480, h=320, draw=False); pg = g.pg
pg.evaluate("j=>__sbStart(j)", L); ticks(pg, 1.2)
pg.evaluate("document.getElementById('dvinvBtn').click()")
X = pg.evaluate("__L3X()")
# from the hill's east side, uphill to the west (heading pi/2) at 5 Zips, no keys
pg.evaluate("a=>{__put(a[0],__gH(a[0],-200)+0.05,-200);__setHd(Math.PI/2);__yaw(Math.PI/2);__spd(10)}", [X + 240])
start = pg.evaluate("__state()")
stop = until(pg, "()=>__state().speed<2", 5000)
chk('she cannot grip: she is dragged to a stop (below 1 Zip)', stop, round(pg.evaluate("__state().speed") / 2, 2))
back = until(pg, "a=>{var s=__state();return s.x>a[0]+3&&s.y<a[1]-2&&s.speed>6}", 8000, [start['x'], start['y']])
s = pg.evaluate("__state()")
chk('turned round and slid back down: east of where she started, lower, over 3 Zips', back, (round(s['x'] - start['x'], 1), round(s['y'] - start['y'], 1), round(s['speed'] / 2, 1)))
chk('heading downhill, away from the way she was going up', -math.sin(s['heading']) > 0, round(s['heading'], 2))
chk_errors(g); done(g)
