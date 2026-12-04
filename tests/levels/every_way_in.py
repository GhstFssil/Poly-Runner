# Every Way In: the Rig Editor, a blank sandbox, Level 2 and Level 1 all start, she stands on the ground and runs, nothing throws
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg
def st(): return pg.evaluate("(function(){var d=__dbg(),s=__state();return {level:d.level,playing:d.playing,hp:d.hp,x:+d.x.toFixed(1),y:+d.y.toFixed(2),ground:+d.ground.toFixed(2),speed:+s.speed.toFixed(1),grounded:s.grounded,en:d.en}})()")
def run_for(ms):
    pg.keyboard.down('KeyW'); ticks(pg, (ms)/1000.0); r=st(); pg.keyboard.up('KeyW'); return r
g.open()
m=g.mesh(); chk('Rig Editor opens with a whole mesh', pg.evaluate("!document.getElementById('rigHost').hidden") and m['tris']>0 and m['nan']==0 and m['wnan']==0, m)
g.close_editor()
pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing&&__state().grounded", 15000); a=st(); b=run_for(2500)
def ok_run(name,a,b): chk(name+': playing, on the ground, runs with W', a['playing'] and a['grounded'] and abs(a['y']-a['ground'])<0.1 and a['hp']==3 and b['speed']>5 and b['grounded'], (a,b))
ok_run('blank sandbox',a,b)
for name,ids in [('level 2',['bTitle','bLevels','bLevel2','pcLast']),('level 1',['bTitle','bLevels','bLevel1','pcLast'])]:
    pg.keyboard.press('Escape'); until(pg, "()=>!__dbg().playing", 3000)
    pg.evaluate("(ids)=>ids.forEach(function(i){var e=document.getElementById(i);if(e)e.click()})",ids); until(pg, "()=>__dbg().playing&&__state().grounded", 30000); a=st(); b=run_for(3000); ok_run(name,a,b)
m=json.loads(pg.evaluate("JSON.stringify(__molly())")); chk('Molly\'s model and clips are in', m['on'] and m['verts']>0 and not m['nan'] and 'Idle' in m['clips'] and 'Run_Fast' in m['clips'], (m['verts'],m['clips']))
chk_errors(g); done(g)
