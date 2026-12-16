# Cave sky: at a cave's mouth the tunnel's lining meets the ground's cut, so no sky shows along the far lip or between the ground and the walls (sky painted magenta, counted where ground or rock is above it)
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import base64, io
from PIL import Image
from check import *
from rig import *
g = Rig(w=480, h=320); pg = g.pg; pg.evaluate("window.__noRender=true")
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
SHOT = """([eye,at])=>{var T=__T(),r=T.renderer,s=T.scene,c=new T.THREE.PerspectiveCamera(55,1.6,0.1,2000);c.position.set(eye[0],eye[1],eye[2]);c.lookAt(at[0],at[1],at[2]);
  var bg=s.background,fg=s.fog,hid=[];s.background=new T.THREE.Color(0xff00ff);s.fog=null;s.children.forEach(function(o){if(o.visible&&o.material&&o.material.side===T.THREE.BackSide){o.visible=false;hid.push(o)}});
  r.setSize(800,500,false);r.render(s,c);var u=r.domElement.toDataURL();s.background=bg;s.fog=fg;hid.forEach(function(o){o.visible=true});return u}"""
def holes(u):
    im = Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB'); px = im.load(); n = 0
    for x in range(im.width):
        seen = False
        for y in range(im.height):
            sky = px[x, y][0] > 240 and px[x, y][1] < 15 and px[x, y][2] > 240
            if not sky: seen = True
            elif seen: n += 1
    return n
for angle in (15, 30, 45, 60):
    cave = {'type': 'cave', 'id': 1, 's': 60, 'u': 0, 'rot': 0, 'shape': 'rect', 'width': 10, 'height': 8, 'angle': angle, 'depth': 60}
    pg.evaluate("j=>__sbStart(j)", {'width': 12, 'pieces': [{'t': 'straight', 'len': 300}], 'objects': [cave]}); ticks(pg, 0.3)
    pg.evaluate("__chunks(__dbg().x,__dbg().z)")
    X = pg.evaluate("__L3X()"); z = pg.evaluate("__dbg().SB.caves[0].S.filter(f=>f.cov)[0].z")
    n = holes(pg.evaluate(SHOT, [[X, 4, z + 8], [X, -1, z - 3]]))
    chk('%d degrees: no sky through the mouth, seen from just in front (%d pixels)' % (angle, n), n < 20, n)
    for name, sure, (ex, ey, ez) in (('from high up', 45, (0, 14, 10)), ('from the side', 30, (9, 6, 6))):   # where the ledge turns into the wall beside it
        if angle == sure:
            n = holes(pg.evaluate(SHOT, [[X + ex, ey, z + ez], [X, -2, z - 2]]))
            chk('%d degrees: no sky on the trench floor %s (%d pixels)' % (angle, name, n), n < 10, n)
chk_errors(g, 'GPU stall'); done(g)
