# Path Editor: S picks Select / Move; the Shortcuts column sits left of everything and stays in view
import sys
sys.path.insert(0,'/home/claude/poly-runner/tests')
from righ import *
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1500,'height':900}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:200])); pg.route('**/fonts.*/**',lambda r:r.abort())
    pg.goto('file:///home/claude/poly-runner/path-editor.html'); pg.wait_for_timeout(1200)
    on=lambda: pg.evaluate("document.querySelector('#tools button.on') && document.querySelector('#tools button.on').dataset.tool")
    pg.click('[data-tool=tree]'); print('tree tool:',on()); pg.locator('body').click(position={'x':5,'y':5}); pg.keyboard.press('s'); print('after S (expect select):',on())
    pg.click('[data-tool=minion]'); inp=pg.locator('#side input[type=number]').first; inp.click(); pg.keyboard.press('s'); print('S while typing (expect minion):',on())
    pg.locator('body').click(position={'x':5,'y':5}); pg.keyboard.press('Control+s') if False else None; pg.keyboard.press('s'); print('S again (expect select):',on())
    k=pg.locator('#keys').bounding_box(); sd=pg.locator('#side').bounding_box(); cv=pg.locator('#cv').bounding_box()
    print('order left to right (expect True):',k['x']+k['width']<=sd['x']<sd['x']+sd['width']<=cv['x'],'| keys width',round(k['width']))
    pg.screenshot(path='/tmp/keys_std.png')
    pg.mouse.wheel(0,0); pg.evaluate("window.scrollTo(0,2000)"); pg.wait_for_timeout(100)
    print('still in view after scrolling (expect top >= 0):',round(pg.locator('#keys').bounding_box()['y']))
    print('errors',errs[:3]); b.close()
g=Rig(w=1400,h=850,draw=False); pg=g.pg
pg.click('#bDevT'); pg.click('#dtPath'); pg.wait_for_timeout(2000)
print('in game: keys shown',pg.evaluate("(function(){var r=document.getElementById('peHost').shadowRoot.getElementById('keys').getBoundingClientRect();return [Math.round(r.x),Math.round(r.width),Math.round(r.height)]})()"))
pg.screenshot(path='/tmp/keys_game.png')
print('game errors',[e for e in g.errs if 'flatShading' not in e and 'ERR_FAILED' not in e and 'GL Driver' not in e][:3]); g.close()
