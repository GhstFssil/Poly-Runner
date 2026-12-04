# Spawners: Spawns (JSON mob: minion / bigminion / gazer, default minion) survives the Path Editor and the game spawns that kind; a spawner never reuses a placed mob
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import sys, os
from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
S=lambda i,x,mob: dict({'type':'spawner','id':i,'x':x,'z':200,'radius':30,'every':0.5,'max':3}, **({'mob':mob} if mob else {}))
J={'width':9,'pieces':[{'t':'straight','len':600}],'objects':[S(1,-120,'bigminion'),S(2,0,'gazer'),S(3,120,None),{'type':'bigminion','id':4,'x':300,'z':500}]}
pg.click('#bDevT'); pg.click('#dtPath'); pg.wait_for_timeout(2000)
out=pg.evaluate("j=>{var h=document.getElementById('peHost');h.__pe.load(j);return JSON.parse(h.__pe.json()).objects.map(function(o){return o.mob||null;});}",J)
chk('editor keeps Spawns', out[:3]==['bigminion','gazer',None], out)
pg.reload(); pg.wait_for_timeout(1500)
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); pg.wait_for_timeout(2500)
pg.evaluate("j=>__sbStart(j)",J); pg.wait_for_timeout(1000)
pg.evaluate("document.getElementById('dvinvBtn').click()")
y=pg.evaluate("([x,z])=>__gH(x,z)",[0,120]); pg.evaluate("([x,y,z])=>__put(x,y,z)",[0,y,120]); pg.wait_for_timeout(6000)
r=pg.evaluate("""()=>{var c={big:0,gz:0,min:0,placed:0};__mobs().forEach(function(e){if(!e.sbp||!e.act||e.dead)return;if(!e.sbOwner){if(e.big)c.placed++;return;}var x=e.hx;if(e.big){c.big++;if(x>-160&&x<-80)c.bigok=(c.bigok||0)+1;}else if(e.gz){c.gz++;if(x>-40&&x<40)c.gzok=(c.gzok||0)+1;}else{c.min++;if(x>80&&x<160)c.minok=(c.minok||0)+1;}});return c;}""")
print(r)
chk('Big Minion spawner made Big Minions only', r['big']>=1 and r.get('bigok',0)==r['big'])
chk('Roost Gazer spawner made Roost Gazers only', r['gz']>=1 and r.get('gzok',0)==r['gz'])
chk('default spawner still makes minions', r['min']>=1 and r.get('minok',0)==r['min'])
chk('at most 3 each', max(r['big'],r['gz'],r['min'])<=3)
chk('the placed Big Minion is untouched', r['placed']==1)
print('ALL PASS' if ok else 'SOME FAILED')
g.close()
