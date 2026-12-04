# Desktop Backups (Path Editor): with the desktop bridge, Open Latest Backup restores, a backup is sent after 20 s idle with changes; in a plain browser the button stays hidden
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import json,sys
from playwright.sync_api import sync_playwright
J={"version":2,"width":9,"pieces":[{"len":300}],"objects":[{"type":"tree","id":1,"x":10,"z":-20},{"type":"gap","id":2,"x":30,"z":-40,"heading":0,"bend":0,"length":30,"width":15,"ends":"square"}]}
FAKE="""window.__calls=[];window.__latest=%s;window.polyrunner={desktop:true,backup:function(k,t){window.__calls.push([k,t.length]);return Promise.resolve({saved:true})},restore:function(k){return Promise.resolve(k==='layout'?window.__latest:null)}};"""
with sync_playwright() as p:
    b=p.chromium.launch(); 
    # standalone, with the fake bridge
    pg=b.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:200])); pg.route('**/fonts.*/**',lambda r:r.abort())
    pg.add_init_script(FAKE%json.dumps(json.dumps(J)))
    pg.goto(PE_URL); pe_ready(pg)
    chk('with the desktop bridge: Open Latest Backup is shown', pg.evaluate("!document.getElementById('restoreBk').hidden"))
    pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}",json.dumps(J)); frames(pg)
    pg.evaluate("document.getElementById('reset').click()"); frames(pg)
    pg.evaluate("document.getElementById('restoreBk').click()"); until(pg, "()=>document.getElementById('msg').textContent.indexOf('Ctrl+Z')>=0", 5000)
    v=json.loads(pg.evaluate("document.getElementById('json').value")); chk('Open Latest Backup restores the layout and says Ctrl+Z undoes it', len(v['objects'])==2 and 'Ctrl+Z' in pg.evaluate("document.getElementById('msg').textContent"), len(v['objects']))
    chk('no backup before 20 s', pg.evaluate("window.__calls.length")==0)
    until(pg, "()=>window.__calls.length>0", 30000); c=pg.evaluate("window.__calls"); chk('after 21 s idle with changes: one layout backup', len(c)==1 and c[0][0]=='layout' and c[0][1]>100, c)   # the app's own 20 s idle timer
    # no bridge (a plain browser): the button stays hidden and nothing breaks
    q=b.new_page(); q.on('pageerror',lambda e:errs.append(str(e)[:200])); q.route('**/fonts.*/**',lambda r:r.abort()); q.goto(PE_URL); pe_ready(q)
    q.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}",json.dumps(J)); frames(q)
    chk('plain browser: the button stays hidden', q.evaluate("document.getElementById('restoreBk').hidden"))
    chk('no page errors', not errs, errs[:3])
    b.close()
done()
