# Poison clock: toxic ground (a Toxic Patch) takes a heart a second of game time (capped frames), not of the wall clock
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg
J={'width':9,'pieces':[{'t':'straight','len':400}],'objects':[
 {'type':'toxic','id':7,'x':-200,'z':-60,'width':20,'length':20},
]}
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
def run(n, ms):
    pg.evaluate("j=>__sbStart(j)",J); until(pg, "()=>__dbg().playing", 15000); frames(pg)
    return pg.evaluate("""([n,ms])=>{ var y=__gH(-200,-60), lost=0, hp=__dbg().hp, c0=null;
      for (var i=0;i<n;i++){ __put(-200,y,-60); __fstep(1,ms); if (c0===null) c0=__dbg().toxClock; var h=__dbg().hp; if (h<hp) lost+=hp-h; hp=h; }
      var c1=__dbg().toxClock; __unhold(); return {lost:lost, clock:c1-c0}; }""", [n, ms])
a=run(75, 20)      # 1.5 s of game time at 50 frames a second
b=run(30, 200)     # 1.5 s of game time at 5 frames a second (6 s on the clock, each frame capped at 0.05 s)
chk('50 fps: 2 hearts in 1.5 game seconds', a['lost']==2, a)
chk('5 fps: 2 hearts in 1.5 game seconds, not 3', b['lost']==2, b)
chk('5 fps: the clock moved by game time', abs(b['clock']-1450)<1, b)
chk_errors(g); done(g)
