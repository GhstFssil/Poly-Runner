# Save to Game saves the runner, not the preview: saved while the Drift preview leans her over, or while the Pyrarmor / Wall Climb preview shows Brass's armor,
# the model stands upright and carries no armor pieces (the game adds its own); the preview keeps showing them afterwards
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
D="document.getElementById('rigHost').__rigdbg()"
g=Rig(w=900,h=640,draw=False); g.open()
# the saved model is read back as the game's loader reads it, in place of handing it to the game
g.ev("""()=>{var h=document.getElementById('rigHost');h.__save=function(buf,json,done){new THREE.GLTFLoader().parse(buf,'',function(f){var tilt=0,armor=0;
  f.scene.traverse(function(o){if(o.userData&&o.userData.pyr)armor++;if(o.userData&&o.userData.slideHold)tilt=2*Math.asin(Math.min(1,Math.abs(o.quaternion.z)))*180/Math.PI;});
  window.__saved={tilt:tilt,armor:armor};done('ok');});};}""")
def saved():
    g.ev("()=>{window.__saved=null}"); g.save()
    until(g.pg, "()=>!!window.__saved", 20000)
    return g.ev("window.__saved")
g.click('#modes2 [data-m="drift"]')
lean=lambda: g.ev("()=>-%s.rigRoot.rotation.z*180/Math.PI"%D)
chk('the Drift preview leans her', lean()>1, lean())
s=saved()
chk('saved from the Drift preview, the model stands upright', s and s['tilt']<0.01, s)
chk('the preview still leans', lean()>1, lean())
g.click('#modes [data-m="run"]')
g.click('#pages button[data-pg="brass"]')
arm=lambda: g.ev("()=>{var n=0;%s.rigRoot.traverse(function(o){if(o.userData&&o.userData.pyr&&o.visible)n++;});return n}"%D)
for mode,name in (('bArmor','Pyrarmor'),('bClimb','Wall Climb')):
    g.click('#modes2 button[data-m="%s"]'%mode)
    chk(name+': the preview wears the armor', arm()==6, arm())
    s=saved()
    chk('saved from the %s preview, the model carries no armor'%name, s and s['armor']==0, s)
    chk(name+': the preview still wears it', arm()==6, arm())
chk_errors(g, 'GPU stall')
done(g)
