# Cave mouth: where a cave goes into a hill, the Ground Chunks' triangles across its opening are left out (they are there without the cave), and she runs straight in under the hill
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import sys

from rig import *
html=sys.argv[1] if len(sys.argv)>1 else HTML
g=Rig(w=480,h=320,draw=False,html=html); pg=g.pg
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
# Ground Chunk triangles whose centre is in a box: |x - b0| < b1, b3 < z < b2, b4 < y < b5
TRI="""b=>{var T=__T(),n=0,v=new T.THREE.Vector3();T.scene.traverse(function(o){if(!o.userData||o.userData.ci===undefined||!o.geometry)return;var p=o.geometry.attributes.position,ix=o.geometry.index,m=ix?ix.count:p.count;for(var i=0;i<m;i+=3){var cx=0,cy=0,cz=0;for(var k=0;k<3;k++){var j=ix?ix.getX(i+k):i+k;v.fromBufferAttribute(p,j).applyMatrix4(o.matrixWorld);cx+=v.x/3;cy+=v.y/3;cz+=v.z/3;}if(Math.abs(cx-b[0])<b[1]&&cz<b[2]&&cz>b[3]&&cy>b[4]&&cy<b[5])n++;}});return n}"""
HILL={'type':'hill','id':2,'x':0,'z':-150,'radius':60,'height':20}   # its face at z -110 stands 5 high: inside the opening
CAVE={'type':'cave','id':1,'s':110,'u':0,'rot':0,'shape':'rect','width':10,'height':8,'angle':0,'depth':80}
def load(objs):
    pg.evaluate("j=>__sbStart(j)",{'width':12,'pieces':[{'t':'straight','len':600}],'objects':objs}); ticks(pg, 0.3)
    pg.evaluate("__chunks(__dbg().x,__dbg().z)")
load([HILL,CAVE])
cy=pg.evaluate("__dbg().SB.caves[0].end.y"); X=pg.evaluate("__L3X()")   # cy: the tunnel's middle (8 high: floor cy-4, roof cy+4)
box=[X,3.5,-110,-122,cy-3.7,cy+3.9]   # the first 12 of the tunnel, a little inside its walls, floor and roof
n_cave=pg.evaluate(TRI,box)
pg.evaluate("()=>{window.__tr=[];(function f(){var d=__dbg();__tr.push([d.z,d.y]);if(__tr.length<400)requestAnimationFrame(f)})();__pos(0,0,-80);__st({vy:0,speed:20,heading:0,yaw:0});__keys({KeyW:true,w:true,ArrowUp:true})}")
until(pg, "()=>__dbg().z<-140||__tr.length>=400", 30000); pg.evaluate("__keys({KeyW:false,w:false,ArrowUp:false})")
tr=pg.evaluate("__tr"); z=tr[-1][0]; top=max(y for zz,y in tr if zz<-112) if any(zz<-112 for zz,y in tr) else None
load([HILL])
n_plain=pg.evaluate(TRI,box)
chk('without the cave the hill\'s ground fills the opening (%d triangles)'%n_plain, n_plain>5)
chk('with the cave none are left across its opening (%d)'%n_cave, n_cave==0)
chk('she runs straight in: 30 into the tunnel (z %.1f)'%z, z<-140)
chk('inside, under its roof, not over the hill (highest %s, roof %.1f)'%(top,cy+4), top is not None and top<cy+4)
done(g)
