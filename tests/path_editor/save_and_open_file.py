# Save to File and Open From File: in the standalone Path Editor and the one inside the game, a saved file matches the layout box and opens back the same; a non-layout file changes nothing
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import json,sys,os,tempfile
from playwright.sync_api import sync_playwright
J={"version":2,"width":9,"pieces":[{"len":300}],"objects":[{"type":"tree","id":1,"x":10,"z":-20},{"type":"gap","id":2,"x":30,"z":-40,"heading":0,"bend":0,"length":30,"width":15,"ends":"square"},{"type":"ledge","id":3,"x":-30,"z":-20,"heading":0,"bend":0,"length":30,"thickness":4,"height":5,"ends":"round"}]}
def objs(t): return [(o['type'],o.get('ends')) for o in json.loads(t)['objects']]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    # 1 standalone
    pg=b.new_context(accept_downloads=True).new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
    pg.route('**/fonts.*/**',lambda r:r.abort()); pg.goto(PE_URL); pe_ready(pg)
    pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}",json.dumps(J))
    box=pg.evaluate("document.getElementById('json').value")
    with pg.expect_download() as d: pg.click('#saveFile')
    dl=d.value; path=os.path.join(tempfile.mkdtemp(),dl.suggested_filename); dl.save_as(path)
    WANT=objs(json.dumps(J)); chk('standalone: the saved file holds the layout box', open(path).read()==box and dl.suggested_filename.endswith('.json'), dl.suggested_filename)
    pg.click('#reset'); chk('Start Over empties the layout', len(json.loads(pg.evaluate("document.getElementById('json').value"))['objects'])==0)
    pg.set_input_files('#fileIn',path); until(pg, "()=>JSON.parse(document.getElementById('json').value).objects.length>0", 5000)   # FileReader is async
    o=objs(pg.evaluate("document.getElementById('json').value")); chk('opening the file brings the layout back', o==WANT, o)
    bad=os.path.join(os.path.dirname(path),'notes.txt'); open(bad,'w').write('hello, not a layout')
    before=pg.evaluate("document.getElementById('json').value"); pg.set_input_files('#fileIn',bad); until(pg, "()=>document.getElementById('msg').textContent.indexOf('not a Poly Runner layout')>=0", 5000)
    m=pg.evaluate("document.getElementById('msg').textContent"); chk('a non-layout file changes nothing and says so', pg.evaluate("document.getElementById('json').value")==before and 'not a Poly Runner layout' in m, m)
    chk('standalone: no page errors', not errs, errs[:3])
    # 2 inside the game
    ctx=b.new_context(accept_downloads=True); g=ctx.new_page(); e2=[]; g.on('pageerror',lambda e:e2.append(str(e)[:200]))
    g.route('**/three.min.js',lambda r:r.fulfill(path='/tmp/polyrun-work/t/node_modules/three/build/three.min.js',content_type='application/javascript'))
    for n,fl in [('GLTFLoader.js','loaders/GLTFLoader.js'),('OrbitControls.js','controls/OrbitControls.js'),('GLTFExporter.js','exporters/GLTFExporter.js')]:
        g.route('**/'+n,(lambda pth:(lambda route,request=None:route.fulfill(path=pth,content_type='application/javascript')))('/tmp/polyrun-work/t/node_modules/three/examples/js/'+fl))
    g.route('**/fonts.*/**',lambda r:r.abort()); g.goto('file:///tmp/polyrun-work/t/'+HTML); ready(g)
    g.click('#bDevT'); g.click('#dtPath'); until(g, "()=>{var h=document.getElementById('peHost');return !!(h&&h.__pe&&h.shadowRoot&&h.shadowRoot.getElementById('pePlay'))}", 15000)
    SR="document.getElementById('peHost').shadowRoot"
    g.evaluate("j=>{var s=%s;s.getElementById('json').value=j;s.getElementById('load').click()}"%SR,json.dumps(J))
    box=g.evaluate("%s.getElementById('json').value"%SR)
    with g.expect_download() as d2: g.evaluate("%s.getElementById('saveFile').click()"%SR)
    dl=d2.value; p2=os.path.join(tempfile.mkdtemp(),dl.suggested_filename); dl.save_as(p2)
    chk('in the game: the saved file holds the layout box', open(p2).read()==box, dl.suggested_filename)
    g.evaluate("%s.getElementById('reset').click()"%SR)
    g.evaluate("""()=>{var s=%s,f=s.getElementById('fileIn');window.__fi=f;}"""%SR)
    # set the file on the shadow input through a chooser
    with g.expect_file_chooser() as fc: g.evaluate("%s.getElementById('openFile').click()"%SR)
    fc.value.set_files(p2); until(g, "()=>JSON.parse(%s.getElementById('json').value).objects.length>0"%SR, 5000)   # FileReader is async
    o=objs(g.evaluate("%s.getElementById('json').value"%SR)); chk('in the game: opening the file brings the layout back', o==WANT, o)
    chk('in the game: no page errors', not e2, e2[:3])
    b.close()
done()
