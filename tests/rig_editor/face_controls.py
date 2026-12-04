# Face controls (Rig Editor): Iris Spacing / Height, Pupil Width / Height, Nose Width / Length / Depth / Height, and each mouth corner's own raise and out.
# Each changes the drawn face (or, for the nose, the Head part); a left mouth corner changes only her left half of the face canvas (+x, the canvas's right half).
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import sys, os
from rig import *
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
D="document.getElementById('rigHost').__rigdbg()"
# the face canvas's alpha+colour sums, split into its left and right halves
SHEET="()=>{var c=%s.faceSheet(),W=c.width,d=c.getContext('2d').getImageData(0,0,W,W).data,s=[0,0];for(var i=0;i<d.length;i+=4){var x=(i/4)%%W;s[x<W/2?0:1]+=d[i]*3+d[i+1]*5+d[i+2]*7+d[i+3];}return s;}"%D
HEAD="()=>{var d=%s,p=d.sk.geometry.attributes.position.array,s=0;for(var v=0;v<p.length;v+=3)s+=Math.abs(p[v])*1.3+p[v+1]*1.7+p[v+2]*2.9;return [p.length,Math.round(s*1e4)]}"%D
def setP(k,v,w=900): g.ev("([k,v])=>%s.setP(k,v)"%D,[k,v]); g.pg.wait_for_timeout(w)
g=Rig(w=900,h=700); g.open()
dp=g.ev("()=>{var d=%s;return ['irisX','irisY','pupilW','pupilH','noseW','noseL','noseD','noseY','cornerUpL','cornerUpR','cornerOutL','cornerOutR'].map(function(k){return d.DEF['face.'+k]})}"%D)
chk('defaults keep the old look', dp==[0,0,.34,.62,1,1,1,0,0,0,0,0], dp)
rows=g.ev("()=>['irisX','pupilW','noseD','cornerUpL','cornerOutR'].map(function(k){return !!%s.querySelector('#s_face_'+k)})"%R)
chk('the new rows are in the panel', all(rows), rows)
s0=g.ev(SHEET)
for k,v in [('irisX',.6),('irisY',-.4),('pupilW',.6),('pupilH',.3)]:
    setP('face.'+k,v,50); s=g.ev(SHEET); chk(k+' changes both eyes', s[0]!=s0[0] and s[1]!=s0[1], (s0,s)); setP('face.'+k,g.ev("()=>%s.DEF['face.%s']"%(D,k)),50)
def near(a,b): return abs(a-b)<=.002*max(a,b)
for k,v in [('cornerUp',.8),('cornerOut',.8),('cornerOut',-.8)]:
    setP('face.%sL'%k,v,50); sl=g.ev(SHEET); setP('face.%sL'%k,0,50); setP('face.%sR'%k,v,50); sr=g.ev(SHEET); setP('face.%sR'%k,0,50)
    chk('%s %s: left and right mirror each other, each changing its own side most'%(k,v), sl!=s0 and near(sl[1],sr[0]) and near(sl[0],sr[1]) and abs(sl[1]-s0[1])>abs(sl[0]-s0[0]), (s0,sl,sr))
chk('back to defaults draws the same', g.ev(SHEET)==s0)
setP('face.noseW',1); h0=g.ev(HEAD)
for k,v in [('noseW',1.8),('noseL',1.6),('noseD',.5),('noseY',1.2)]:
    setP('face.'+k,v); h=g.ev(HEAD); chk(k+' reshapes the nose', h[0]==h0[0] and h[1]!=h0[1], (h0,h)); setP('face.'+k,g.ev("()=>%s.DEF['face.%s']"%(D,k)))
chk('nose back to defaults', g.ev(HEAD)==h0)
m=g.mesh(); chk('mesh sound', m['nan']==0 and m['wnan']==0, m)
errs=[e for e in g.errs if 'flatShading' not in e and 'ERR_FAILED' not in e and 'GPU stall' not in e]
chk('no errors', not errs, errs[:3])
g.close()
print('ALL PASS' if ok else 'SOME FAILED'); sys.exit(0 if ok else 1)
