# Tip stamps: Lingers For (JSON linger, seconds, default 6) survives the Path Editor's load/export and sets how long the tip shows in the game
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import sys, os, json
from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
def L(lin):
    t={'type':'tip','id':1,'x':0,'z':100,'shape':'circle','radius':30,'text':'Hello tip'}
    if lin: t['linger']=lin
    return {'width':9,'pieces':[{'t':'straight','len':400}],'objects':[t]}
pg.click('#bDevT'); pg.click('#dtPath'); pg.wait_for_timeout(2000)
out=pg.evaluate("j=>{var h=document.getElementById('peHost');h.__pe.load(j);return JSON.parse(h.__pe.json()).objects[0];}",L(2.5))
chk('editor keeps linger', out.get('linger')==2.5, out)
out=pg.evaluate("j=>{var h=document.getElementById('peHost');h.__pe.load(j);return JSON.parse(h.__pe.json()).objects[0];}",L(None))
chk('default (6) is not written', 'linger' not in out, out)
pg.reload(); pg.wait_for_timeout(1500)
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); pg.wait_for_timeout(2500)
def run(lin):
    pg.evaluate("j=>__sbStart(j)",L(lin)); pg.wait_for_timeout(1200)
    y=pg.evaluate("([x,z])=>__gH(x,z)",[0,100]); pg.evaluate("([x,y,z])=>__put(x,y,z)",[0,y,100]); pg.wait_for_timeout(700)
    a=pg.evaluate("!document.getElementById('hint').hidden")
    pg.evaluate("([x,y,z])=>__put(x,y,z)",[0,pg.evaluate("([x,z])=>__gH(x,z)",[0,300]),300]); pg.wait_for_timeout(3300)
    return a, pg.evaluate("!document.getElementById('hint').hidden")
a,b=run(1.5); chk('linger 1.5: shows, then gone by 4 s', a and not b, (a,b))
a,b=run(None); chk('default: still showing at 4 s', a and b, (a,b))
print('ALL PASS' if ok else 'SOME FAILED')
g.close()
