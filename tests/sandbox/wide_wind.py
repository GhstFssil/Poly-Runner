# Wide wind: winds wider than 60 are filed in a grid of their own; a 600-wide wind and a 40-wide one both blow where they lie (the stronger wins where they overlap, nothing past either's edge), and a lookup in the narrow one no longer pays for the wide one
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=320, h=200, draw=False); pg = g.pg
W = lambda i, x, z, w, s, rot: {'type': 'wind', 'id': i, 'x': x, 'z': z, 'rot': rot, 'bend': 0, 'length': 300, 'width': w, 'height': 20, 'strength': s, 'topSpeed': 15}
LEVEL = {'version': 2, 'width': 9, 'terrain': 'grass', 'pieces': [{'len': 800}], 'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0},
         W(2, 400, 0, 600, 10, 0), W(3, 0, 0, 40, 10, 0), W(4, 400, 0, 40, 30, 90)]}
pg.evaluate("j=>__sbStart(j)", LEVEL); ticks(pg, 1.2)
X = pg.evaluate("__L3X()")
def wind(x, z, up=1): return pg.evaluate("a=>__wind(a[0],__gH(a[0],a[1])+a[2],a[1])", [X + x, z, up])
w = wind(0, -150); chk('in the narrow wind only: it blows -z at its Strength', w and w['dz'] < -0.99 and abs(w['acc'] - 20) < 1e-6, w)
w = wind(650, -150); chk('in the wide wind, 250 from its middle line: it blows -z', w and w['dz'] < -0.99 and abs(w['acc'] - 20) < 1e-6, w)
w = wind(400, -10); chk('where the stronger narrow wind crosses the wide one: the stronger blows (+x)', w and w['dx'] > 0.99 and abs(w['acc'] - 60) < 1e-6, w)
chk('just past the wide wind\'s side edge: no wind', wind(705, -150) is None)
chk('just past the wide wind\'s far end: no wind', wind(650, -306) is None)
chk('above its height: no wind', wind(650, -150, 25) is None)
chk('between the two (x 60): no wind', wind(60, -150) is None)
us = pg.evaluate("a=>{var X=a[0],y=__gH(X,-150)+1,t=performance.now();for(var k=0;k<20000;k++)__wind(X+(k%30)-15,y,-150+(k%37)-18);return (performance.now()-t)/20}", [X])
chk('a lookup in the narrow wind takes under 20 microseconds with a 600-wide wind in the layout (about 45 when it searched as far as the widest)', us < 20, round(us, 2))
chk_errors(g)
done(g)
