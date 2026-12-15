# Escape back: on the Characters, Changelog, Dev Tools, Saves, Physics and Pick a Character screens Escape does what Back does (and does nothing to the menu while the Rig Editor is open)
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=800, h=600, draw=False); pg = g.pg
def on(name): return until(pg, "n=>!!document.querySelector('#scr-'+n+'.on')", 3000, name)
def esc(frm, to):
    pg.keyboard.press('Escape'); chk('Escape on %s goes to %s' % (frm, to), on(to), pg.evaluate("document.querySelector('.scr.on').id"))
pg.click('#bChars'); on('chars'); esc('chars', 'main')
pg.click('#bClog'); on('clog'); esc('clog', 'main')
pg.click('#bDevT'); on('devt'); pg.click('#dtSaves'); on('saves'); esc('saves', 'devt'); esc('devt', 'main')
pg.click('#bLevels'); on('levels'); pg.click('#bLevel1'); on('pickchar'); esc('pickchar', 'levels'); esc('levels', 'main')
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
pg.keyboard.press('Escape'); on('pause'); pg.click('#bDev'); on('dev'); pg.evaluate("()=>document.getElementById('dvphysPanel').click()"); on('phys'); esc('phys', 'dev')
pg.evaluate("()=>document.getElementById('bDevBack').click()"); chk('back at the pause menu', on('pause')); pg.evaluate("()=>document.getElementById('bTitle').click()"); chk('back at the Title', on('main'))
pg.evaluate("()=>{document.getElementById('bDevT').click();document.getElementById('dtRig').click()}"); until(pg, BUILT, 30000); pg.evaluate("document.activeElement&&document.activeElement.blur()")
pg.keyboard.press('Escape'); frames(pg)
chk('with the Rig Editor open, Escape leaves the menu under it alone', pg.evaluate("!!document.querySelector('#scr-devt.on')&&!document.getElementById('rigHost').hidden"))
chk_errors(g, 'GPU stall'); done(g)
