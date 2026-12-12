# Spawn effect: a respawn lights her up for about a second (1.0 s), red for Molly and blue for Comet, then it ends
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
LEVEL = {'version': 2, 'width': 9, 'terrain': 'grass', 'pieces': [{'len': 3000}], 'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0}]}
pg.evaluate("j=>__sbStart(j)", LEVEL); ticks(pg, 1.5)
RED, BLUE = 0xff2a22, 0x2a7dff
def watch(who, col):   # respawn, then [colour, effect clock] at once, after 0.5 s and after 1.2 s of game time
    pg.evaluate("__respawn()"); a = pg.evaluate("__spawnCol()")
    ticks(pg, 0.5); b = pg.evaluate("__spawnCol()")
    ticks(pg, 0.7); c = pg.evaluate("__spawnCol()")
    chk('%s: the effect starts on respawn, coloured #%06x' % (who, col), a[0] == col and 0 <= a[1] < 0.2, ['#%06x' % a[0], a[1]])
    chk('%s: still on half a second in' % who, b[1] >= 0.4, b)
    chk('%s: over by 1.2 s (clock back to -1)' % who, c[1] == -1, c)
watch('Molly', RED)
pg.evaluate("__setChar('comet')"); until(pg, "()=>__comet().char==='comet'", 10000); ticks(pg, 1.5)
watch('Comet', BLUE)
chk_errors(g); done(g)
