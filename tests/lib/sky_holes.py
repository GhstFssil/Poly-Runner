# Sky holes: render a view from the game's scene with the sky painted magenta and count the sky pixels that have ground or rock above them in their column (a gap or seam), so seam checks share one probe
import base64, io
from PIL import Image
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
def sky_holes(pg, eye, at):
    """The count of sky pixels under something, seen from eye (x, y, z) looking at at (x, y, z); the page must have __T()."""
    return holes(pg.evaluate(SHOT, [list(eye), list(at)]))
