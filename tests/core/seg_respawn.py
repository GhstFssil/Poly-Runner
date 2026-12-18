# Seg respawn: losing all hearts far down the path and respawning at the start does not pick up the Segs on the line between the two spots
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=320, h=240, draw=False); pg = g.pg
J = {'width': 9, 'pieces': [{'t': 'straight', 'len': 600}], 'objects': [{'type': 'seg', 'id': i + 1, 'x': 0, 'z': -40 - 20 * i} for i in range(10)]}
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
pg.evaluate("j=>__sbStart(j)", J); ticks(pg, 1.0)
chk('ten Segs built, none collected at the start', len(pg.evaluate("__segs()")) == 10 and pg.evaluate("__dbg().segTotal") == 0, pg.evaluate("__dbg().segTotal"))
pg.evaluate("__tp(0,-500)"); ticks(pg, 0.3)                       # past every Seg (a teleport, not a run)
chk('none collected by the teleport', pg.evaluate("__dbg().segTotal") == 0, pg.evaluate("__dbg().segTotal"))
pg.evaluate("__pos(0,300,-500)")                                  # a fall that costs all her hearts: she respawns at the start
until(pg, "()=>__dbg().z>-100", 90000); ticks(pg, 0.3)
d = pg.evaluate("(d=>({z: d.z, hp: d.hp, segTotal: d.segTotal, segs: d.segs}))(__dbg())")   # only the fields used (copying all of __dbg() takes about 30 s)
chk('she respawned at the start with full hearts', abs(d['z']) < 5 and d['hp'] == 3, (round(d['z'], 1), d['hp']))
chk('the respawn picked up no Segs on the way back', d['segTotal'] == 0 and d['segs'] == 0, (d['segTotal'], d['segs']))
chk_errors(g); done(g)
