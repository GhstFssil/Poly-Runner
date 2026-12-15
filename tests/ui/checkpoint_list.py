# Checkpoint list: the pause menu's Checkpoints screen lists only the checkpoints reached this run; Developer Tools' list keeps them all
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
J = {'width': 9, 'pieces': [{'t': 'straight', 'len': 400}], 'objects': [
    {'type': 'checkpoint', 'id': 1, 'x': 0, 'z': -100, 'rot': 0, 'width': 16}, {'type': 'checkpoint', 'id': 2, 'x': 0, 'z': -200, 'rot': 0, 'width': 16}]}
C = lambda q: pg.evaluate("q=>document.querySelector(q).click()", q)
LIST = lambda i: pg.evaluate("i=>[].map.call(document.getElementById(i).children, e=>e.textContent)", i)
C('#bDevT'); C('#dtBlank'); C('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
pg.evaluate("j=>__sbStart(j)", J); ticks(pg, 0.3)
C('#bCps'); a = LIST('cpDyn'); chk('none reached: no buttons', a == ['No checkpoints reached yet.'], a)
pg.evaluate("()=>{ var x = __dbg().x; __pos(x, 0.5, -98); __sbTick(0.016); __pos(x, 0.5, -102); __sbTick(0.016); }")
C('#bCps'); b = LIST('cpDyn'); chk('the first one reached: just that one', b == ['Start From Checkpoint 1'], b)
pg.keyboard.press('Escape'); frames(pg)
C('#bDev'); c = LIST('dvDyn'); chk('Developer Tools lists them all', c == ['Start From Checkpoint 1', 'Start From Checkpoint 2'], c)
chk_errors(g); done(g)
