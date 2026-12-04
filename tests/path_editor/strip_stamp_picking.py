# Path Editor: a strip stamp (here a wide Wind) is picked only inside its outline: not past its ends by its half width (the old round reach), not beside it; a bent one is picked along its arc
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import sys, os, json, re
from playwright.sync_api import sync_playwright
src=open('/home/claude/poly-runner/path-editor.html').read()
assert src.count('  function pick(wx, wz) {')==1
os.makedirs('/tmp/polyrun-work/t', exist_ok=True)
open('/tmp/polyrun-work/t/pe_hit.html','w').write(src.replace('  function pick(wx, wz) {','  window.__pick = function (x, z) { return pick(x, z); };\n  function pick(wx, wz) {'))
W=lambda i,x,z,bend: {'type':'wind','id':i,'x':x,'z':z,'rot':0,'length':100,'bend':bend,'width':400,'height':50,'blowDir':'strip','strength':10,'topSpeed':70}
J={'width':9,'pieces':[{'t':'straight','len':50}],'objects':[W(1,0,-1000,0),W(2,3000,-1000,90)]}
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':900}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:200])); pg.route('**/fonts.*/**',lambda r:r.abort())
    pg.goto('file:///tmp/polyrun-work/t/pe_hit.html'); pg.wait_for_timeout(1200)
    pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}",json.dumps(J)); pg.wait_for_timeout(300)
    out=json.loads(pg.evaluate("document.getElementById('json').value"))
    w1=[o for o in out['objects'] if o['id']==1][0]; x0,z0=w1.get('x',0),w1.get('z',0)
    pk=lambda x,z: pg.evaluate("([x,z])=>window.__pick(x,z)",[x,z])
    i1=pk(x0, z0-50)
    chk('middle picks it', i1>=0, i1)
    chk('150 past its far end: not picked', pk(x0, z0-250)<0)
    chk('150 behind its start: not picked', pk(x0, z0+150)<0)
    chk('just inside the side edge picked', pk(x0+195, z0-50)==i1)
    chk('just outside the side edge not picked', pk(x0+215, z0-50)<0)
    import math
    w2=[o for o in out['objects'] if o['id']==2][0]; x2,z2=w2.get('x',0),w2.get('z',0)
    R=100/(math.pi/2); t=math.pi/4   # halfway along a 90-degree bend from heading 0: centre of the arc at (x+R, z)
    mx,mz=x2+R-math.cos(t)*R, z2-math.sin(t)*R
    chk('bent strip: middle of its arc picked', pk(mx,mz)>=0)
    chk('bent strip: far from the arc not picked', pk(x2-400, z2-200)<0)
    print('errors',errs); b.close()
print('ALL PASS' if ok else 'SOME FAILED')
