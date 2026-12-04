# Loop import: a layout whose stamps' After links form a loop loads whole, without hanging or throwing
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import json
from playwright.sync_api import sync_playwright
def lay(objs): return {"version":2,"width":9,"pieces":[{"len":200}],"objects":objs}
CASES={
 'cave2':[{"type":"cave","id":1,"x":0,"z":-50,"after":2},{"type":"cave","id":2,"x":0,"z":-80,"after":1}],
 'ledge2':[{"type":"ledge","id":1,"x":0,"z":-50,"after":2,"length":40},{"type":"ledge","id":2,"x":0,"z":-80,"after":1,"length":40}],
 'cave3':[{"type":"cave","id":1,"x":0,"z":-50,"after":3},{"type":"cave","id":2,"after":1},{"type":"cave","id":3,"after":2}],
}
bad=[]
with sync_playwright() as p:
    b=p.chromium.launch(); 
    for name,objs in CASES.items():
        pg=b.new_page(viewport={'width':1400,'height':900}); pg.route('**/fonts.*/**',lambda r:r.abort())
        errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:200])); pg.on('dialog',lambda d:d.accept())
        pg.goto(PE_URL); pg.wait_for_timeout(1000)
        pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}",json.dumps(lay(objs))); pg.wait_for_timeout(400)
        msg=pg.evaluate("document.getElementById('msg').textContent"); n=len(json.loads(pg.evaluate("document.getElementById('json').value")).get('objects',[]))
        chk('%s: loaded with every stamp'%name, msg.startswith('Loaded') and n==len(objs), (msg,n))
        chk('%s: no page errors'%name, not errs, errs[:2])
        pg.close()
done()
