# Scoring: the Level Cleared score is 100 points per tenth of a second left, doubled for each heart, plus 1 per Seg, shown in thousands commas
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
LAYOUT = {'width': 9, 'pieces': [{'t': 'straight', 'len': 300}], 'objects': [{'type': 'goal', 'id': 1, 'x': 0, 'z': -100, 'rot': 0, 'width': 16}]}
CROSS = """() => { var x0 = __dbg().x; __pos(x0, 0.5, -98); __sbTick(0.016); __pos(x0, 0.5, -102); __sbTick(0.016); return __dbg().cleared; }"""
def run(hp):
    pg.evaluate("j=>__sbStart(j)", LAYOUT); ticks(pg, 0.3)
    pg.evaluate("v=>__setHp(v)", hp)
    chk('hp %s: she clears the goal' % hp, pg.evaluate(CROSS) is True)
    pg.keyboard.down('Space')                              # Space held speeds the count up
    ok = until(pg, "()=>!document.getElementById('sc-go').hidden", 40000); pg.keyboard.up('Space')
    chk('hp %s: the count finishes' % hp, ok)
    segs = int(pg.evaluate("document.getElementById('sc-segs').textContent")); n = int(pg.evaluate("document.getElementById('sc-score').textContent").replace(',', '')) - segs
    unit = 100 * 2 ** hp; tenths = n // unit              # the clock was started a moment before the clear, so a little under the full 3000 tenths is left
    chk('hp %s: the score is a whole number of tenths x 100 x 2^%d, plus %d Segs' % (hp, hp, segs), n % unit == 0 and 2900 <= tenths <= 3000, (n, tenths))
    return tenths
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
a = run(3); pg.click('#sc-go'); until(pg, "()=>document.querySelector('#scr-pause.on')", 5000); pg.click('#bTitle')
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
b = run(1)
chk('each heart doubles it: the same clear at 3 and at 1 hearts both read about the full clock', abs(a - b) <= 100, (a, b))
chk_errors(g); done(g)
