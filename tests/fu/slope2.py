# Relative Slope Check: open ground is too steep when it is more than CLIMB_SLOPE's angle (~46 deg) steeper than the slope she is
# running on; slower than 10 Zips, or landing, it is judged against level ground (as before).
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from righ import *
g=Rig(w=480,h=320,draw=False); pg=g.pg; ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
HILL={'version':2,'width':9,'terrain':'grass','pieces':[{'len':400}],'objects':[{'type':'start','id':1,'s':10,'u':0},{'type':'hill','id':2,'x':120,'z':-200,'radius':40,'height':60}]}
pg.evaluate("j=>__sbStart(j)", HILL); pg.wait_for_timeout(1500); X=pg.evaluate("__L3X()")
pg.evaluate("document.getElementById('dvinvBtn').click()")
# the hill's peak, then walk out from it (+x) to the first spot 60 degrees steep
cx,cz=None,None; best=-1e9
for dx in range(-60,61,4):
    for dz in range(-60,61,4):
        h=pg.evaluate("a=>__gH(a[0],a[1])",[X+120+dx,-200+dz])
        if h>best: best=h; cx,cz=X+120+dx,-200+dz
spot=None
for r in [i*0.5 for i in range(1,120)]:
    gr=pg.evaluate("a=>__grad(a[0],a[1])",[cx+r,cz])
    if gr[3] and not gr[2] and math.hypot(gr[0],gr[1])>math.tan(math.radians(60)): spot=(cx+r,cz,gr); break   # 60 deg or more: she stays on ground too steep from level for a while running up it
chk('found open ground too steep from level', spot is not None, spot and 'at r=%.1f, %.0f deg'%(spot[0]-cx, math.degrees(math.atan(math.hypot(spot[2][0],spot[2][1])))))
if spot:
    x,z,(gx,gz,_,_)=spot
    K=math.tan(math.atan(math.hypot(gx,gz))-math.radians(30))/math.hypot(gx,gz)
    chk('flat reference: too steep', pg.evaluate("a=>__steep(a[0],a[1],0,0)",[x,z]))
    chk('its own slope as reference: not too steep', not pg.evaluate("a=>__steep(a[0],a[1],a[2],a[3])",[x,z,gx,gz]))
    chk('a slope 30 deg gentler, same way: not too steep', not pg.evaluate("a=>__steep(a[0],a[1],a[2],a[3])",[x,z,gx*K,gz*K]))
    chk('the same slope facing the other way: too steep', pg.evaluate("a=>__steep(a[0],a[1],a[2],a[3])",[x,z,-gx,-gz]))
    # in play: on that spot running up the hill at 15 Zips; the slope she is on (sgx, sgz) is that slope, or level ground
    def run(spd, ref):
        h=pg.evaluate("a=>__gH(a[0],a[1])",[x,z])
        pg.evaluate("a=>{__pos(a[0],a[1],a[2]);__st({speed:a[3],vy:0,heading:Math.PI/2,yaw:Math.PI/2});__sg(a[4],a[5]);}",[x,h,z,spd*2,gx*ref,gz*ref])
        pg.wait_for_timeout(16); s=pg.evaluate("__state()"); return s['grounded']
    onit=[run(15,1) for i in range(3)]; flat=[run(15,0) for i in range(3)]; slow=[run(0,1) for i in range(3)]
    print('  grounded one frame on: 15 Zips from that slope',onit,' 15 Zips from level',flat,' standing',slow)
    chk('15 Zips, already on that slope: keeps her footing', all(onit))
    chk('15 Zips, coming from level ground: loses her footing', not any(flat))
    chk('standing still on it: loses her footing (judged against level ground)', not any(slow))
print('ALL PASS' if ok else 'SOME FAILED'); g.close()
