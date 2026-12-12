# Save to Game, broken data: a broken build is turned away and the game keeps its Molly; a browser holding that broken model and out-of-range stats opens with the built-in Molly and every stat held to its limit
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
D="document.getElementById('rigHost').__rigdbg()"
TURNED='This build could not be loaded into the game, so the game keeps the Molly it had.'
IGNORE=('GPU stall','Molly model turned away')
def molly(g): return json.loads(g.ev("JSON.stringify(__molly())"))
def whole(m, verts): return m['on'] and m['nan']==0 and all(x is not None for x in m['bb']) and m['verts']==verts

g=Rig(draw=False); g.open()
m0=molly(g)
g.ev("window.__cap=null;(function(){var h=document.getElementById('rigHost'),s=h.__save;h.__save=function(b,j,d){window.__cap=b;return s(b,j,d)}})()")
g.ev(D+".setP('Foot.len',0)"); until(g.pg, "()=>!%s.isDirty()"%D)
g.click('#exportGlb')
chk('a broken build (foot length 0, forced past its limit) is turned away', until(g.pg, "s=>(%s.textContent||'').indexOf(s)>=0"%g.q('#status'), 20000, TURNED), g.status())
m=molly(g)
chk('the game keeps the Molly it had', whole(m, m0['verts']), m)
chk('the broken build was the one offered', until(g.pg, "()=>window.__cap!==null", 3000))
bad64=g.ev("(function(){var u=new Uint8Array(window.__cap),t='';for(var i=0;i<u.length;i+=0x8000)t+=String.fromCharCode.apply(null,u.subarray(i,i+0x8000));return btoa(t)})()")
DEF=json.loads(g.ev("JSON.stringify(%s.DEF)"%D))
chk_errors(g, *IGNORE)
g.close()

bad={'Foot.len':0,'sides':1e7,'m.slide.3.t':0.05,'cSuit':'xyz','barrier.radius':0,'m.drift.rate':-9,'stat.hearts':500,'barrier.cBody':'nope'}
g=Rig(draw=False, storage={'runnerRig2':json.dumps(bad),'mollyGlb':bad64})
until(g.pg, "()=>__molly().stored===0", 15000)   # the stored model is tried first and turned away a moment later (molly.js: mollyLoad's fallback)
m=molly(g)
chk('a browser holding the broken model starts with the built-in Molly', whole(m, m0['verts']) and m['stored']==0, m)
chk('the game\'s hearts are held at 12', g.ev("document.getElementById('hearts').children.length")==12)
g.open()
held={'Foot.len':0.5,'sides':48,'m.slide.3.t':0.37,'cSuit':DEF['cSuit'],'barrier.radius':0.2,'m.drift.rate':0.1,'stat.hearts':12,'barrier.cBody':DEF['barrier.cBody']}   # v213's limits
got={k:g.P(k) for k in held}
chk('the editor holds each stored stat to its limit (bad colours: the default)', got==held, {k:got[k] for k in held if got[k]!=held[k]})
mm=g.mesh()
chk('and builds her without broken points', mm['nan']==0 and mm['wnan']==0, mm)
chk_errors(g, *IGNORE)
done(g)
