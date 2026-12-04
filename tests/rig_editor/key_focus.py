# Rig Editor key focus: with the Rig Editor open and focus outside it, Esc, W, Space and Enter neither close it nor reach the game; Back returns to Dev Mode
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
SCR="(function(){var o=[];document.querySelectorAll('.scr.on').forEach(function(e){o.push(e.id)});return o.join(',')})()"
OPEN="!document.getElementById('rigHost').hidden"
g=Rig(draw=False)
chk('starts on the title screen', g.ev(SCR)=='scr-main', g.ev(SCR))
g.pg.click('#bDevT')
chk('Dev Mode opens', until(g.pg, "()=>%s==='scr-devt'"%SCR, 3000), g.ev(SCR))
g.pg.click('#dtRig')
chk('the Rig Editor opens', until(g.pg, "()=>%s&&!!document.getElementById('rigHost').__rigdbg"%OPEN, 10000))
g.ev("document.activeElement&&document.activeElement.blur()")
for k in ('Escape','KeyW','Space','Enter'): g.pg.keyboard.press(k)
chk('the keys don\'t close it', not until(g.pg, "()=>!(%s)"%OPEN, 800))
chk('or start the game', g.ev("__dbg().playing")==False)
g.click('#rigClose')
chk('Back returns to Dev Mode', until(g.pg, "()=>%s==='scr-devt'"%SCR, 3000) and g.ev("__dbg().playing")==False, (g.ev(SCR), g.ev("__dbg().playing")))
chk_errors(g, 'GPU stall')
done(g)
