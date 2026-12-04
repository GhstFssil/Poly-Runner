# Dev Mode's Invulnerable: no harm from toxic ground or a long fall while on; both still hurt with it off
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import sys, os
from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
J={'width':9,'pieces':[{'t':'straight','len':600}],'objects':[{'type':'patch','id':1,'x':40,'z':200,'shape':'rect','width':60,'length':60,'ground':'toxic','edge':'hard'}]}
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); pg.wait_for_timeout(2500)
pg.evaluate("j=>__sbStart(j)",J); pg.wait_for_timeout(1500)
hp=lambda: pg.evaluate("__dbg().hp")
def tox():
    y=pg.evaluate("([x,z])=>__gH(x,z)",[40,200]); pg.evaluate("([x,y,z])=>__put(x,y,z)",[40,y,200]); pg.wait_for_timeout(1300)
def fall():
    y=pg.evaluate("([x,z])=>__gH(x,z)",[0,400]); pg.evaluate("([x,y,z])=>__put(x,y,z)",[0,y+60,400]); pg.wait_for_timeout(9000)
pg.evaluate("document.getElementById('dvinvBtn').click()")
h0=hp(); tox(); chk('invulnerable: toxic ground does nothing', hp()==h0, (h0,hp()))
h0=hp(); fall(); chk('invulnerable: a long fall does nothing', hp()==h0, (h0,hp()))
pg.evaluate("document.getElementById('dvinvBtn').click()")
h0=hp(); tox(); chk('off: toxic ground hurts', hp()<h0, (h0,hp()))
pg.evaluate("j=>__sbStart(j)",J); pg.wait_for_timeout(1500)
h0=hp(); fall(); chk('off: a long fall hurts', hp()<h0, (h0,hp()))
print('ALL PASS' if ok else 'SOME FAILED')
g.close()
