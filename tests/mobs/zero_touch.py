# Zero touch: a minion whose Damage is 0 does nothing when it touches her (no hurt flash, hearts kept); at Damage 1 the same touch costs a heart with a flash
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
import json
J={'width':40,'pieces':[{'t':'straight','len':400}],'terrain':'','objects':[{'type':'minion','id':1,'x':0,'z':-80,'idle':True}]}
def touch(storage):
    g=Rig(w=480,h=320,draw=False,storage=storage); pg=g.pg
    pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
    pg.evaluate("j=>__sbStart(j)",J); ticks(pg, 1.2)
    pg.evaluate("()=>{window.__flashes=0;new MutationObserver(function(){if(document.getElementById('hurt').classList.contains('on'))__flashes++}).observe(document.getElementById('hurt'),{attributes:true,attributeFilter:['class']})}")
    pg.evaluate("()=>__setHp(3)")
    for i in range(10):                               # 2 s walking into it from its side
        pg.evaluate("()=>{var e=__ens().filter(function(m){return m.act&&m.sbp})[0];__put(e.x+0.6,e.fy,e.z)}"); ticks(pg, 0.2)
        if pg.evaluate("__dbg().hp")<3: break         # the first hit is enough (three would send her back with full hearts)
    r=pg.evaluate("()=>[__dbg().hp,__flashes]")
    errs=[x for x in g.errs if 'flatShading' not in x and 'ERR_FAILED' not in x and 'GL Driver' not in x and 'GPU stall' not in x]
    return r, errs, g
r,errs,g=touch({'runnerRig2':json.dumps({'mn.min.dmg':0})}); print('Damage 0: hp, hurt flashes:',r)
chk('Damage 0: hearts kept', r[0]==3, r)
chk('Damage 0: no hurt flash', r[1]==0, r)
chk('Damage 0: no page errors', not errs, errs[:3]); g.close()
r,errs,g=touch({}); print('Damage 1: hp, hurt flashes:',r)
chk('Damage 1: the touch costs a heart, with a flash', r[0]==2 and r[1]>=1, r)
chk('Damage 1: no page errors', not errs, errs[:3])
done(g)
