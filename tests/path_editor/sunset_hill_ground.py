# Sunset Hill in the path editor: the ground is read over the whole hill (x -9,000..9,000, z -18,000..0), not just round a short layout.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1400, 'height': 900})
    pg.route('**/fonts.*/**', lambda r: r.abort())
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
    pg.add_init_script("""window.__ext=[1e18,-1e18,1e18,-1e18];window.HOST={__terrain:function(kind,x0,z0,nx,nz,cell){var e=window.__ext;
      e[0]=Math.min(e[0],x0);e[1]=Math.max(e[1],x0+nx*cell);e[2]=Math.min(e[2],z0);e[3]=Math.max(e[3],z0+nz*cell);
      return {h:new Float32Array(nx*nz),k:new Uint8Array(nx*nz)};}};""")
    pg.goto(PE_URL); pe_ready(pg)
    J = {"version": 2, "width": 9, "terrain": "sunset", "pieces": [{"len": 200}], "objects": []}
    pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}", json.dumps(J))
    until(pg, "()=>{var e=window.__ext;return !!e&&e[0]<=-9000&&e[1]>=9000&&e[2]<=-18000&&e[3]>=0}", 30000)   # the hill's ground is read in pieces
    e = pg.evaluate("window.__ext")
    b.close()
    chk('ground read over the whole hill', e[0] <= -9000 and e[1] >= 9000 and e[2] <= -18000 and e[3] >= 0, 'x %.0f..%.0f, z %.0f..%.0f' % tuple(e))
    chk('no page errors', not errs, errs[:3])
done()
