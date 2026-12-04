# Stamped trees: one on toxic ground (patch or Toxic Patch stamp) is a Toxic Tree (its own set); one standing on or cut by a platform (also a moving one's travel) is left out; one well under a high platform stays
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import sys, os
from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
T=lambda i,x,z: {'type':'tree','id':i,'x':x,'z':z}
J={'width':9,'pieces':[{'t':'straight','len':600}],'objects':[
 {'type':'patch','id':1,'x':60,'z':100,'shape':'rect','width':40,'length':40,'ground':'toxic','edge':'hard'}, T(2,60,100),
 {'type':'toxic','id':3,'x':60,'z':200,'shape':'rect','width':20,'length':20}, T(4,60,200),
 T(5,60,300),
 {'type':'platform','id':6,'x':60,'z':390,'rot':0,'length':20,'width':20,'height':3,'thick':2,'move':'none'}, T(7,60,400),
 {'type':'platform','id':8,'x':-60,'z':290,'rot':0,'length':20,'width':20,'height':200,'thick':2,'move':'none'}, T(9,-60,300),
 {'type':'platform','id':10,'x':-60,'z':390,'rot':0,'length':10,'width':10,'height':3,'thick':2,'move':'side','travel':60,'period':6}, T(11,-80,400)]}
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); pg.wait_for_timeout(2500)
pg.evaluate("j=>__sbStart(j)",J); pg.wait_for_timeout(1500)
r=pg.evaluate("__treeDbg(0,250)")
pts=set((round(x),round(z)) for x,z in zip(r[3],r[4]))
print('sets',r[2],'trees',sorted(pts))
chk('two Toxic Trees (patch and stamp)', r[2][3]==2, r[2])
chk('ordinary tree kept', (60,300) in pts)
chk('tree on a platform left out', (60,400) not in pts)
chk('tree far under a high platform kept', (-60,300) in pts)
chk('tree in a moving platform\'s travel left out', (-80,400) not in pts)
chk('four trees in all', len(pts)==4, len(pts))
print('ALL PASS' if ok else 'SOME FAILED')
g.close()
