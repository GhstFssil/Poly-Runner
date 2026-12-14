# Wind foot: a wind under a moving platform takes its bottom from the ground, not from where the platform was; on a still platform it starts at its top
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=320, h=200, draw=False); pg = g.pg
def wind_obj(i, x): return {'type': 'wind', 'id': i, 'x': x, 'z': 0, 'rot': 0, 'bend': 0, 'length': 60, 'width': 20, 'height': 12, 'strength': 10, 'topSpeed': 15}
def platform(i, x, move): return {'type': 'platform', 'id': i, 'x': x, 'z': 0, 'rot': 0, 'bend': 0, 'length': 60, 'width': 30, 'height': 20, 'thickness': 1, 'move': move, 'travel': 1, 'period': 60}
L = {'version': 2, 'width': 9, 'terrain': 'grass', 'pieces': [{'len': 800}], 'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0},
     platform(2, 60, 'vertical'), wind_obj(3, 60), platform(4, -120, 'none'), wind_obj(5, -120)]}
pg.evaluate("j=>__sbStart(j)", L); ticks(pg, 0.5)
X = pg.evaluate("__L3X()")
def wind(x, up): return pg.evaluate("a=>__wind(a[0],__gH(X0+200,-30)+a[1],-30)".replace('X0', str(X)), [x, up]) is not None
chk('under a moving platform: the wind blows at ground level', wind(X + 60, 1))
chk('under a moving platform: nothing above the wind\'s 12 units of height', not wind(X + 60, 18))
chk('on a still platform: the wind starts at its top (20 up)', wind(X - 120, 22))
chk('on a still platform: none at ground level', not wind(X - 120, 1))
chk_errors(g); done(g)
