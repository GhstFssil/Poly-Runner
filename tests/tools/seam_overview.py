# Seam overview (tool): Molly at rest and running, from four sides, with the count of see-inside pixels; writes a contact sheet to /tmp/polyrun-work/shots/
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from rig_visual import *
g=V()
items=[]
for m,ph in [('rest',None),('run',0.25)]:
    g.mode(m,ph); g.fix()
    for v,dist in [('front',4.6),('left',4.6),('back',4.6),('fl',4.6)]:
        g.cam([0,0.9,0],v,dist); im=g.grab(640); items.append(('%s %s  see-inside px %d'%(m,v,greens(im)),im))
print(sheet(items,4,384,'/tmp/polyrun-work/shots/seam_overview.png'))
print([e for e in g.errs if 'flatShading' not in e and 'ERR_FAILED' not in e][:5]); g.close()
