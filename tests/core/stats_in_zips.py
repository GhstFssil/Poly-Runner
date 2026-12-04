# Stats in Zips: an old saved grip (units/s2) still plays the same, the editor shows and saves stats in Zips, holds them to their limits, the fade toggles work, and the game takes them when the editor closes
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys,json

from rig import *
D="document.getElementById('rigHost').__rigdbg()"
def errs(g): return page_errors(g)[:6]
# 1. a browser with OLD saved stats (grip in units/s2 = 50) and nothing else
old={'stat.grip':50,'stat.top':90}
g=Rig(draw=False, storage={'runnerRig2':json.dumps(old)})
ph=g.ev("__phys()"); chk('1 an old saved grip of 50 units/s2 plays as 50 units/s2', ph['GRIP']==50 and ph['RUN_SPEED']==180, ph)
g.open(); g.ev(g.q('#statBox')+".open=true"); g.pg.wait_for_timeout(300)
chk('  and the editor shows it in Zips (25), with the old key gone', g.P('stat.gripZ')==25 and g.P('stat.grip') is None, g.P('stat.gripZ'))
rows=g.ev("(function(){var R=document.getElementById('rigHost').shadowRoot;return Array.prototype.map.call(R.querySelectorAll('#statRows .row'),function(r){var l=r.querySelector('label').textContent,u=r.querySelector('.unit'),n=r.querySelector('input.num'),s=r.querySelector('.seg');return l+' | '+(n?n.value+' '+(u?u.textContent:''):'')+(s?Array.prototype.map.call(s.querySelectorAll('button'),function(b){return b.textContent+(b.getAttribute('aria-pressed')==='true'?'*':'')}).join('/'):'')})})()")
chk('  stat rows in Zips', 'Top Speed | 90 Zips' in rows and 'Gravity | 20 Zips/s²' in rows and 'Sideways Grip (turning) | 25 Zips/s²' in rows, rows[:6])
# 2. change them
a=[g.typed('stat.grav',30),g.typed('stat.gripZ',12.5),g.typed('stat.grav',0),g.P('stat.grav'),g.typed('stat.gripZ',-3),g.P('stat.gripZ')]; chk('2 typed: gravity 30, grip 12.5; gravity 0 held to 1, grip -3 held to 0.5', a[0].startswith('30|') and a[1].startswith('12.5|') and a[3]==1 and a[5]==0.5, a)
g.typed('stat.grav',30); g.typed('stat.gripZ',12.5)
g.ev("(function(){var R=document.getElementById('rigHost').shadowRoot;var rows=R.querySelectorAll('#statRows .row');for(var i=0;i<rows.length;i++){var s=rows[i].querySelector('.seg');if(s){var l=rows[i].querySelector('label').textContent;var b=s.querySelector(/slopes/i.test(l)?'[data-v=\"1\"]':'[data-v=\"0\"]');b.click();}}})()"); g.pg.wait_for_timeout(300)
chk('  slope fade On, wall fade Off', g.P('stat.fadeSlope')==1 and g.P('stat.fadeWall')==0, (g.P('stat.fadeSlope'),g.P('stat.fadeWall')))
card=g.ev(g.q('#statLive')+".innerText").replace('\n',' | '); chk('  card: gravity 30, sideways grip 12.5 Zips/s²', 'GRAVITY | 30 | Zips/s²' in card and 'SIDEWAYS GRIP | 12.5 | Zips/s²' in card, card[:200])
g.ev(g.q('#moveBox')+".open=true"); g.pg.wait_for_timeout(500)
mv=g.ev(g.q('#moveBox')+".innerText")
import re
chk('  movement text uses the new stats', 'Gravity is 30 Zips/s²' in mv and 'Her grip (12.5 Zips/s²)' in mv and 'is off' in mv[mv.find('On a wall'):][:200])

# the across-a-slope table
chk('  the across-a-slope and wall-running tables are there', 'SLOPES: RUNNING STRAIGHT ACROSS' in mv and 'WALL RUNNING' in mv)

saved=json.loads(g.ev("localStorage.getItem('runnerRig2')")); chk('  saved: Zips keys, old key gone', saved.get('stat.grip') is None and saved.get('stat.gripZ')==12.5 and saved.get('stat.grav')==30 and saved.get('stat.fadeSlope')==1 and saved.get('stat.fadeWall')==0, {k:saved.get(k) for k in ('stat.grip','stat.gripZ','stat.grav','stat.fadeSlope','stat.fadeWall')})
# 3. close the editor: the game takes them
g.click('#rigClose',800)

p=g.ev("__phys()"); chk('3 closing the editor: the game takes them (x2 in units)', p['GRAV']==60 and p['GRIP']==25 and p['SLOPE_FADE']==1 and p['WALL_FADE']==0, p)
# 4. reset stats
chk('no page errors', not errs(g), errs(g))
done(g)
