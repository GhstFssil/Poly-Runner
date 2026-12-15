# Heart rows: the Health card shows four hearts to a row, so 12 hearts in a narrow window stay on screen
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=480, h=640, draw=False); pg = g.pg
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
ROWS = """n => { __cfgSet('stat.hearts', n); __setHp(n); var h = [].slice.call(document.querySelectorAll('#hearts svg')), r = {};
  h.forEach(function (s) { var y = Math.round(s.getBoundingClientRect().top); r[y] = (r[y] || 0) + 1; });
  var c = document.getElementById('hp').getBoundingClientRect();
  return { rows: Object.keys(r).sort(function (a, b) { return a - b; }).map(function (k) { return r[k]; }), on: c.left >= 0 && c.top >= 0 && c.right <= innerWidth && c.bottom <= innerHeight, box: [c.left, c.right, innerWidth] }; }"""
for n, rows in ((3, [3]), (4, [4]), (6, [4, 2]), (12, [4, 4, 4])):
    s = pg.evaluate(ROWS, n)
    chk('%d hearts: rows %s, all on screen' % (n, rows), s['rows'] == rows and s['on'], s)
pg.screenshot(path='/tmp/polyrun-work/shots/heart_rows.png')
chk_errors(g, 'GPU stall'); done(g)
