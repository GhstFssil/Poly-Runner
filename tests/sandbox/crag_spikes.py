# Crag spikes: Oceana Crags' 'level2' ground is the rock shelf (35) plus tall spikes, never dropping below the shelf inside the range
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=320, h=200, draw=False); pg = g.pg
L = {'version': 2, 'width': 9, 'terrain': 'level2', 'pieces': [{'len': 200}], 'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0}]}
pg.evaluate("j=>__sbStart(j)", L); ticks(pg, 1.2)
# Three 200 x 200 boxes well inside the range, sampled every 8. __c2(x, z)[3] is the spike height at a world x; this ground is at world x = 30000 + x.
# The shelf's own roughness is at most 3 either way; a few points differ more where the range eases down.
F = """b=>{var n=0,near=0,hi=0,max=0,low=1e9;for(var x=b[0];x<b[0]+200;x+=8)for(var z=b[1];z<b[1]+200;z+=8){var h=__gH(x,z),sp=__c2(30000+x,z)[3];n++;
  if(Math.abs(h-35-sp)<=3.001)near++;if(h>100)hi++;if(h>max)max=h;if(h<low)low=h;}return [n,near,hi,+max.toFixed(1),+low.toFixed(1)]}"""
for box in ([1000, 200], [1400, 0], [1600, 200]):
    n, near, hi, mx, low = pg.evaluate(F, box)
    chk('at %s: the ground is the shelf plus the spikes at nearly every point' % box, near >= 0.95 * n, (near, n))
    chk('at %s: spikes rise past 200, many points over 100' % box, mx > 200 and hi > 50, (mx, hi))
    chk('at %s: never below the shelf (less its roughness)' % box, low >= 32, low)
chk_errors(g); done(g)
