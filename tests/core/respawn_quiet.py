# Respawn quiet: running out of hearts or time puts her back at the spawn with full hearts and no respawn message anywhere in the game
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
src = open(os.path.join(ROOT, 'poly-runner.html'), encoding='utf-8').read()
gone = [m for m in ("Time's up", 'Out of breath', 'Out of hearts', 'Back to the start!', 'Back to checkpoint ') if m in src]
chk('no respawn message text left in the game', not gone, gone)
g = Rig(w=320, h=240, draw=False); pg = g.pg
J = {'width': 9, 'pieces': [{'t': 'straight', 'len': 600}], 'objects': []}
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
pg.evaluate("j=>__sbStart(j)", J); ticks(pg, 0.5)
for name, hook in (('out of hearts', '__respawn()'), ('time up', '__resetLevel()')):
    pg.evaluate("__tp(0,-300)"); ticks(pg, 0.3)
    chk(name + ': she was carried down the path first', pg.evaluate("__dbg().z") < -250, round(pg.evaluate("__dbg().z"), 1))
    pg.evaluate(hook); ticks(pg, 0.3)
    d = pg.evaluate("(d=>({z: d.z, hp: d.hp, hintTxt: d.hintTxt}))(__dbg())")   # only the fields used (copying all of __dbg() takes about 30 s)
    chk(name + ': back at the start with full hearts', abs(d['z']) < 5 and d['hp'] == 3, (round(d['z'], 1), d['hp']))
    chk(name + ': no respawn message shown', 'Back to' not in (d['hintTxt'] or ''), d['hintTxt'])
chk_errors(g); done(g)
