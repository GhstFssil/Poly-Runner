# Height With Others, Additive and Independent: an Additive hill stacks on the hill it crosses (heights add), an Independent one keeps its own height (the taller of the two shows); Crags likewise on a hill
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from build import *
from check import *
import math

from rig import *
def sm(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def hill(x,z,r,h,d): return h*(1-sm(d/r)) if d<r else 0
BIG=(80,-215,40,20)                     # the hill the second one crosses: x, z, radius, height
def lay(mode, top):
    objs=[{'type':'start','id':9,'s':5,'u':0},{'type':'hill','id':1,'x':BIG[0],'z':BIG[1],'radius':BIG[2],'height':BIG[3]}]
    if top:
        if mode: top=dict(top,heightMode=mode)
        objs.append(top)
    return {'version':2,'width':9,'pieces':[{'len':600}],'objects':objs}
g=Rig(draw=False)
def ground(j,pts):                      # the ground (no ledges) at each point, in Sandbox coordinates
    g.ev("j=>__sbStart(j)",j); ticks(g.pg, 0.3)
    X=g.ev("__L3X()")
    return g.ev("p=>p.map(q=>__l3m(q[0],q[1]))",[[X+a,b] for a,b in pts])
SMALL={'type':'hill','id':2,'x':80,'z':-240,'radius':30,'height':10}
pts=[(80,-240),(80,-225),(80,-255),(100,-240)]
want_big=[hill(*BIG[:3],BIG[3],math.hypot(a-BIG[0],b-BIG[1])) for a,b in pts]
want_small=[hill(80,-240,30,10,math.hypot(a-80,b+240)) for a,b in pts]
for mode,name in [(None,'Additive (default)'),('additive','Additive')]:
    for (a,b),y,w1,w2 in zip(pts,ground(lay(mode,SMALL),pts),want_big,want_small):
        chk('%s hill at (%d,%d): %.3f == %.3f + %.3f (heights add)'%(name,a,b,y,w1,w2), abs(y-(w1+w2))<0.02)
for (a,b),y,w1,w2 in zip(pts,ground(lay('independent',SMALL),pts),want_big,want_small):
    chk('Independent hill at (%d,%d): %.3f == the taller of %.3f, %.3f'%(a,b,y,w1,w2), abs(y-max(w1,w2))<0.02)
# Crags on a wide, tall hill: Independent crags lower than the hill leave it as it is; Additive ones stand on it
WIDE={'type':'hill','id':1,'x':-120,'z':-300,'radius':80,'height':30}
CR={'type':'crag','id':4,'x':-120,'z':-300,'radius':20,'count':6}
grid=[(-120+dx,-300+dz) for dx in range(-20,21,4) for dz in range(-20,21,4)]
def layC(mode):
    j=lay(None,None); j['objects'][1]=dict(WIDE); c=dict(CR)
    if mode: c['heightMode']=mode
    j['objects'].append(c); return j
j0=lay(None,None); j0['objects'][1]=dict(WIDE)
base=ground(j0,grid); add=ground(layC(None),grid); ind=ground(layC('independent'),grid)
rise=max(a-b for a,b in zip(add,base))
chk('Additive Crags stand on the hill (up to %.2f above it)'%rise, rise>2)
dev=max(abs(a-b) for a,b in zip(ind,base))
chk('Independent Crags under the hill\'s height leave it unchanged (biggest change %.3f)'%dev, dev<0.02)
done()
