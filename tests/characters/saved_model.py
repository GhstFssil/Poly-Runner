# Saved Model: Save to Game keeps her model in IndexedDB (big builds too), moves an old localStorage copy over, and falls back when IndexedDB is missing or silent
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import sys,json

from rig import *
D="document.getElementById('rigHost').__rigdbg()"
def info(g):
    m=g.ev("__molly()"); ph=g.ev("__phys()")
    return {'on':m['on'],'verts':m['verts'],'height':round(m['bb'][1]-m['bb'][0],3) if m['bb'] else None,'scale':ph['mollyScale'],'idbBytes':m['stored'],'lsChars':m['storedLS']}
IDB="""()=>new Promise(function(res){var r=indexedDB.open('polyrunner',1);r.onupgradeneeded=function(){r.result.createObjectStore('kv')};r.onsuccess=function(){try{var q=r.result.transaction('kv','readonly').objectStore('kv').get('mollyGlb');q.onsuccess=function(){res(q.result?q.result.byteLength:0)};q.onerror=function(){res(-1)}}catch(e){res(-2)}};r.onerror=function(){res(-3)}})"""
def errs(g): return page_errors(g)[:4]
STORED="()=>{var m=__molly();return m.on&&(m.stored>0||m.storedLS>0)}"   # a saved model is in the game (it loads after the page)
def reloaded(g): g.pg.reload(); ready(g.pg); until(g.pg, STORED, 15000)
# 1 fresh browser
g=Rig(draw=False); i=info(g); chk('1 fresh: built-in model, nothing stored', i['on'] and i['scale']==1 and i['idbBytes']==0 and g.ev(IDB)==0, i)
g.open(); g.typed('scale',1.1); g.save(); i=info(g); chk('  save: in the game and in IndexedDB, not localStorage', 'Saved' in g.status() and i['scale']==1.1 and i['idbBytes']>0 and i['lsChars']==0 and g.ev(IDB)==i['idbBytes'], i)
reloaded(g); i2=info(g); chk('  kept after a reload', i2==i, i2)
# 3 a big build
g.open(); g.typed('sides',48); g.typed('rings',8); g.save(); i=info(g); chk('3 big build (over 3 MB) saves', i['verts']>40000 and i['idbBytes']>3e6 and g.ev(IDB)==i['idbBytes'], i)
reloaded(g); i2=info(g); chk('  kept after a reload', i2==i, i2); chk('  no page errors', not errs(g), errs(g))
# capture a small saved model as base64 for the migration test (as an old build would have stored it)
g.open(); g.click('#resetAll'); g.typed('scale',0.9)
g.ev("window.__cap=null;(function(){var h=document.getElementById('rigHost'),s=h.__save;h.__save=function(b,j,d){window.__cap=b;return s(b,j,d)}})()")
g.save()
b64=g.ev("(function(){var u=new Uint8Array(window.__cap),t='';for(var i=0;i<u.length;i+=0x8000)t+=String.fromCharCode.apply(null,u.subarray(i,i+0x8000));return btoa(t)})()")
g.close()
# 2 migration from localStorage
g=Rig(draw=False, storage={'mollyGlb':b64}); until(g.pg, "()=>{var m=__molly();return m.stored>0&&m.storedLS===0}", 15000)
i=info(g); chk('2 old text copy in localStorage moves to IndexedDB on first load', i['scale']==0.9 and i['idbBytes']>0 and i['lsChars']==0 and g.ev(IDB)==i['idbBytes'], i)
reloaded(g); i2=info(g); chk('  kept after a reload', i2==i, i2); chk('  no page errors', not errs(g), errs(g)); g.close()
# 4 no IndexedDB at all
from playwright.sync_api import sync_playwright
def mk(extra):
    r=Rig.__new__(Rig)
    r.pw=sync_playwright().start(); r.b=r.pw.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader']); r.ctx=r.b.new_context(viewport={'width':1280,'height':900}); r.pg=r.ctx.new_page(); pg=r.pg
    pg.add_init_script("['WebGLRenderingContext','WebGL2RenderingContext'].forEach(function(n){var P=window[n]&&window[n].prototype;if(P){P.drawElements=function(){};P.drawArrays=function(){};}})")
    pg.add_init_script(extra)
    pg.route('**/three.min.js', lambda rt: rt.fulfill(path=OUT+'t/node_modules/three/build/three.min.js', content_type='application/javascript'))
    for n,fl in [('GLTFLoader.js','loaders/GLTFLoader.js'),('OrbitControls.js','controls/OrbitControls.js'),('GLTFExporter.js','exporters/GLTFExporter.js')]:
        pg.route('**/'+n, (lambda path: (lambda route, request=None: route.fulfill(path=path, content_type='application/javascript')))(OUT+'t/node_modules/three/examples/js/'+fl))
    pg.route('**/fonts.*/**', lambda rt: rt.abort())
    r.errs=[]; pg.on('pageerror', lambda e: r.errs.append(str(e)[:300])); pg.on('console', lambda m: r.errs.append('C:'+m.text[:200]) if m.type in('error','warning') else None)
    r.html=HTML; pg.goto('file://'+OUT+'t/'+HTML); ready(pg); return r
g=mk("Object.defineProperty(window,'indexedDB',{get:function(){return undefined}})")
i=info(g); chk('4 no IndexedDB: fresh load still has the built-in model', i['on'] and i['scale']==1, i)
g.open(); g.typed('scale',1.2); g.save(); i=info(g); chk('  save falls back to localStorage', 'Saved' in g.status() and i['scale']==1.2 and i['lsChars']>0, i)
reloaded(g); i2=info(g); chk('  kept after a reload', i2['scale']==1.2 and i2['lsChars']>0, i2); chk('  no page errors', not errs(g), errs(g)); g.close()
g=mk("(function(){var o=window.indexedDB;Object.defineProperty(window,'indexedDB',{get:function(){return {open:function(){return {}}}}})})()")
i=info(g); frames(g.pg, 30); i2=info(g); chk('5 an IndexedDB that never answers: the built-in model plays', i['on'] and i2['on'] and i2['scale']==1, (i,i2)); done(g)   # 30 frames on: the game keeps going
