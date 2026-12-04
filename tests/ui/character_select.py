# Character Select: choosing a level opens it; the last pick is marked and focused; Back returns to Level Select without starting; picking Comet starts the level as her and is remembered; the Characters page has no Play buttons
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys, os
from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg
scr=lambda: pg.evaluate("[...document.querySelectorAll('.scr.on')].map(s=>s.id).join(',')")
pg.evaluate("localStorage.removeItem('pr_char')")
pg.click('#bChars'); frames(pg)
chk('Characters page: three cards, no Play buttons', pg.evaluate("document.querySelectorAll('#charStats .pickChar').length")==0 and pg.evaluate("document.querySelectorAll('#charStats > div').length")==3)
pg.click('#chBack'); pg.click('#bLevels'); frames(pg)
pg.click('#bLevel1'); frames(pg)
chk('level button opens Character Select', scr()=='scr-pickchar', scr())
chk('level not started yet', pg.evaluate("!document.getElementById('start').hidden"))
btns=pg.evaluate("[...document.querySelectorAll('#pickCards .pickChar')].map(b=>b.textContent)")
chk('three Play buttons, Molly marked as last', btns==['Play as Molly (last time)','Play as Comet','Play as Brass'], btns)
chk('last pick has the focus', pg.evaluate("document.activeElement&&document.activeElement.getAttribute('data-ch')")=='molly')
pg.click('#pcBack'); frames(pg)
chk('Back returns to Level Select', scr()=='scr-levels', scr())
pg.click('#bLevel2'); frames(pg)
pg.click("#pickCards .pickChar[data-ch=comet]"); until(pg, "()=>document.getElementById('start').hidden&&__dbg().playing&&__comet().char==='comet'", 15000)
chk('picking Comet starts the level', pg.evaluate("document.getElementById('start').hidden"))
chk('playing as Comet, remembered', pg.evaluate("__comet().char")=='comet' and pg.evaluate("localStorage.getItem('pr_char')")=='comet')
done()
g.close()
