# Cursor ground Y: the Path Editor's cursor readout shows the ground's Y under the cursor (game hook __groundY, then the editor's #coord text)
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import sys,json

from rig import *
from playwright.sync_api import sync_playwright
J={'width':9,'pieces':[{'t':'straight','len':400}],'objects':[
 {'type':'hill','id':1,'x':60,'z':-80,'radius':40,'height':12},
 {'type':'ledge','id':2,'x':-120,'z':-60,'heading':0,'bend':0,'length':30,'thickness':10,'height':5,'yAbs':8},
 {'type':'patch','id':3,'x':-150,'z':-200,'width':30,'depth':30,'shape':'rect','ground':'grass','hard':True,'soft':4,'yAbs':4}]}
js=json.dumps(J,separators=(',',':'))
g=Rig(w=480,h=320,draw=False); pg=g.pg
pg.click('#bDevT'); pg.click('#dtPath'); until(pg, "()=>{var h=document.getElementById('peHost');return !!(h&&h.__pe&&h.shadowRoot&&h.shadowRoot.getElementById('pePlay'))}", 15000)
gy=lambda x,z: pg.evaluate("([j,x,z])=>document.getElementById('peHost').__groundY(j,x,z)",[js,x,z])
Y=[gy(60,-80),gy(200,-300),gy(-120,-62),gy(-150,-200)]
chk('ground Y: hill centre 12, open grass 0, ledge top 8, patch 4', Y==[12,0,8,4], Y)
chk('a bad layout gives no Y', pg.evaluate("()=>document.getElementById('peHost').__groundY('{oops',0,0)") is None)
chk_errors(g); g.close()
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':900}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:200])); pg.route('**/fonts.*/**',lambda r:r.abort())
    pg.add_init_script("window.HOST={__groundY:function(j,x,z){window.__asked=(window.__asked||0)+1;return 7.25}};")
    pg.goto(PE_URL); pe_ready(pg)
    bb=pg.locator('#cv').bounding_box()
    pg.mouse.move(bb['x']+bb['width']/2,bb['y']+bb['height']/2); pg.mouse.move(bb['x']+bb['width']/2+20,bb['y']+bb['height']/2+5)
    t=pg.locator('#coord').text_content(); chk('right after moving: Y …', t.endswith('Y …'), t)
    until(pg, "document.getElementById('coord').textContent.indexOf('Y 7.3')>=0", 3000)
    t=pg.locator('#coord').text_content(); chk('a moment later: Y 7.3, asked once', t.endswith('Y 7.3') and pg.evaluate('window.__asked')==1, (t,pg.evaluate('window.__asked')))
    chk('no editor errors', not errs, errs[:3]); b.close()
done()
