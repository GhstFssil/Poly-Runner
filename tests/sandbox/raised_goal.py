# Raised goal: a banner goal set at a true Y (yAbs) high above the ground clears the level when she runs through it up there, where it is drawn
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=320, h=240, draw=False); pg = g.pg
def layout(ya):
    o = {'type': 'goal', 'id': 1, 'x': 0, 'z': -100, 'rot': 0, 'width': 16}
    if ya is not None: o['yAbs'] = ya
    return {'width': 9, 'pieces': [{'t': 'straight', 'len': 300}], 'objects': [o]}
# one call: stand just south of the goal at height y, tick, step just north of it, tick; did the level clear?
CROSS = """y => { var x0 = __dbg().x; __pos(x0, y, -98); __sbTick(0.016); __pos(x0, y, -102); __sbTick(0.016); return __dbg().cleared; }"""
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
pg.evaluate("j=>__sbStart(j)", layout(None)); ticks(pg, 0.3)
chk('a ground goal clears when she runs through it on the ground', pg.evaluate(CROSS, 0.5) is True)
pg.evaluate("j=>__sbStart(j)", layout(40)); ticks(pg, 0.3)
d = pg.evaluate("(d=>({playing: d.playing, cleared: d.cleared}))(__dbg())")   # only the fields used: copying all of __dbg() (it holds SB) takes about 30 s
chk('the raised goal layout is playing and not yet cleared', d['playing'] and not d['cleared'], [d['playing'], d['cleared']])
chk('running under a goal at true Y 40 does not clear it', pg.evaluate(CROSS, 0.5) is False)
chk('a goal at true Y 40 clears when she runs through it at 40.5', pg.evaluate(CROSS, 40.5) is True)
cp = layout(None); cp['objects'] = [{'type': 'checkpoint', 'id': 2, 'x': 0, 'z': -100, 'rot': 0, 'width': 16, 'yAbs': 40}]
pg.evaluate("j=>__sbStart(j)", cp); ticks(pg, 0.3)
LIT = "y => { var x0 = __dbg().x; __pos(x0, y, -98); __sbTick(0.016); __pos(x0, y, -102); __sbTick(0.016); return __dbg().SB.cps[0].lit; }"
chk('running under a checkpoint at true Y 40 does not reach it', pg.evaluate(LIT, 0.5) is False)
chk('running through it at 40.5 does', pg.evaluate(LIT, 40.5) is True)
chk_errors(g); done(g)
