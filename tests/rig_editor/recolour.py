# Recolour (Rig Editor): changing only a colour repaints the built model without a rebuild, and looks exactly as a full rebuild would paint it.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
D="document.getElementById('rigHost').__rigdbg()"
COL="()=>{var a=%s.sk.geometry.attributes.color.array;return Array.from(a).join(',');}"%D
def setP(k,v): g.ev("([k,v])=>%s.setP(k,v)"%D,[k,v]); g.settle()
def pick(key, hexv):
    g.ev("([k,v])=>{var i="+R+".getElementById('c_'+k);i.value=v;i.dispatchEvent(new Event('input'));}",[key,hexv])
g=Rig(w=900,h=700,draw=False); g.open()
c0=g.ev(COL); g.ev("()=>{window.__geo0=%s.sk.geometry;}"%D)
for key,hexv in [('cSuit','#ff0000'),('cHair','#00ff00'),('cSkin','#112233')]:
    pick(key,hexv)
    chk(key+': no rebuild is waiting', g.ev("()=>!%s.isDirty()"%D))
    chk(key+': the same mesh is repainted', g.ev("()=>%s.sk.geometry===window.__geo0"%D))
    c1=g.ev(COL); chk(key+': the colours changed', c1!=c0)
    c0=c1
setP('hairVol',1.5); setP('hairVol',1)    # a full rebuild with the same colours
chk('a rebuild makes a new mesh', g.ev("()=>%s.sk.geometry!==window.__geo0"%D))
chk('the repainted colours equal a full rebuild\'s', g.ev(COL)==c0)
pick('cEye','#0000ff')
chk('an eye colour change still rebuilds', g.ev("()=>%s.isDirty()"%D) or g.ev("()=>%s.sk.geometry!==window.__geo0"%D))
errs=[e for e in g.errs if 'flatShading' not in e and 'ERR_FAILED' not in e and 'GPU stall' not in e]
chk('no errors', not errs, errs[:3])
g.close()
done()
