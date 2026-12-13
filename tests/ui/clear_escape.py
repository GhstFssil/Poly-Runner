# Clear escape: on a second Level Cleared in one session, Escape during the headline neither skips the score count nor opens the pause menu (the first clear's finished count must not carry over)
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
LAYOUT = {'width': 9, 'pieces': [{'t': 'straight', 'len': 300}], 'objects': [{'type': 'goal', 'id': 1, 'x': 0, 'z': -100, 'rot': 0, 'width': 16}]}
CROSS = """() => { var x0 = __dbg().x; __pos(x0, 0.5, -98); __sbTick(0.016); __pos(x0, 0.5, -102); __sbTick(0.016); return __dbg().cleared; }"""
def start():
    pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
    pg.evaluate("j=>__sbStart(j)", LAYOUT); ticks(pg, 0.3)
start()
chk('first clear: she clears the goal', pg.evaluate(CROSS) is True)
pg.keyboard.press('Enter'); pg.keyboard.press('Enter')                      # Enter: no wait on the headline, then the count finishes at once
chk('first clear: the count finishes', until(pg, "()=>!document.getElementById('sc-go').hidden", 15000))
pg.evaluate("()=>document.getElementById('sc-go').click()"); until(pg, "()=>document.querySelector('#scr-pause.on')", 5000)
pg.evaluate("()=>document.getElementById('bTitle').click()"); until(pg, "()=>document.querySelector('#scr-main.on')", 5000)
start()
chk('second clear: she clears the goal', pg.evaluate(CROSS) is True)
pg.keyboard.press('Escape')                                                 # during the headline, before the count starts
s = pg.evaluate("()=>[document.getElementById('clear').hidden, document.getElementById('start').hidden, !!document.querySelector('#scr-pause.on')]")
chk('second clear: Escape in the headline keeps the Level Cleared screen up, no pause menu', s == [False, True, False], s)
chk('second clear: the count still runs', until(pg, "()=>!document.getElementById('scorebox').hidden&&document.getElementById('sc-go').hidden", 5000))
chk_errors(g); done(g)
