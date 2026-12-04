# SEGS counter: Segs raise both the counter and the Power Line; spending power (Barrier) lowers only the Power Line
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys,json

from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg
J={'width':9,'pieces':[{'t':'straight','len':600}],'objects':[{'type':'segchain','id':1,'s':8,'u':0,'length':150,'spacing':5,'big':False}]}
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); pg.wait_for_timeout(2500)
pg.evaluate("j=>__sbStart(j)",J); pg.wait_for_timeout(2000)
st=lambda: pg.evaluate("(function(){var d=__dbg();return {power:+d.segs.toFixed(1),counter:d.segTotal,shown:document.getElementById('segval').textContent}})()")
pg.keyboard.down('KeyW'); until(pg, '__dbg().z<-170', 30000); pg.keyboard.up('KeyW'); a=st(); chk('after a seg chain: the SEGS counter and the Power Line both gained', a['counter']>20 and a['shown']==str(a['counter']) and a['power']>0, a)
pg.keyboard.press('Digit2'); pg.wait_for_timeout(3000); b=st(); chk('Barrier on for 3 s: Power Line falls, SEGS counter does not', b['power']<a['power'] and b['counter']==a['counter'] and b['shown']==a['shown'], b)
chk_errors(g); done(g)
