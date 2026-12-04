# Sandboxes ask who runs them (Blank, Sandbox, a saved sandbox), Back returns where you came from; Saved Sandboxes rows give the title the room
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import sys
from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
scr=lambda: pg.evaluate("(function(){var s=[].filter.call(document.querySelectorAll('.scr'),function(e){return getComputedStyle(e).display!=='none'&&!e.hidden});return s.map(function(e){return e.id})})()")
C=lambda q: pg.evaluate("(q)=>document.querySelector(q).click()", q)
lvl=lambda: pg.evaluate("__dbg().level")
C('#bDevT'); C('#dtBlank'); pg.wait_for_timeout(300)
chk('Blank Sandbox shows Character Select', 'scr-pickchar' in scr() and lvl()!=3, scr())
C('#pcBack'); pg.wait_for_timeout(200); chk('Back returns to Developer Tools', 'scr-devt' in scr(), scr())
C('#dtBlank'); pg.wait_for_timeout(200); C(".pickChar[data-ch='comet']"); pg.wait_for_timeout(2500)
chk('picking Comet starts the sandbox as Comet', lvl()==3 and pg.evaluate("__comet().char")=='comet', (lvl(), pg.evaluate("__comet().char")))
long='A very long saved sandbox name that should still mostly show'
pg.evaluate("(n)=>{localStorage.setItem('polyrunner-sandboxes',JSON.stringify({[n]:{saved:Date.now(),json:JSON.stringify({width:9,pieces:[{t:'straight',len:200}],objects:[]})}}))}", long)
pg.keyboard.press('Escape'); pg.wait_for_timeout(300); C('#bTitle'); pg.wait_for_timeout(300)
C('#bDevT'); C('#dtSaves'); pg.wait_for_timeout(300)
w=pg.evaluate("(function(){var r=document.querySelector('#saveList > div'),b=r.querySelectorAll('button');return [r.getBoundingClientRect().width].concat([].map.call(b,function(x){return x.getBoundingClientRect().width}))})()")
chk('saved row: title gets most of the row', w[1] > 0.7*w[0] and w[2] < 60 and w[3] < 45, [round(x) for x in w])
C('#saveList > div > button'); pg.wait_for_timeout(300)
chk('a saved sandbox shows Character Select', 'scr-pickchar' in scr(), scr())
C('#pcBack'); pg.wait_for_timeout(200); chk('Back returns to Saved Sandboxes', 'scr-saves' in scr(), scr())
C('#saveList > div > button'); pg.wait_for_timeout(200); C(".pickChar[data-ch='molly']"); pg.wait_for_timeout(2500)
chk('picking Molly starts it as Molly', lvl()==3 and pg.evaluate("__comet().char")=='molly')
pg.keyboard.press('Escape'); pg.wait_for_timeout(300); C('#bTitle'); C('#bLevels'); C('#bLevel1'); pg.wait_for_timeout(200); C('#pcBack'); pg.wait_for_timeout(200)
chk('levels: Back still returns to Levels', 'scr-levels' in scr(), scr())
errs=[e for e in g.errs if 'GL Driver' not in e and 'flatShading' not in e and 'ERR_FAILED' not in e]; chk('no errors', not errs, errs[:3])
print('ALL PASS' if ok else 'SOME FAILED'); g.close()
