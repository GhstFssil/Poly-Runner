# Rig Editor screen widths: on a phone or tablet width the panel sits under the preview, on a desktop width beside it, and the page never scrolls sideways
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
BOX="(function(){var H=document.getElementById('rigHost'),R=H.shadowRoot,a=R.querySelector('aside').getBoundingClientRect(),s=R.querySelector('#stageWrap').getBoundingClientRect();return {a:[a.left,a.top,a.width,a.height],s:[s.left,s.top,s.width,s.height],scroll:H.scrollWidth,host:H.clientWidth}})()"
os.makedirs('/tmp/polyrun-work/shots', exist_ok=True)
errs=[]
for w,h,stacked in [(400,800,True),(820,900,True),(1280,800,False)]:
    g=Rig(w=w,h=h); g.ev('window.__noRender=true'); g.open()
    until(g.pg, "()=>{var a=document.getElementById('rigHost').shadowRoot.querySelector('aside');return a&&a.getBoundingClientRect().width>0}", 5000)
    b=g.ev(BOX); a,s=b['a'],b['s']
    if stacked: chk('%d wide: the panel is under the preview, full width'%w, a[1]>=s[1]+s[3]-1 and abs(a[2]-w)<=1 and abs(s[2]-w)<=1, b)
    else: chk('%d wide: the panel is beside the preview'%w, a[0]>=s[0]+s[2]-1 and a[0]+a[2]<=w+1 and a[1]<=s[1]+1, b)
    chk('%d wide: no sideways scroll'%w, b['scroll']<=b['host'], b)
    g.pg.screenshot(path='/tmp/polyrun-work/shots/rig_layout_%d.png'%w)
    errs+=page_errors(g, 'GPU stall'); g.close()
chk('no page errors', not errs, errs[:3])
done()
