# harness for the Rig Editor: open it in the hooked test copy
import json,sys,re,time
from playwright.sync_api import sync_playwright
from build import HTML
from check import until, ready, frames
OUT='/tmp/polyrun-work/'
R="document.getElementById('rigHost').shadowRoot"
# the Rig Editor is open and its model built (no rebuild pending)
BUILT="()=>{var h=document.getElementById('rigHost');if(!h||h.hidden||!h.__rigdbg)return false;var d=h.__rigdbg();return !!d.sk&&!d.isDirty()}"
# nothing left to rebuild (true when the editor is closed)
SETTLED="()=>{var h=document.getElementById('rigHost');if(!h||h.hidden||!h.__rigdbg)return true;return !h.__rigdbg().isDirty()}"
def start_level(pg, n, ms=30000):
    """From any menu: Title, Levels, Level n and the last-played character, then the wait for play."""
    pg.evaluate("(ids)=>ids.forEach(function(i){var e=document.getElementById(i);if(e)e.click()})", ['bTitle', 'bLevels', 'bLevel%d' % n, 'pcLast'])
    return until(pg, "()=>__dbg().playing", ms)
class Rig:
    def __init__(self, w=1280, h=900, html=None, dark=False, draw=True, storage=None):
        self.pw=sync_playwright().start()
        self.b=self.pw.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader'])
        self.ctx=self.b.new_context(viewport={'width':w,'height':h}, color_scheme='dark' if dark else 'light')
        self.pg=self.ctx.new_page(); pg=self.pg
        if not draw: pg.add_init_script("['WebGLRenderingContext','WebGL2RenderingContext'].forEach(function(n){var P=window[n]&&window[n].prototype;if(P){P.drawElements=function(){};P.drawArrays=function(){};}})")
        if storage: pg.add_init_script("(function(){var s=%s;if(!sessionStorage.getItem('__seeded')){for(var k in s)localStorage.setItem(k,s[k]);sessionStorage.setItem('__seeded','1');}})()"%json.dumps(storage))
        pg.route('**/three.min.js', lambda r: r.fulfill(path=OUT+'t/node_modules/three/build/three.min.js', content_type='application/javascript'))
        for n,fl in [('GLTFLoader.js','loaders/GLTFLoader.js'),('OrbitControls.js','controls/OrbitControls.js'),('GLTFExporter.js','exporters/GLTFExporter.js')]:
            pg.route('**/'+n, (lambda path: (lambda route, request=None: route.fulfill(path=path, content_type='application/javascript')))(OUT+'t/node_modules/three/examples/js/'+fl))
        pg.route('**/fonts.*/**', lambda r: r.abort())
        self.errs=[]; pg.on('pageerror', lambda e: self.errs.append(str(e)[:300])); pg.on('console', lambda m: self.errs.append('C:'+m.text[:200]) if m.type in('error','warning') else None)
        self.html=html=html or HTML
        pg.goto('file://'+OUT+'t/'+html); ready(pg)
    def open(self):
        self.pg.click('#bDevT'); self.pg.click('#dtRig')
        until(self.pg, BUILT, 30000); frames(self.pg)
    def ev(self, js, arg=None):
        return self.pg.evaluate(js, arg) if arg is not None else self.pg.evaluate(js)
    def q(self, sel): return R+".querySelector(%s)"%json.dumps(sel)
    def settle(self):
        """Wait until the editor has nothing left to rebuild, and the preview has drawn."""
        until(self.pg, SETTLED, 30000); frames(self.pg)
    def click(self, sel, settle=True):
        self.ev(self.q(sel)+".click()")
        if settle: self.settle()
    def save(self, ms=30000):
        """Save to Game; returns the status once it says Saved or could not."""
        self.ev(self.q('#status')+".textContent=''"); self.ev(self.q('#exportGlb')+".click()")
        until(self.pg, "()=>/Saved\\.|could not/.test(%s.textContent)"%self.q('#status'), ms); return self.status()
    def close_editor(self):
        """Back to Dev Mode: the editor hides and the game takes its stats."""
        self.ev(self.q('#rigClose')+".click()"); until(self.pg, "()=>document.getElementById('rigHost').hidden", 10000); frames(self.pg)
    def reopen(self):
        """Dev Mode's Rig Editor button again (after close_editor)."""
        self.ev("document.getElementById('dtRig').click()"); until(self.pg, BUILT, 30000); frames(self.pg)
    def typed(self, key, v, settle=True):
        r=self.ev("([k,v])=>{var R=document.getElementById('rigHost').shadowRoot;var e=R.querySelector('#s_'+k.replace(/\\./g,'_'));if(!e)return 'norow';var n=e.closest('.row').querySelector('input.num');n.value=v;n.dispatchEvent(new Event('change',{bubbles:true}));return n.value+'|'+e.value}",[key,str(v)])
        if settle: self.settle()
        return r
    def slide(self, key, v, settle=True):
        r=self.ev("([k,v])=>{var R=document.getElementById('rigHost').shadowRoot;var e=R.querySelector('#s_'+k.replace(/\\./g,'_'));if(!e)return 'norow';e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));return e.value+'|'+e.closest('.row').querySelector('input.num').value}",[key,str(v)])
        if settle: self.settle()
        return r
    def P(self, key): return self.ev("k=>document.getElementById('rigHost').__rigdbg().P[k]", key)
    def mesh(self):
        return self.ev("""()=>{var d=document.getElementById('rigHost').__rigdbg(),m=d.sk;if(!m)return {none:1,dirty:d.isDirty()};var a=m.geometry.attributes.position.array,w=m.geometry.attributes.skinWeight.array,nan=0,wn=0,mx=0,i;for(i=0;i<a.length;i++){if(!isFinite(a[i]))nan++;else if(Math.abs(a[i])>mx)mx=Math.abs(a[i]);}for(i=0;i<w.length;i++)if(!isFinite(w[i]))wn++;return {tris:a.length/9,nan:nan,wnan:wn,max:+mx.toFixed(2),ms:Math.round(d.rebuildMs()),dirty:d.isDirty()}}""")
    def paste(self, o, settle=True):
        """Apply Pasted Settings; o is the settings (a dict) or the box's text."""
        self.ev("(s)=>{var R=document.getElementById('rigHost').shadowRoot;R.querySelector('#json').value=s;R.querySelector('#applyJson').click()}", o if isinstance(o,str) else json.dumps(o))
        if settle: self.settle()
    def status(self): return self.ev(self.q('#status')+".textContent")
    def shot(self, name, sel=None):
        p='/tmp/polyrun-work/shots/%s.png'%name
        if sel:
            self.ev("s=>document.getElementById('rigHost').shadowRoot.querySelector(s).scrollIntoView({block:'start'})", sel); frames(self.pg)
        self.pg.screenshot(path=p); return p
    def close(self):
        self.b.close(); self.pw.stop()
