# Minion chase: within 100 units a minion runs at her and tops out at its top speed (a stat, in Zips), an idle one stays put, one beyond 100 units does not move
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
import math
g=Rig(w=480,h=320,draw=False); pg=g.pg
J={'width':200,'pieces':[{'t':'straight','len':600}],'objects':[
  {'type':'minion','id':1,'x':0,'z':-95},                 # 95 away: chases
  {'type':'minion','id':2,'x':60,'z':-95,'idle':True},    # in sight, idle: only turns
  {'type':'minion','id':3,'x':-60,'z':-190}]}             # 190 away: out of sight
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
pg.evaluate("j=>__sbStart(j)",J); until(pg, "()=>__ens().filter(function(e){return e.act&&e.sbp}).length===3", 10000)
pg.evaluate("()=>__put(0,__gH(0,0),0)")
# in one page call, 4 s of frames: the fastest each one goes (u/s, from vx and vz) and how far each has moved from where it started
WATCH="()=>new Promise(function(res){var E=__ens().filter(function(e){return e.act&&e.sbp}),S=E.map(function(e){return [e.x,e.z]}),mx=E.map(function(){return 0}),t0=performance.now();(function s(){var N=__ens().filter(function(e){return e.act&&e.sbp});N.forEach(function(e,k){mx[k]=Math.max(mx[k],Math.hypot(e.vx,e.vz))});if(performance.now()-t0>4000)return res({top:E[0].top,mx:mx,moved:N.map(function(e,k){return Math.hypot(e.x-S[k][0],e.z-S[k][1])})});requestAnimationFrame(s)})()})"
r=pg.evaluate(WATCH); print(r)
top=r['top']*2   # its top speed is in Zips (2 u/s each)
chk('the minion in sight runs at her and reaches its top speed (within 5%), never above it', 0.95*top<=r['mx'][0]<=top+0.01, r)
chk('the minion in sight has covered ground toward her (over 40 units in 4 s)', r['moved'][0]>40, r)
chk('the idle minion in sight stays where it is', r['moved'][1]<0.01 and r['mx'][1]<0.01, r)
chk('the minion beyond 100 units stays where it is', r['moved'][2]<0.01 and r['mx'][2]<0.01, r)
chk_errors(g); done(g)
