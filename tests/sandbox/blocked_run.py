# Blocked run: held against a tunnel's end wall with W down and the camera facing it, her speed reads 0 all along instead of building up between each second's bump
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g=Rig(w=320,h=200,draw=False); pg=g.pg
J={'width':12,'pieces':[{'t':'straight','len':300}],'objects':[{'type':'cave','id':1,'s':60,'u':0,'rot':0,'shape':'rect','width':10,'height':8,'angle':45,'depth':60}]}
pg.evaluate("j=>__sbStart(j)",J); ticks(pg,1)
pg.evaluate("document.getElementById('dvinvBtn').click()")
W={'w':True,'s':False,'a':False,'d':False,'jump':False}
def run(n, k=None):
    pg.evaluate("a=>__fstep(a[0],1000/60,a[1])",[n,k]); return pg.evaluate("__state()")
run(1, W); top=0
for i in range(60):
    s=run(6); top=max(top,s['speed'])
    if s['speed']==0 and s['y']<-40: break
chk('she runs down the tunnel and stops at its end wall', s['speed']==0 and s['y']<-40 and top>40, (s['speed'], round(s['y'],1), top))
sp=[run(5)['speed'] for i in range(24)]
chk('held there for 2 s, her speed stays 0', max(sp)<0.01, max(sp))
chk_errors(g); done(g)
