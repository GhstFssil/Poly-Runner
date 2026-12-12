# Level 3, Sunset Hill Act 1: on Level Select, starts as an official level on the Sunset Hill ground with its own layout, its Map draws, and the Path Editor button is hidden from its pause menu; no Player start: she spawns at the origin
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys, os
from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg
pg.click('#bLevels'); frames(pg)
chk('third level button', pg.evaluate("document.querySelector('#bLevel3 b').textContent")=='Sunset Hill, Act 1')
pg.click('#bMapL3')
MAPPX="(function(){var c=document.getElementById('lvmapc'),d=c.getContext('2d').getImageData(0,0,c.width,c.height).data,n=0;for(var i=0;i<d.length;i+=4)if(d[i]!==0x2a||d[i+1]!==0x24||d[i+2]!==0x19)n++;return n;})()"
until(pg, "()=>"+MAPPX+">10000", 60000)   # the map is drawn after a short timeout
chk('map title', pg.evaluate("document.getElementById('lvmapT').textContent")=='SUNSET HILL, ACT 1 · MAP')
px=pg.evaluate("(function(){var c=document.getElementById('lvmapc'),d=c.getContext('2d').getImageData(0,0,c.width,c.height).data,n=0;for(var i=0;i<d.length;i+=4)if(d[i]!==0x2a||d[i+1]!==0x24||d[i+2]!==0x19)n++;return n;})()")
chk('map drawn', px>10000, px)
pg.click('#bLvMapBack'); frames(pg)
pg.click('#bLevel3'); frames(pg)
pg.click("#pickCards .pickChar[data-ch=comet]"); until(pg, "()=>__dbg().playing&&!!__dbg().SB&&__dbg().SB.official", 30000)
chk('level started', pg.evaluate("document.getElementById('start').hidden"))
chk('official Sunset Hill layout loaded', pg.evaluate("(function(d){return d.level===3 && d.SB.official===true && d.SB.terrain==='sunset' && !d.SB.startPt && Math.hypot(d.x, d.z)<5;})(__dbg())"), pg.evaluate("(function(d){return [d.level, d.SB.official, d.SB.terrain, d.x, d.z];})(__dbg())"))
chk('Path Editor hidden from pause', pg.evaluate("document.getElementById('bPE').hidden"))
done()
g.close()
