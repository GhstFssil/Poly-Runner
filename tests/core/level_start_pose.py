# Level start pose: a layout whose Start Animation is Runner's Pose holds Molly in the pose through the countdown and sends her off at Runner's Pose speed on Go!; one without it leaves her standing
import sys, os, json; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
L={"width":20,"pieces":[{"len":600,"ang":0,"r":640,"dy":0}],"objects":[]}
g=Rig(w=480,h=320,draw=False); pg=g.pg
for anim in ['runner', None]:
    ready(pg); pg.evaluate("j=>localStorage.setItem('polyrunner-last-export',j)", json.dumps(dict(L, startAnim=anim) if anim else L))
    pg.reload(); ready(pg); pg.evaluate("__intro(3)")
    pg.evaluate("document.getElementById('dtSandbox').click(); __pickChar('molly')")
    chk('the layout is playing', until(pg,"()=>__dbg().playing"))
    if anim:
        chk('she waits in the Runner\'s Pose', until(pg,"()=>__intro()[0]>0&&__startPose()>0.9",30000), pg.evaluate("[__intro(),__startPose()]"))
        chk('standing still while it counts', pg.evaluate("__state().speed")<0.01)
        chk('on Go! she is off at 50 Zips', until(pg,"()=>__intro()[0]===0&&__state().speed>90",60000), pg.evaluate("[__intro(),__state().speed]"))
        chk('and rises out of the pose', until(pg,"()=>__startPose()<0.1",30000))
    else:
        chk('without a Start Animation there is no countdown and no pose', pg.evaluate("__intro()[0]===0&&__startPose()<0.1"), pg.evaluate("[__intro(),__startPose()]"))
chk_errors(g); done()
