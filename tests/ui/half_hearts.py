# Half hearts: hp with a .5 draws a cracked heart (left half full); whole values draw as before.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys

from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
pg.evaluate("j=>__sbStart(j)",{'width':9,'pieces':[{'t':'straight','len':300}],'terrain':''}); ticks(pg, 1.5)
def hearts(v):
    pg.evaluate("v=>__setHp(v)",v)
    return pg.evaluate("()=>{var h=document.querySelector('#hp .hearts');return [h.querySelectorAll('.heart-full').length,h.querySelectorAll('.heart-half').length,h.querySelectorAll('.heart-empty').length,h.querySelectorAll('.heart-crack').length]}")
# a half heart is drawn as an empty base with its left half filled and a crack, so it counts once under 'empty' too (hp 0 is skipped: the game respawns her)
for v,want in [(3,[3,0,0,0]),(2.5,[2,1,1,1]),(2,[2,0,1,0]),(1.5,[1,1,2,1]),(0.5,[0,1,3,1])]:
    r=hearts(v); print('hp',v,'(full, half, empty, cracks):',r); chk('hp %s draws %s (full, half, empty, cracks)' % (v, want), r==want, r)
hearts(2.5); pg.locator('#hp').screenshot(path='/tmp/polyrun-work/halfheart.png')
errs=[x for x in g.errs if 'flatShading' not in x and 'ERR_FAILED' not in x and 'GL Driver' not in x]; print('errors',errs[:3]); chk('no page errors', not errs)
done(g)
