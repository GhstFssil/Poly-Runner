# Show Coordinates: Y is the editor's true Y (from her feet at the path's start), so Oceana (built 40 up) reads 0 at the start
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys

from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); pg.wait_for_timeout(2000)
J={'width':9,'terrain':'level2','pieces':[{'t':'straight','len':200}],'objects':[{'type':'sign','id':3,'s':50,'u':0,'yAbs':12,'text':'x'}]}
pg.evaluate("j=>__sbStart(j)",J); pg.wait_for_timeout(1500)
pg.evaluate("()=>{document.getElementById('dvcoordsBtn').click()}")
pg.evaluate("()=>{__pos(0,__gh(0,-20),-20)}"); pg.wait_for_timeout(400)
until(pg, "document.getElementById('coords').textContent.indexOf('Z -20')>=0", 3000); t=pg.evaluate("document.getElementById('coords').textContent"); chk('Oceana, at the path start (world y 40): the readout says Y 0', ' Y 0.0 ' in t and pg.evaluate('__dbg().SB.y0')==40, (t,pg.evaluate('__dbg().y')))
chk_errors(g); done(g)
