# Comet: holding space from a Hover jump, Fly starts only at the top of the jump (upward speed below FLY_APEX, 0.5 u/s), then holds; she climbs as high as an ordinary Hover jump before it starts
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from righ import *
g=Rig(w=640,h=420,draw=False); pg=g.pg
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
pg.evaluate("__setChar('comet')"); pg.wait_for_timeout(1500)
J={'width':9,'pieces':[{'t':'straight','len':400}],'objects':[]}
pg.evaluate("document.getElementById('chBack').click()"); pg.evaluate("document.getElementById('bDevT').click()"); pg.evaluate("document.getElementById('dtBlank').click(); document.getElementById('pcLast').click()"); pg.wait_for_timeout(2000)
pg.evaluate("j=>__sbStart(j)",J); pg.wait_for_timeout(2000)
pg.evaluate("([x,z])=>{__put(x,__gH(x,z),z);__hd(0);__spd(0)}",[0,0]); pg.evaluate("__setPower(80)"); pg.keyboard.press('Digit2'); pg.wait_for_timeout(500)
pg.evaluate("()=>{window.__rec=[];(function f(){var c=__comet();window.__rec.push([c.fly?1:0,c.vy,c.y]);if(!window.__stop)requestAnimationFrame(f);})();}")
pg.keyboard.down('Space'); pg.wait_for_timeout(5000); pg.evaluate('window.__stop=true'); pg.wait_for_timeout(200); pg.keyboard.up('Space')
R=pg.evaluate("window.__rec"); print('fly after start:', ''.join(str(r[0]) for r in R[(next((i for i,r in enumerate(R) if r[0]),0)):]))
first=next((i for i,r in enumerate(R) if r[0]),None)
rising=[r for r in R[:first] if r[1]>0.5] if first is not None else []
chk('Fly started', first is not None)
chk('she rose first, without Fly', len(rising)>3, len(rising))
chk('Fly started at the top (upward speed <= 0.5)', first is not None and R[first-1][1]<=0.5+1e-6 and R[first][1]<=1.0, R[max(0,(first or 1)-2):(first or 0)+2])
chk('Fly held after it started', first is not None and len(R)-first>=5 and all(r[0] for r in R[first:]), len(R)-first)
print('ALL PASS' if ok else 'SOME FAILED')
g.close()
