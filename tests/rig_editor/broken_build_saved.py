# Broken build saved: Save to Game stores every mesh size within the browser's quota, and a build that can't load (Foot length 0, scale 0, a 0-length clip) leaves the game's Molly as it was
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g=Rig(draw=False); g.open()
def save(label):
    g.ev(g.q('#status')+".textContent=''"); g.click('#exportGlb', 0); until(g.pg, "()=>/Saved\\.|could not/.test(%s.textContent)"%g.q('#status'), 20000)
    m=json.loads(g.ev("JSON.stringify(__molly())"))
    print(label,'| status:',g.status(),'| verts',m['verts'],'stored chars',m['stored'],'on',m['on'],'nan',m['nan'],'bb',m['bb'])
    return g.status(),m
prev=None
print('quota probe:', g.ev("""()=>{var n=0,s='x'.repeat(262144);try{for(var i=0;i<200;i++){localStorage.setItem('__q'+i,s);n++;}}catch(e){}for(var i=0;i<n;i++)localStorage.removeItem('__q'+i);return n*262144}"""))
for c in [(8,2),(20,4),(32,4),(40,8)]:
    g.ev("([a,b])=>{var d=document.getElementById('rigHost').__rigdbg();d.setP('sides',a);d.setP('rings',b)}",list(c)); g.pg.wait_for_timeout(1500)
    st,m=save('sides %d rings %d'%c); chk('sides %d rings %d: saved and in the game'%c, st.startswith('Saved') and m['on'] and m['nan']==0 and (prev is None or m['verts']>prev['verts']), (st,m['verts']))
    prev=m
# worst case: a broken build saved to the game
g.ev("()=>{var d=document.getElementById('rigHost').__rigdbg();d.setP('sides',8);d.setP('rings',2);d.setP('Foot.len',0)}"); g.pg.wait_for_timeout(800)
st,m=save('Foot.len 0'); chk('Foot length 0: not loaded, the game keeps its Molly', 'could not be loaded' in st and m['verts']==prev['verts'] and m['on'] and m['nan']==0, st)
g.ev("()=>{var d=document.getElementById('rigHost').__rigdbg();d.setP('Foot.len',27);d.setP('scale',0)}"); g.pg.wait_for_timeout(800)
st,m=save('scale 0'); chk('scale 0: not loaded, the game keeps its Molly', 'could not be loaded' in st and m['verts']==prev['verts'] and m['on'] and m['nan']==0, st)
g.ev("()=>{var d=document.getElementById('rigHost').__rigdbg();d.setP('scale',1);d.setP('runM.dur',0)}"); g.pg.wait_for_timeout(800)
st,m=save('runM.dur 0'); chk('a 0-length run clip: not loaded, the game keeps its Molly', 'could not be loaded' in st and m['verts']==prev['verts'] and m['on'] and m['nan']==0, st)
chk_errors(g, 'Molly model turned away'); done(g)
