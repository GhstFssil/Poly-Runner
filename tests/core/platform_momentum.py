# Platform momentum: jumping off a moving platform keeps its velocity (added to hers as a vector sum); off a still platform she keeps none
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import sys, math
from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
S=lambda: pg.evaluate("__state()")
pg.evaluate("document.getElementById('bDevT').click()"); pg.evaluate("document.getElementById('dtBlank').click(); document.getElementById('pcLast').click()"); pg.wait_for_timeout(2000)
def run(move):
    J={'width':60,'pieces':[{'t':'straight','len':400}],'terrain':'','objects':[{'type':'platform','id':1,'x':0,'z':-150,'heading':0,'bend':0,'length':16,'width':16,'height':4,'thick':2,'move':move,'travel':40,'period':4}]}
    pg.evaluate("j=>__sbStart(j)",J); pg.wait_for_timeout(2500)
    vmax=0
    pg.evaluate("()=>{var m=__dbg().SB.movers[0];__put(m.off[0],m.base+m.hgt+m.dy,-150+m.off[1]);__st({speed:0,vy:0})}")
    for i in range(80):   # ride it until it is near its fastest
        pg.wait_for_timeout(50); c=pg.evaluate("__dbg().SB.carry")
        if move=='none' and i>20: break
        if c: v=math.hypot(c[0],c[2]); vmax=max(vmax,v)
        if c and v>25: break
    s0=S(); pg.keyboard.down('Space'); seq=[]
    for k in range(8): pg.wait_for_timeout(60); q=S(); seq.append((q['grounded'],round(q['y'],1),round(q['speed']/2,1)))
    pg.keyboard.up('Space'); s=q; print(move, seq, pg.evaluate('__dbg().SB.carry'))
    return vmax, s0, s
vm,s0,s=run('side')
chk('rode a side-moving platform (its speed %.1f Zips)'%(vm/2), vm>20, round(s0['speed'],2))
chk('jumping off keeps its momentum', not s['grounded'] and s['speed']>20, (round(s['speed']/2,1),'Zips', s['grounded']))
vm,s0,s=run('none')
chk('off a still platform she keeps none', s['speed']<1, round(s['speed']/2,2))
print('ALL PASS' if ok else 'SOME FAILED'); g.close()
