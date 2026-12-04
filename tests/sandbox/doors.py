# Doors: one behaviour; slide toward the bottom edge along the lean; linked doors only change mode; old layouts load
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys,json,math

from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
def door(extra):
    d={'type':'door','id':9,'s':40,'u':0,'width':12,'height':10}; d.update(extra)
    return {'width':9,'pieces':[{'t':'straight','len':300}],'objects':[d]}
def state():
    return pg.evaluate("""(function(){var m=__dbg().SB.movers.filter(function(q){return q.door})[0];var P=m.geo.attributes.position.array,V=[];for(var i=0;i<P.length;i+=3)V.push([+(P[i]-0).toFixed(2),+P[i+1].toFixed(2),+P[i+2].toFixed(2)]);
      return {k:+m.k.toFixed(3),dy:+m.dy.toFixed(2),sx:+m.sx.toFixed(2),sz:+m.sz.toFixed(2),tx:+(m.tx*180/Math.PI).toFixed(1),ys:[Math.min.apply(null,V.map(v=>v[1])),Math.max.apply(null,V.map(v=>v[1]))],zs:[Math.min.apply(null,V.map(v=>v[2])),Math.max.apply(null,V.map(v=>v[2]))]}})()""")
# 45 degree forward lean, always closed, then always open, sliding toward its bottom edge
pg.evaluate("j=>__sbStart(j)",door({'mode':'closed','shutTiltX':45,'openTiltX':45,'slide':'edge'})); ticks(pg, 1.5); c=state()
pg.evaluate("j=>__sbStart(j)",door({'mode':'open','shutTiltX':45,'openTiltX':45,'slide':'edge'})); ticks(pg, 1.5); o=state()
print('45° lean, shut:',c); print('45° lean, open (slid toward its bottom edge):',o)
chk('45° lean, shut: in place', c['k']==0 and c['dy']==0 and c['tx']==45, c)
h=10; print('expected slide: down %.2f and back along the way %.2f; got dy %.2f, horizontal %.2f'%(h*math.cos(math.pi/4),h*math.sin(math.pi/4),o['dy'],math.hypot(o['sx'],o['sz'])))
chk('45° lean, open: slides its height toward its bottom edge (down 7.07, back 7.07)', abs(o['dy']+h*math.cos(math.pi/4))<0.05 and abs(math.hypot(o['sx'],o['sz'])-h*math.sin(math.pi/4))<0.05, o)
# straight down, as before
pg.evaluate("j=>__sbStart(j)",door({'mode':'open'})); ticks(pg, 1.5); s=state(); chk('a plain door opens straight down', s['dy']<-1 and s['sx']==0 and s['sz']==0, {k:s[k] for k in ('dy','sx','sz')})
# linked: closed before, open after; kill the minion and watch it ease open
L=door({'mode':'closed','links':[5],'after':{'mode':'open'},'shutTiltX':20,'openTiltX':-30,'slide':'none','speed':1})
L['objects'].append({'type':'minion','id':5,'x':20,'z':-120,'idle':True})
pg.evaluate("j=>__sbStart(j)",L); ticks(pg, 1.2); s0=state()
pg.evaluate("""(function(){var e=__ens().filter(function(q){return q.act&&q.sbp})[0];__put(e.x,e.fy+e.H+0.5,e.z);__vy(-2);document.getElementById('dvpower').click()})()""")
pg.keyboard.press('Digit2'); ticks(pg, 0.1)
pg.evaluate("""(function(){var e=__ens().filter(function(q){return q.act&&q.sbp})[0];__put(e.x,e.fy+e.H+0.5,e.z);__vy(-2)})()"""); until(pg, "()=>__ens().some(function(q){return q.act&&q.sbp&&q.dead})", 3000)   # beaten: the door starts to open
dead=[q['dead'] for q in pg.evaluate("__ens()") if q['act'] and q['sbp']]
seq=[]
for i in range(8): seq.append(state()['tx']); ticks(pg, 0.2)
chk('linked door: shut at its own tilt, the minion beaten', s0['tx']==20 and dead==[True], (s0['tx'],dead))
chk('it eases open toward its open tilt', all(b<=a for a,b in zip(seq,seq[1:])) and seq[-1]<seq[0]-20, seq)
# an old layout with a whole second set of settings after: loads, and only the mode is used
old=door({'mode':'closed','links':[5],'after':{'mode':'open','speed':3,'openTiltX':80,'sink':False}})
old['objects'].append({'type':'minion','id':5,'x':20,'z':-120,'idle':True})
pg.evaluate("j=>__sbStart(j)",old); ticks(pg, 0.8)
o=pg.evaluate("__dbg().SB.movers.filter(function(q){return q.door})[0].o"); chk('an old layout with a second set of settings loads, and uses only the mode', o['modeA']=='open' and o['cfgB']['slide']=='down', (o.get('modeA'),o.get('cfgB',{}).get('slide')))
chk_errors(g); done(g)
