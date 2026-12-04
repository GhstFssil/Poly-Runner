# Path Editor cursor readout: the ground's Y under the cursor (game hook __groundY, then the editor's #coord text)
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import sys,json

from rig import *
from playwright.sync_api import sync_playwright
J={'width':9,'pieces':[{'t':'straight','len':400}],'objects':[
 {'type':'hill','id':1,'x':60,'z':-80,'radius':40,'height':12},
 {'type':'ledge','id':2,'x':-120,'z':-60,'heading':0,'bend':0,'length':30,'thickness':10,'height':5,'yAbs':8},
 {'type':'patch','id':3,'x':-150,'z':-200,'width':30,'depth':30,'shape':'rect','ground':'grass','hard':True,'soft':4,'yAbs':4}]}
js=json.dumps(J,separators=(',',':'))
g=Rig(w=480,h=320,draw=False); pg=g.pg
pg.click('#bDevT'); pg.click('#dtPath'); pg.wait_for_timeout(2000)
gy=lambda x,z: pg.evaluate("([j,x,z])=>document.getElementById('peHost').__groundY(j,x,z)",[js,x,z])
print('hill centre (expect 12):',gy(60,-80),'| open grass (expect 0):',gy(200,-300),'| ledge top (expect 8):',gy(-120,-62),'| patch (expect 4):',gy(-150,-200))
print('bad layout (expect None):',gy(0,0) if False else pg.evaluate("()=>document.getElementById('peHost').__groundY('{oops',0,0)"))
print('game errors',[e for e in g.errs if 'flatShading' not in e and 'ERR_FAILED' not in e][:3]); g.close()
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':900}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:200])); pg.route('**/fonts.*/**',lambda r:r.abort())
    pg.add_init_script("window.HOST={__groundY:function(j,x,z){window.__asked=(window.__asked||0)+1;return 7.25}};")
    pg.goto('file:///home/claude/poly-runner/path-editor.html'); pg.wait_for_timeout(1200)
    bb=pg.locator('#cv').bounding_box()
    pg.mouse.move(bb['x']+bb['width']/2,bb['y']+bb['height']/2); pg.mouse.move(bb['x']+bb['width']/2+20,bb['y']+bb['height']/2+5)
    print('right after moving (expect Y …):',pg.locator('#coord').text_content())
    pg.wait_for_timeout(200)
    print('after a moment (expect Y 7.3, asked once):',pg.locator('#coord').text_content(),'| asked',pg.evaluate("window.__asked"))
    print('editor errors',errs[:3]); b.close()
