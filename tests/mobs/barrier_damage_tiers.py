# Barrier Damage Tiers: the Barrier's speed sets the hearts it takes off a Big Minion (tiers from settings saved by the Rig Editor)
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys,json

from rig import *
g=Rig(w=480,h=320,draw=False,storage={'runnerRig2':json.dumps({'mn.big.k2':40,'mn.big.k3':80,'mn.big.hearts':5,'mn.min.top':14})}); pg=g.pg
J={'width':9,'pieces':[{'t':'straight','len':400}],'objects':[{'type':'bigminion','id':2,'x':0,'z':-100,'idle':True}]}
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); pg.wait_for_timeout(2000)
def hit(zips):
    pg.evaluate("j=>__sbStart(j)",J); pg.wait_for_timeout(1200)
    b=[e for e in pg.evaluate("__ens()") if e['act'] and e['sbp'] and e['big']][0]
    if not pg.evaluate("__ball()"): pg.evaluate("document.getElementById('dvpower').click()"); pg.keyboard.press('Digit2'); pg.wait_for_timeout(200)
    pg.evaluate("([x,y,z])=>{__put(x,y,z)}",[b['x'],b['fy'],b['z']+9]); pg.wait_for_timeout(150)
    pg.evaluate("__spd(%f)"%(zips*2)); pg.wait_for_timeout(400)
    q=[e for e in pg.evaluate("__ens()") if e['i']==b['i']][0]; return 5-q['hearts']
chk('saved mob settings reach the game: big minion 5 hearts', [e for e in pg.evaluate("__ens()") if e['big']][0]['hearts']==5)
for z,want in ((10,0),(25,1),(50,2),(70,2),(85,3)): d=hit(z); chk('Barrier into a Big Minion at %d Zips: %d heart(s) (none at 10, tiers at 40 and 80)'%(z,want), d==want, d)
chk_errors(g); done(g)
