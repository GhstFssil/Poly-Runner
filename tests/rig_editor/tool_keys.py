# Tool keys: Esc stops Add Lock while one of the editor's buttons has the focus, and a preview tool turned off on another page never puts back a pose that page has no button for
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
D="document.getElementById('rigHost').__rigdbg()"
g=Rig(draw=False); g.open(); pg=g.pg
pg.locator('#chips [data-id="Hair"]').click(); pg.locator('#addLock').click()
chk('Add Lock is on', g.ev(D+".ui.adding"))
pg.keyboard.press('Escape'); frames(pg)
chk('Esc stops it', not g.ev(D+".ui.adding"))
g.click('#modes [data-m="barrier"], #modes2 [data-m="barrier"]'); g.click('#tools [data-t="draw"]')
g.click('#pages [data-pg="comet"]'); g.click('#tools [data-t="draw"]')
chk('on Comet\'s page Draw off gives Run, not Molly\'s Barrier', g.ev(D+".ui.mode")=='run', g.ev(D+".ui.mode"))
chk_errors(g, 'GPU stall'); done(g)
