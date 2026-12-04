# Sunset Hill (ground 'sunset'): slopes from almost flat to about 45 degrees, every spoke meets at the summit; ravines cut through a path; trees below the treeline only, about one per 1,000 square tiles
# ravines exist and cut through a path instead of bridging it; the terrain's own trees grow below the treeline and none above it. About one tree per 1,000 square tiles (4,000 square units).
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import sys

from rig import *
html = sys.argv[1] if len(sys.argv) > 1 else HTML
g = Rig(w=480, h=320, draw=False, html=html); pg = g.pg
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
J = {'width': 9, 'terrain': 'sunset', 'pieces': [{'t': 'straight', 'len': 6000}], 'objects': []}
pg.evaluate("j=>__sbStart(j)", J); ticks(pg, 1.5)
r = pg.evaluate("""()=>{var A=[],rv=0,n=0,e=5,tops=[];
  for(var a=0;a<12;a++)tops.push(__shDbg(30*Math.cos(a/2),-9000+30*Math.sin(a/2))[0]);
  for(var x=-8000;x<=8000;x+=131)for(var z=-17000;z<=1000;z+=131){if(Math.hypot(x,z+9000)>8800)continue;n++;
    var q=__shDbg(x,z);if(q[2]>0&&q[2]<100||Math.abs(__shDbg(x+e,z)[2]-q[2])+Math.abs(__shDbg(x,z+e)[2]-q[2])>0){n--;continue;}   // the island's rise is part of its ravines' inner walls, which are cliffs like any ravine's
    var gx=(__shDbg(x+e,z)[0]-q[0])/e,gz=(__shDbg(x,z+e)[0]-q[0])/e;A.push(Math.atan(Math.hypot(gx,gz))*180/Math.PI);if(q[1]>0)rv++;}
  A.sort((a,b)=>a-b);
  var cut=0;for(var z=-200;z>-6000;z-=3){var d=__shDbg(0,z);if(d[1]>30){cut=Math.max(cut,d[0]-__gh(0,z));}}
  return {tmin:Math.min(...tops),tmax:Math.max(...tops),p5:A[Math.floor(A.length*.05)],p95:A[Math.floor(A.length*.95)],max:A[A.length-1],rav:rv/n,cut:cut}}""")
low = pg.evaluate("()=>__treeDbg(0,-400)"); high = pg.evaluate("()=>__treeDbg(0,-8000)")
errs = [e for e in g.errs if 'flatShading' not in e and 'ERR_FAILED' not in e and 'GL Driver' not in e]
g.close()
chk('every spoke meets at the summit', abs(r['tmax'] - r['tmin']) < 1, '%.0f-%.0f' % (r['tmin'], r['tmax']))
chk('slopes from almost flat to about 45 degrees', r['p5'] < 5 and 35 < r['p95'] < 45 and r['max'] < 47, 'p5 %.1f p95 %.1f max %.1f' % (r['p5'], r['p95'], r['max']))
chk('ravines cover 3-20% of the hill', 0.03 < r['rav'] < 0.2, '%.1f%%' % (100 * r['rav']))
chk('a ravine cuts through the path', r['cut'] > 30, '%.0f' % r['cut'])
chk('about one tree per 4,000 square units below the treeline, none above', 400 < low[0] < 750 and high[0] == 0, (low[0], high[0]))
chk('no page errors', not errs, errs[:3])
done()
