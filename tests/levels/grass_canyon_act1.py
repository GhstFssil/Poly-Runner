# Grass Canyon Act 1: the Levels button starts the official layout on the sandbox engine, she stands and runs, and its Map draws
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
def click(*ids): pg.evaluate("ids=>ids.forEach(function(i){var e=document.getElementById(i);if(e)e.click()})", list(ids))
click('bTitle', 'bLevels', 'bLevel1', 'pcLast'); until(pg, "()=>__dbg().playing", 30000); ticks(pg, 1)
def st(): return pg.evaluate("(function(){var d=__dbg(),s=__state();return {playing:d.playing,y:+d.y.toFixed(2),ground:+d.ground.toFixed(2),speed:+s.speed.toFixed(1),grounded:s.grounded,official:d.SB.official,terrain:d.SB.terrain}})()")
a = st(); pg.keyboard.down('KeyW'); until(pg, "()=>__state().speed>10&&__state().grounded", 8000); b = st(); pg.keyboard.up('KeyW')
chk('Act 1 starts: playing, on the ground', a['playing'] and a['grounded'] and abs(a['y'] - a['ground']) < 0.1, a)
chk("it is the official layout on Grass Canyon's ground ('level1')", a['official'] and a['terrain'] == 'level1', a)
chk('she runs with W (over 5 Zips, on the ground)', b['speed'] > 10 and b['grounded'], b)
chk_errors(g); g.close()
# the Map, opened from the Levels screen (a fresh page)
g = Rig(w=480, h=320, draw=False); pg = g.pg
click('bTitle', 'bLevels', 'bMapL1')
# drawn after a short timeout: over 10000 pixels differ from the map's blank colour (#2a2419)
drawn = until(pg, "()=>{var c=document.getElementById('lvmapc'),d=c.getContext('2d').getImageData(0,0,c.width,c.height).data,n=0;for(var i=0;i<d.length;i+=4)if(d[i]!==0x2a||d[i+1]!==0x24||d[i+2]!==0x19)n++;return n>10000}", 60000)
chk('the Map draws', drawn)
chk_errors(g, 'willReadFrequently')   # (that warning is this test's own polling of the map's pixels)
done(g)
