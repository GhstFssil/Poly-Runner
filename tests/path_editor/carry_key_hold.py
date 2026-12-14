# Carry key hold: holding G in the 3D View picks the stamp up once; the key's repeats neither drop it nor move it, and a second press drops it
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
import json
g=Rig(w=1600,h=900,draw=True); pg=g.pg
S="document.getElementById('peHost').shadowRoot"
pg.click('#bDevT'); pg.click('#dtPath'); until(pg, "()=>{var h=document.getElementById('peHost');return !!(h&&h.__pe&&h.shadowRoot&&h.shadowRoot.getElementById('pePlay'))}", 15000)
g.ev(S+".getElementById('peL1').click()"); frames(pg, 3)
g.ev(S+".getElementById('pe3D').click()"); until(pg, "()=>__v3dbg().on")
layout=lambda: g.ev(S+".getElementById('json').value")
sid=json.loads(layout())['objects'][0]['id']
chk('a stamp selected in the 3D View', g.ev("document.getElementById('peHost').__pe.pickId(%d,false)"%sid))
until(pg, "()=>__v3dbg().marks.length>0")
pg.mouse.move(400,450); before=layout()
pg.keyboard.down('g'); until(pg, "()=>!!__v3dbg().carry")
for i in range(3): pg.keyboard.down('g'); frames(pg, 2)   # the key's repeats while it is held
chk('still carrying after the repeats', bool(g.ev("__v3dbg()")['carry']))
pg.keyboard.up('g'); frames(pg, 2)
chk('the layout is unchanged while carrying', layout()==before)
pg.keyboard.press('g'); until(pg, "()=>!__v3dbg().carry")
chk('a second press drops it (one edit)', layout()!=before)
chk_errors(g)
done(g)
