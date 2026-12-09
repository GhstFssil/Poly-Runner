# View 3D play: Play in Sandbox straight from the 3D View, mid-carry with a stamp selected, leaves no camera readout, carry or selection rings behind in play
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g=Rig(w=1600,h=900,draw=True); pg=g.pg
S="document.getElementById('peHost').shadowRoot"
pg.click('#bDevT'); pg.click('#dtPath'); until(pg, "()=>{var h=document.getElementById('peHost');return !!(h&&h.__pe&&h.shadowRoot&&h.shadowRoot.getElementById('pePlay'))}", 15000)
g.ev(S+".getElementById('peL1').click()"); frames(pg, 3)
g.ev(S+".getElementById('pe3D').click()"); until(pg, "()=>__v3dbg().on")
sid=g.ev("JSON.parse(%s.getElementById('json').value).objects[0].id"%S)
chk('a stamp selected in the 3D View', g.ev("document.getElementById('peHost').__pe.pickId(%d,false)"%sid))
until(pg, "()=>__v3dbg().marks.length>0")
shown=lambda: g.ev("(function(){var w=document.getElementById('v3Where');return !!(w&&!w.hidden)})()")
chk('the camera readout shows in the 3D View', shown())
pg.mouse.move(1200,450); pg.keyboard.press('g'); until(pg, "()=>!!__v3dbg().carry")
g.ev(S+".getElementById('pePlay').click()"); until(pg, "()=>__v3dbg().playing")
d=g.ev("__v3dbg()")
chk('playing, 3D View off, Molly shown', d['playing'] and not d['on'] and d['molly'], (d['playing'], d['on'], d['molly']))
chk('no camera readout over play', not shown())
chk('no carry left over', not d.get('carry'), d.get('carry'))
chk('no selection rings in the world', not d['marks'], d['marks'])
chk_errors(g)
done(g)
