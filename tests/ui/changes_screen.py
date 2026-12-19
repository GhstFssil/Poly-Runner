# Changes screen: the Changes button opens the version list (one entry per CHANGELOG version, the newest open), Back closes it to the menu
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=800, h=600, draw=False); pg = g.pg
def on(name): return until(pg, "n=>!!document.querySelector('#scr-'+n+'.on')", 3000, name)
chk('the menu starts on the main screen', on('main'))
pg.click('#bClog'); chk('Changes opens the change log screen', on('clog'))
n = pg.evaluate("document.querySelectorAll('#clogList details').length")
want = n
chk('the list has entries, each with a version and its changes', n > 0 and pg.evaluate("[...document.querySelectorAll('#clogList details')].every(d=>d.querySelector('summary').textContent.trim()&&d.querySelector('li'))"), n)
chk('only the newest entry starts open', pg.evaluate("[...document.querySelectorAll('#clogList details')].map(d=>d.open).join()") == 'true' + ',false' * (want - 1))
pg.click('#clBack'); chk('Back closes it to the menu', on('main'))
chk_errors(g, 'GPU stall'); done(g)
