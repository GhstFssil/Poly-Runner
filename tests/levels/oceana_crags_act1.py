# Oceana Crags Act 1: the official Path Editor layout starts on the sandbox engine, she stands and runs, and the Levels map opens
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys,json

from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg
pg.evaluate("(ids)=>ids.forEach(function(i){var e=document.getElementById(i);if(e)e.click()})",['bTitle','bLevels','bLevel2','pcLast']); until(pg, "()=>__dbg().playing", 30000); ticks(pg, 1)
st=lambda: pg.evaluate("(function(){var d=__dbg(),s=__state();return {level:d.level,playing:d.playing,hp:d.hp,x:+d.x.toFixed(1),y:+d.y.toFixed(2),ground:+d.ground.toFixed(2),speed:+s.speed.toFixed(1),grounded:s.grounded}})()")
a=st(); pg.keyboard.down('KeyW'); until(pg, "()=>__state().speed>10&&__state().grounded", 8000); b=st(); pg.keyboard.up('KeyW')   # running (over 5 Zips) and on the ground
chk('Act 1 starts: playing, on the ground', a['playing'] and a['grounded'] and abs(a['y']-a['ground'])<0.1, a)
chk('she runs with W', b['speed']>5 and b['grounded'], b)
info=pg.evaluate("""(function(){var SB=__dbg().SB,B=SB.B||SB;var o={};for(var k in B){var v=B[k];if(Array.isArray(v))o[k]=v.length}return {official:SB.official,terrain:(SB.B||SB).terrain||null,arrays:o}})()""")
print('built',info)
chk('it is the official layout on the sandbox engine', info['official'], info)
chk_errors(g); g.close()
# Levels map and editor import both load the official layout
g=Rig(w=480,h=320,draw=False); pg=g.pg
pg.evaluate("(ids)=>ids.forEach(function(i){var e=document.getElementById(i);if(e)e.click()})",['bTitle','bLevels','bMapL2'])
until(pg, "()=>{var c=document.getElementById('lvmapc'),d=c.getContext('2d').getImageData(0,0,c.width,c.height).data,n=0;for(var i=0;i<d.length;i+=4)if(d[i]!==0x2a||d[i+1]!==0x24||d[i+2]!==0x19)n++;return n>10000}", 60000)   # the map is drawn after a short timeout
E=page_errors(g, 'willReadFrequently'); chk('Levels map: no page errors', not E, E[:3]); done(g)   # (that warning is this test's own polling of the map's pixels)
