# Layout free: loading a layout frees the old layout's geometry (Oceana Crags' sea, deck, stamps and the rest), except geometry something still in the scene shares; the new layout plays
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
J = {'width': 9, 'pieces': [{'t': 'straight', 'len': 200}], 'objects': []}
g = Rig(w=480, h=320, draw=False); pg = g.pg
pg.evaluate("(ids)=>ids.forEach(function(i){var e=document.getElementById(i);if(e)e.click()})", ['bTitle', 'bLevels', 'bLevel2', 'pcLast']); until(pg, "()=>__dbg().playing", 60000); frames(pg, 3)
n = pg.evaluate("""(function(){var SB=__dbg().SB,own=new Set(),rest=new Set(),mine=[];
  SB.meshes.forEach(function(m){m.traverse(function(o){if(o.geometry)own.add(o.geometry)})});
  var inSB=new Set();SB.meshes.forEach(function(m){m.traverse(function(o){inSB.add(o)})});
  __T().scene.traverse(function(o){if(o.geometry&&!inSB.has(o))rest.add(o.geometry)});
  window.__lfFreed=0;own.forEach(function(gm){if(!rest.has(gm)){mine.push(gm);gm.addEventListener('dispose',function(){window.__lfFreed++})}});
  return {own:own.size,mine:mine.length}})()""")
pg.evaluate("j=>__sbStart(j)", J); until(pg, "()=>__dbg().playing", 15000); frames(pg, 30)
freed = pg.evaluate("window.__lfFreed")
st = pg.evaluate("(function(){var d=__dbg(),s=__state();return {y:d.y,ground:d.ground,grounded:s.grounded}})()")
chk('loading a new layout frees every geometry of Oceana Crags that nothing else uses', n['mine'] > 20 and freed == n['mine'], (n, freed))
chk('she stands on the new layout', st['grounded'] and abs(st['y'] - st['ground']) < 0.1, st)
chk_errors(g); done(g)
