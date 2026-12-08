# Target halves: a target broken just before the layout is loaded again leaves no halves behind in the scene
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=320, h=240, draw=False); pg = g.pg
J = {'width': 9, 'pieces': [{'t': 'straight', 'len': 300}], 'objects': [
  {'type': 'target', 'id': 1, 'x': 0, 'z': -12, 'size': 6, 'height': 1, 'post': False, 'breakSpeed': 2},   # standing in her way, breaks at 2 Zips in the Barrier
]}
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
pg.evaluate("j=>__sbStart(j)", J); ticks(pg, 0.3)
pg.evaluate("()=>{window.__tgH=__dbg().SB.targets[0].halves.map(function(h){return h.m;});__st({segs:100,ballOn:true,speed:30,heading:0});__keys({KeyW:true});}")
chk('the Barrier breaks the target', until(pg, "()=>__dbg().SB.targets[0].on", 8000))
pg.evaluate("()=>__keys({KeyW:false})")
pg.evaluate("j=>__sbStart(j)", {'width': 9, 'pieces': [{'t': 'straight', 'len': 300}], 'objects': []})   # loaded again within the halves' three seconds
ticks(pg, 0.3)
left = pg.evaluate("()=>{var S=__T().scene;return __tgH.filter(function(m){var o=m;while(o){if(o===S)return true;o=o.parent;}return false;}).length;}")
chk('no halves of the old target are left in the scene', left == 0, left)
chk_errors(g); done(g)
