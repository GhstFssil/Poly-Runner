# Stretch limits: dragging a path end or a free strip's end round behind its start never makes a piece longer than its Length box allows (20000 for a segment, 5000 for a strip)
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':900}); pg.route('**/fonts.*/**', lambda r: r.abort()); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
    pg.goto(PE_URL); pe_ready(pg)
    cv=pg.locator('#cv').bounding_box(); X0=cv['x']; Y0=cv['y']
    J=lambda: json.loads(pg.evaluate("document.getElementById('json').value"))
    def load(d): pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}", json.dumps(d)); frames(pg)
    def tool(t): pg.evaluate("t=>document.querySelector('#tools button[data-tool=\"'+t+'\"]').click()", t); frames(pg)
    def coord(px, py): pg.mouse.move(X0+px, Y0+py); c=pg.evaluate("document.getElementById('coord').textContent").split(); return float(c[1]), float(c[3])
    def w2s(wx, wz):                                              # from the cursor readout at two points (the map is a plain scale and shift)
        ax, az = coord(100, 100); bx, bz = coord(600, 500)
        return 100 + (wx - ax) * 500 / (bx - ax), 100 + (wz - az) * 400 / (bz - az)
    def drag(w0, w1):                                             # along a straight line on screen, in small steps, so the handle passes every point behind the start
        a, c = w2s(*w0), w2s(*w1); pg.mouse.move(X0+a[0], Y0+a[1]); pg.mouse.down()
        for i in range(1, 41): pg.mouse.move(X0+a[0]+(c[0]-a[0])*i/40, Y0+a[1]+(c[1]-a[1])*i/40)
        pg.mouse.up(); frames(pg)
    for z in (-100, -150, -190):
        load({"version":2,"pieces":[{"len":200},{"len":200}],"objects":[]}); tool('stretch')
        drag((0, -400), (0, z))
        L=J()['pieces'][1]['len']
        chk('a path end dragged to Z %d, behind its start: length %s is at most 20000'%(z, L), 1 <= L <= 20000)
    for name, h, to in [('end', (50, -160), (50, -40)), ('start', (50, -100), (50, -260))]:
        for z in (0, 30):
            load({"version":2,"pieces":[{"len":400}],"objects":[{"type":"ledge","id":1,"x":50,"z":-100,"rot":0,"length":60}]})
            tool('select'); pg.mouse.click(X0+cv['width']*0.98, Y0+cv['height']*0.98); pg.keyboard.press('Control+a'); frames(pg); tool('stretch')
            drag(h, (to[0], to[1]+(z if name=='end' else -z)))
            o=J()['objects'][0]
            chk('a free ledge\'s %s dragged round behind the other end: length %s is at most 5000'%(name, o['length']), 1 <= o['length'] <= 5000)
    chk('no page errors: %s'%errs, not errs)
    b.close()
done()
