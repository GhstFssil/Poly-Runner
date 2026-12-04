# Mob hearts go in half-heart steps: the Mobs page rounds typed values to the nearest half (least 0.5), and the game keeps the half
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import sys,json

from rig import *
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
g=Rig(w=480,h=320,draw=False); g.open()
g.click('#pages button[data-pg="mobs"]',1200)
for v,want in ((1.3,1.5),(2.7,2.5),(0.2,0.5),(3,3)):
    g.typed('mn.min.hearts',v,200); chk('Mobs page: Hearts %s -> %s'%(v,want), g.P('mn.min.hearts')==want, g.P('mn.min.hearts'))
g.close()
g=Rig(w=480,h=320,draw=False,storage={'runnerRig2':json.dumps({'mn.min.hearts':0.5,'mn.big.hearts':2.3})}); pg=g.pg
J={'width':9,'pieces':[{'t':'straight','len':400}],'objects':[{'type':'minion','id':1,'x':-40,'z':-60,'idle':True},{'type':'bigminion','id':2,'x':40,'z':-60,'idle':True}]}
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); pg.wait_for_timeout(2000)
pg.evaluate("j=>__sbStart(j)",J); pg.wait_for_timeout(1200)
E=[e for e in pg.evaluate("__ens()") if e['act'] and e['sbp']]
h={('big' if e['big'] else 'min'):e['hearts'] for e in E}
chk('game: a minion set to 0.5 has half a heart', h.get('min')==0.5, h)
chk('game: a saved 2.3 rounds to 2.5', h.get('big')==2.5, h)
print('ALL PASS' if ok else 'SOME FAILED'); g.close()
