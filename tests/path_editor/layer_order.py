# Layer order: stamps and paths a file leaves without a layer stay on their layer when a layer is added, moved or renamed; preset and layer name boxes show the name taken
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import json
from playwright.sync_api import sync_playwright
L={"version":2,"width":9,"pieces":[{"len":300}],"extraPaths":[{"x":200,"z":0,"pieces":[{"len":200}]}],
   "objects":[{"type":"tree","id":1,"s":50,"u":0},{"type":"tree","id":2,"s":80,"u":2},{"type":"tree","id":3,"s":120,"u":-2,"layer":99}]}
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':900}); pg.route('**/fonts.*/**', lambda r: r.abort()); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
    pg.goto(PE_URL); pe_ready(pg); pg.evaluate("localStorage.removeItem('polyrunner-pe-presets')")
    J=lambda: json.loads(pg.evaluate("document.getElementById('json').value"))
    rows=lambda: pg.evaluate("[...document.querySelectorAll('#layers .lrow')].map(r=>[r.querySelector('input').value, +r.querySelector('.stats').textContent])")
    pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}", json.dumps(L)); frames(pg)
    out=J(); j_load=out; chk('loaded and saved as it was (no layer fields written for the first layer)', all('layer' not in o for o in out['objects'][:2]) and 'layers' not in out and 'pathLayer' not in out, out['objects'])
    chk('all on Layer 1: 3 stamps and 2 paths', rows()==[['Layer 1', 5]], rows())
    pg.click('#addLayer'); frames(pg)
    chk('Add Layer: the new layer is empty, Layer 1 keeps its 5', rows()==[['Layer 2', 0], ['Layer 1', 5]], rows())
    out=J(); chk('saved: every stamp and both paths say Layer 1', all(o.get('layer')==1 for o in out['objects']) and out.get('pathLayer')==1 and out['extraPaths'][0].get('layer')==1, (out.get('pathLayer'), [o.get('layer') for o in out['objects']]))
    pg.click('#layers .lrow >> nth=1 >> button[data-lact=up]'); frames(pg)
    chk('Layer 1 moved up: still 5 on it, 0 on Layer 2', rows()==[['Layer 1', 5], ['Layer 2', 0]], rows())
    pg.click('#layers .lrow >> nth=0 >> button[data-lact=vis]'); frames(pg)
    chk('hiding the new layer hides nothing', rows()[1]==['Layer 2', 0] and pg.evaluate("document.querySelectorAll('#layers .lrow.off').length")==1)
    pg.click('#layers .lrow >> nth=0 >> button[data-lact=vis]'); frames(pg)
    for i in range(2): pg.click('#undo'); frames(pg)
    chk('undo twice: back to the file as loaded', J()==j_load, J().get('layers'))
    pg.fill('#layers .lrow >> nth=0 >> input', '  '); pg.press('#layers .lrow >> nth=0 >> input', 'Tab'); frames(pg)
    chk('a blank layer name is taken as "Layer" and the box shows it', pg.input_value('#layers .lrow >> nth=0 >> input')=='Layer' and J().get('layers',[{}])[0].get('name')=='Layer', pg.input_value('#layers .lrow >> nth=0 >> input'))
    pg.evaluate("document.querySelector('#tools [data-tool=\"select\"]').click()"); pg.mouse.move(700,450); pg.keyboard.press('Control+a'); pg.click('#prSave'); frames(pg)
    pg.fill('#presets input', ''); pg.press('#presets input', 'Tab'); frames(pg)
    chk('a blank preset name is taken as "Preset" and the box shows it', pg.input_value('#presets input')=='Preset' and json.loads(pg.evaluate("localStorage.getItem('polyrunner-pe-presets')"))[0]['name']=='Preset', pg.input_value('#presets input'))
    chk('no page errors: %s'%errs, not errs)
    b.close()
done()
