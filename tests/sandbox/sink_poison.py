# The Sink: on Oceana Crags' 'level2' ground, standing in it costs a heart a second until she is sent back; the rock outside it does not hurt
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=320, h=200, draw=False); pg = g.pg
L = {'version': 2, 'width': 9, 'terrain': 'level2', 'pieces': [{'len': 200}], 'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0}]}
pg.evaluate("j=>__sbStart(j)", L); ticks(pg, 1.2)
PUT = "a=>{__put(a[0],__gH(a[0],a[1]),a[1]);__st({speed:0,vy:0})}"
# outside the Sink, on low rock among the crags
pg.evaluate(PUT, [1200, -300]); ticks(pg, 2.5)
hp = pg.evaluate("__dbg().hp"); chk('on the rock outside it: all three hearts after 2.5 s', hp == 3, hp)
# in the middle of the Sink: note the game time of every change in her hearts until she is sent back with three again
# (she is put there in the same step that starts the watch: the first heart goes on the very next frame)
r = pg.evaluate("""()=>new Promise(function(res){var out=[],last=__dbg().hp,t0=window.__simT;__put(1672,__gH(1672,-1000),-1000);__st({speed:0,vy:0});
  (function f(){var h=__dbg().hp,t=window.__simT;if(h!==last){out.push([+t.toFixed(2),h]);last=h;}if((out.length&&h===3)||t-t0>8)return res(out);requestAnimationFrame(f)})()})""")
chk('standing in it: hearts go 2, 1, then she is sent back with 3', [h for t, h in r] == [2, 1, 3], r)
gaps = [round(r[i + 1][0] - r[i][0], 2) for i in range(len(r) - 1)]
chk('one heart a second', len(gaps) == 2 and all(0.8 <= x <= 1.25 for x in gaps), gaps)
s = pg.evaluate("__state()"); chk('sent back to the start', abs(s['x']) < 5 and abs(s['z'] + 10) < 5, (s['x'], s['z']))
chk_errors(g); done(g)
