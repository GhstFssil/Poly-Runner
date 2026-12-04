# Rig Editor Controls column (stage 5, 2026-12-01): always shown left of the preview, listing every control and shortcut; the preview keeps its room;
# hidden on a phone-width screen; the Mobs page shows only the view controls
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import sys, os
from rig import *
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
g=Rig(w=1400,h=850); g.open()
t=g.ev("()=>{var k=%s.querySelector('#keys');return k?k.textContent:''}"%R)
for want in ('Undo','Redo','Right side mirrors the left','Left side mirrors the right','Stop Add Lock','Add Lock','root dot','delete the lock','Turn the view','Pan','Zoom','add a point','delete it','draw its shape'):
    chk('lists: '+want, want in t)
r=g.ev("()=>{var k=%s.querySelector('#keys').getBoundingClientRect(),s=%s.querySelector('#stage').getBoundingClientRect();return [k.left,k.right,s.left,s.width]}"%(R,R))
chk('left of the preview, which keeps its room', r[1]<=r[2]+1 and r[3]>600, r)
g.click('#pages button[data-pg="mobs"]',1500)
chk('Mobs page: only the view controls', g.ev("()=>getComputedStyle(%s.querySelector('#keys .kRig')).display"%R)=='none')
g.close()
g=Rig(w=420,h=800,draw=False); g.open()
chk('hidden on a phone-width screen', g.ev("()=>getComputedStyle(%s.querySelector('#keys')).display"%R)=='none')
g.close()
print('ALL PASS' if ok else 'SOME FAILED')
