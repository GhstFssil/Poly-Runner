# Clear half heart: the Level Cleared count with 2.5 hearts left draws 2 whole hearts and a half, a short multiplier, and a score that never counts down
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
LAYOUT = {'width': 9, 'pieces': [{'t': 'straight', 'len': 300}], 'objects': [{'type': 'goal', 'id': 1, 'x': 0, 'z': -100, 'rot': 0, 'width': 16}]}
CROSS = """() => { var x0 = __dbg().x; __pos(x0, 0.5, -98); __sbTick(0.016); __pos(x0, 0.5, -102); __sbTick(0.016); return __dbg().cleared; }"""
# every 33 ms while the count plays: the score shown, and the hearts row (whole hearts, half hearts, multiplier text)
WATCH = """() => { window.__scLog = []; var id = setInterval(function () { var h = document.getElementById('sc-hearts'), s = document.getElementById('sc-score');
  window.__scLog.push([+String(s.textContent).replace(/,/g, '') || 0, h.querySelectorAll('svg').length, h.querySelectorAll('svg clipPath').length, (h.querySelector('i') || {}).textContent || '']);
  if (!document.getElementById('sc-go').hidden) clearInterval(id); }, 33); }"""
def run(hp):
    pg.evaluate("j=>__sbStart(j)", LAYOUT); ticks(pg, 0.3)
    pg.evaluate("v=>__setHp(v)", hp)
    chk('hp %s: she clears the goal' % hp, pg.evaluate(CROSS) is True)
    pg.evaluate(WATCH); pg.keyboard.down('Space')          # Space held speeds the count up: on to the hearts, then at its own pace through them, then fast again
    until(pg, "()=>!document.getElementById('sc-hrow').hidden", 15000); pg.keyboard.up('Space')
    until(pg, "()=>!document.getElementById('sc-srow').hidden", 25000); pg.keyboard.down('Space')
    ok = until(pg, "()=>!document.getElementById('sc-go').hidden", 15000); pg.keyboard.up('Space')
    chk('hp %s: the count finishes' % hp, ok)
    log = pg.evaluate("window.__scLog"); last = log[-1]
    down = [(a[0], b[0]) for a, b in zip(log, log[1:]) if b[0] < a[0]]
    chk('hp %s: the score never counts down' % hp, not down, down[:3])
    return last
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
r = run(2.5); print('hp 2.5 end (score, hearts, halves, multiplier):', r)
chk('hp 2.5: 3 hearts drawn, 1 of them a half', r[1] == 3 and r[2] == 1, r)
chk('hp 2.5: the multiplier is short (at most 2 decimals)', len(r[3]) <= 6, r[3])
pg.click('#sc-go'); until(pg, "()=>document.querySelector('#scr-pause.on')", 5000); pg.click('#bTitle')
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
r = run(3); print('hp 3 end:', r)
chk('hp 3: 3 whole hearts, x8', r[1] == 3 and r[2] == 0 and r[3] == '×8', r)
chk_errors(g); done(g)
