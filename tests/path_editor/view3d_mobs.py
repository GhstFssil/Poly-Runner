# Path Editor 3D View: the layout's own minions, Big Minions and Roost Gazers stand on their stamps, and none are left over
# from the layout last played in the Sandbox (they used to float where that layout had put them, under Oceana's sea)
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import sys, os
from rig import *
g=Rig(w=1600,h=900,draw=False); pg=g.pg
S="document.getElementById('peHost').shadowRoot"
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
SHOWN="""()=>__mobs().filter(function(e){return e.sbp&&e.g.visible&&!e.dead;}).map(function(e){return [e.g.position.x,e.g.position.z,e.big?'bigminion':e.gz?'gazer':'minion'];})"""
STAMPS="""()=>{var B=__dbg().SB;return B.minions.map(function(m){return [m[0],m[1],'minion'];}).concat(B.bigs.map(function(m){return [m.x,m.z,'bigminion'];}),B.gazers.map(function(m){return [m.x,m.z,'gazer'];}));}"""
def match(shown, stamps):
    left=list(stamps); stray=[]
    for s in shown:
        hit=[t for t in left if t[2]==s[2] and abs(t[0]-s[0])<0.5 and abs(t[1]-s[1])<0.5]
        if hit: left.remove(hit[0])
        else: stray.append(s)
    return stray, left
pg.click('#bDevT'); pg.click('#dtPath'); pg.wait_for_timeout(2000)
g.ev(S+".getElementById('peL1').click()"); pg.wait_for_timeout(1500)
g.ev(S+".getElementById('pePlay').click()"); pg.wait_for_timeout(2500)   # Grass Canyon in the Sandbox places its minions
gc=pg.evaluate(SHOWN); print('Grass Canyon run: mobs shown', len(gc))
g.ev("(function(){var h=document.getElementById('peHost');h.hidden=false;h.__pe.size();})()"); pg.wait_for_timeout(800)
g.ev(S+".getElementById('peL2').click()"); pg.wait_for_timeout(1500)
g.ev(S+".getElementById('pe3D').click()"); pg.wait_for_timeout(2500)
shown=pg.evaluate(SHOWN); stamps=pg.evaluate(STAMPS)
stray, missing=match(shown, stamps)
print('Oceana Crags: stamps', len(stamps), '| shown', len(shown))
chk('no leftover mobs from the last Sandbox run', not stray, stray[:5])
chk('every minion, Big Minion and Roost Gazer stamp is shown (pools allowing)', not missing or len(shown)>=58, missing[:5])
st=g.ev("__dbg().playing"); chk('the game stays paused', not st)
# an edit rebuilds: still matching
g.ev("(function(){var H=document.getElementById('peHost');var j=JSON.parse(H.__pe.json());j.width=(j.width||9)+1;H.__pe.load(j);})()"); pg.wait_for_timeout(2000)
stray, missing=match(pg.evaluate(SHOWN), pg.evaluate(STAMPS)); chk('after an edit, still on their stamps', not stray and not missing, (stray[:3], missing[:3]))
# 3D View off: she is back at the start with the layout's mobs, paused
g.ev(S+".getElementById('pe3D').click()"); pg.wait_for_timeout(800)
stray, missing=match(pg.evaluate(SHOWN), pg.evaluate(STAMPS)); chk('3D View off: mobs still the layout\'s own', not stray, stray[:3])
errs=[e for e in g.errs if 'flatShading' not in e and 'ERR_FAILED' not in e and 'GL Driver' not in e and 'GPU stall' not in e]
chk('no errors', not errs, errs[:4])
print('ALL PASS' if ok else 'SOME FAILED')
g.close()
