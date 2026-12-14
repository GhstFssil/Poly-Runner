# Star Tunnel: a Comet star thrown down a Sandbox tunnel flies its full range along it (the tunnel's floor is the ground there, not the hill above it); thrown into a wall it still stops
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import sys, math
from rig import *
html=sys.argv[1] if len(sys.argv)>1 else HTML
g=Rig(w=480,h=320,draw=False,html=html); pg=g.pg
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
pg.evaluate("__setChar('comet')"); ticks(pg, 1)
J={'width':12,'pieces':[{'t':'straight','len':300}],'objects':[{'type':'cave','id':1,'s':60,'u':0,'rot':0,'shape':'rect','width':10,'height':8,'angle':20,'depth':160}]}
pg.evaluate("j=>__sbStart(j)",J); ticks(pg, 1)
# a covered stretch of the tunnel, 60 units or more of it straight ahead: stand on its floor there, facing down it
p=pg.evaluate("""()=>{var c=__dbg().SB.caves[0],S=c.S,k,j;
  for(k=1;k<S.length;k++){if(!S[k].cov||!S[k-1].cov)continue;for(j=k+1;j<S.length&&S[j].cov;j++){var d=Math.hypot(S[j].x-S[k].x,S[j].y-S[k].y,S[j].z-S[k].z);if(d>=60)break}
    if(j<S.length&&S[j].cov)return {a:[S[k].x+S[k].Nx*-4,S[k].y+S[k].Ny*-4,S[k].z+S[k].Nz*-4],b:[S[j].x+S[j].Nx*-4,S[j].y+S[j].Ny*-4,S[j].z+S[j].Nz*-4]}}
  return null}""")
if chk('the tunnel has a covered stretch 60 units long', p, p):
  a,b=p['a'],p['b']; dx,dy,dz=b[0]-a[0],b[1]-a[1],b[2]-a[2]
  yaw=math.atan2(-dx,-dz); ev=math.atan2(dy,math.hypot(dx,dz))
  def throw(yw, pt):
    pg.evaluate("([x,y,z,yw,pt])=>{__put(x,y,z);__setHd(yw);__yaw(yw,pt);__setPower(50)}",[a[0],a[1]+0.2,a[2],yw,pt]); ticks(pg, 2.5)
    pg.evaluate("()=>{window.__fl=[];(function f(){var s=__comet().stars;if(s.length)__fl.push(s[0][2]);if(__fl.length<400&&!(__fl.length&&!s.length))requestAnimationFrame(f)})()}")
    pg.keyboard.down('KeyE'); ticks(pg, 0.2); pg.keyboard.up('KeyE')
    until(pg, "()=>__fl.length&&!__comet().stars.length", 5000)
    fl=pg.evaluate("__fl"); return (max(fl)-min(fl), max(fl)) if fl else (0, 0)   # how far it flew (from its first frame out), and its range
  d,rg=throw(yaw, 0.175-ev+0.02)
  chk('down the tunnel: the star flies on past 40 units', d>40, 'flew %.1f of its %.1f units'%(d,rg))
  d2,rg2=throw(yaw, 0.175-ev-0.6)   # aimed well down: into the tunnel floor
  chk('aimed into the tunnel floor: it stops there', d2<15, 'flew %.1f of its %.1f units'%(d2,rg2))
chk_errors(g); done(g)
