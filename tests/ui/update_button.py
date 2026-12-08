# Update button (Tavern step 2): sits just above Changes on the main menu; in the desktop app it checks latest.json, says Up to date or offers the newer
# version, and a second click installs it; in a browser it opens the Downloads page. desktop/update.js: unzips the game zip's game/ folder and merges it
# into the update folder (other files kept), refuses a zip without game/index.html or with a path out of the folder, and only fetches a game zip by name
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys, os, json, subprocess, tempfile, zipfile, io
from rig import *
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# desktop/update.js under node
T=tempfile.mkdtemp();
def mkzip(path, ents, method=zipfile.ZIP_DEFLATED):
    with zipfile.ZipFile(path,'w',method) as z:
        z.writestr('game/', ''); [z.writestr(n, d) for n,d in ents]
mkzip(T+'/good.zip', [('game/index.html','<b>new</b>'),('game/lib/three.min.js','x'*5000),('game/fonts/a.woff2',bytes(range(256))*4)])
mkzip(T+'/stored.zip', [('game/index.html','stored')], zipfile.ZIP_STORED)
mkzip(T+'/noindex.zip', [('game/lib/a.js','a')])
mkzip(T+'/evil.zip', [('game/index.html','x'),('game/../../escape.txt','bad')])
os.makedirs(T+'/dst/lib'); open(T+'/dst/index.html','w').write('old'); open(T+'/dst/keep.txt','w').write('keep'); open(T+'/dst/lib/three.min.js','w').write('old')
js = r"""
const u=require(process.argv[1]),fs=require('fs'),T=process.argv[2],R={};
const tryI=(z,d)=>{try{return u.install(fs.readFileSync(T+'/'+z),d)}catch(e){return 'ERR '+e.message}};
R.good=tryI('good.zip',T+'/dst'); R.idx=fs.readFileSync(T+'/dst/index.html','utf8'); R.keep=fs.existsSync(T+'/dst/keep.txt'); R.lib=fs.readFileSync(T+'/dst/lib/three.min.js','utf8').length;
R.font=fs.readFileSync(T+'/dst/fonts/a.woff2').length; R.left=fs.readdirSync(T).filter(n=>n.startsWith('dst-new-')).length;
R.stored=tryI('stored.zip',T+'/s2'); R.noindex=tryI('noindex.zip',T+'/n2'); R.evil=tryI('evil.zip',T+'/e2'); R.escaped=fs.existsSync(T+'/escape.txt')||fs.existsSync(T+'/../escape.txt'); R.e2=fs.existsSync(T+'/e2');
const fake=(map)=>async(url)=>{R.urls=(R.urls||[]).concat(url);const v=map[url];return v===undefined?{ok:false,status:404}:{ok:true,json:async()=>v,arrayBuffer:async()=>v}};
(async()=>{
  R.l=await u.latest(fake({[u.SITE+'latest.json']:{version:'v201',game:{name:'polyrunner-game-v201.zip',size:9}}}));
  try{await u.latest(fake({[u.SITE+'latest.json']:{version:'v201',game:{name:'../evil.zip'}}}));R.badname='accepted'}catch(e){R.badname='ERR'}
  const zb=fs.readFileSync(T+'/good.zip'); R.dl=(await u.download(fake({[u.SITE+'files/polyrunner-game-v201.zip']:zb.buffer.slice(zb.byteOffset,zb.byteOffset+zb.length)}),'polyrunner-game-v201.zip')).length===zb.length;
  console.log(JSON.stringify(R));
})();
"""
r=json.loads(subprocess.check_output(['node','-e',js,os.path.join(ROOT,'desktop','update.js'),T]).decode().strip().splitlines()[-1])
chk('installs the game zip (3 files): new index, lib replaced, fonts added', r['good']==3 and r['idx']=='<b>new</b>' and r['lib']==5000 and r['font']==1024, r)
chk('files the zip does not have are kept, no temp folder left', r['keep'] and r['left']==0)
chk('stored (unpacked) entries work too', r['stored']==1, r['stored'])
chk('a zip without game/index.html is refused', str(r['noindex']).startswith('ERR'), r['noindex'])
chk('a path out of the folder is refused, nothing written', str(r['evil']).startswith('ERR') and not r['escaped'] and not r['e2'], r['evil'])
chk('latest.json read from the Downloads page', r['l']=={'version':'v201','game':{'name':'polyrunner-game-v201.zip','size':9}} and r['urls'][0]=='https://poly-runner.theunassumingtavern.dev/latest.json', r['l'])
chk('a latest.json naming anything but a game zip is refused', r['badname']=='ERR')
chk('the zip is fetched from files/ on the page', r['dl'] and r['urls'][-1].endswith('/files/polyrunner-game-v201.zip'), r['urls'])

# the button on the main menu
g=Rig(w=900,h=600,draw=False); pg=g.pg
bx=lambda s: pg.evaluate("s=>{var r=document.querySelector(s).getBoundingClientRect();return [r.left,r.top,r.bottom,r.width]}", s)
u,c=bx('#bUpd'),bx('#bClog')
chk('Update shows on the main menu, just above Changes, same left edge (%s / %s)'%(u,c), u[3]>0 and abs(u[0]-c[0])<1 and 0<=c[1]-u[2]<12)
with g.ctx.expect_page() as pop: pg.click('#bUpd')
chk('in a browser it opens the Downloads page', pop.value.url.startswith('https://poly-runner.theunassumingtavern.dev'), pop.value.url)
pop.value.close()
g.ctx.route('https://poly-runner.theunassumingtavern.dev/**', lambda r: r.abort())
pg.add_init_script("""window.__upd={version:'v200',game:{name:'polyrunner-game-v200.zip',size:4100000}};window.__inst=0;
window.polyrunner={desktop:true,updateCheck:function(){return Promise.resolve(window.__upd)},updateInstall:function(){window.__inst++;return Promise.resolve({ok:true,version:window.__upd.version})}};""")
pg.reload(); ready(pg)
cur=pg.evaluate("document.querySelector('#start .ver').textContent")
txt=lambda: pg.evaluate("document.getElementById('bUpd').textContent")
pg.evaluate("window.__upd.version=%s"%json.dumps(cur)); pg.click('#bUpd'); until(pg, "()=>document.getElementById('bUpd').textContent!=='Checking...'", 5000)
chk('same version: Up to date (%s)'%cur, txt()=='Up to date', txt())
pg.evaluate("window.__upd.version='v199.4'"); until(pg, "()=>document.getElementById('bUpd').textContent==='Update'", 10000); pg.click('#bUpd'); until(pg, "()=>document.getElementById('bUpd').textContent!=='Checking...'", 5000)
chk('older on the page: Up to date', txt()=='Up to date', txt())
pg.evaluate("window.__upd={error:'offline'}"); until(pg, "()=>document.getElementById('bUpd').textContent==='Update'", 10000); pg.click('#bUpd'); until(pg, "()=>document.getElementById('bUpd').textContent!=='Checking...'", 5000)
chk('no connection is said', txt()=='No connection' and pg.evaluate("document.getElementById('bUpd').title")=='offline', txt())
cp=cur[1:].split('.'); nv='v%s.%d'%(cp[0], int(cp[1])+1 if len(cp)>1 else 1)   # one decimal newer than the page, with or without a decimal
pg.evaluate("v=>{window.__upd={version:v,game:{name:'polyrunner-game-'+v+'.zip',size:4100000}}}", nv); until(pg, "()=>document.getElementById('bUpd').textContent==='Update'", 10000); pg.click('#bUpd'); until(pg, "()=>document.getElementById('bUpd').textContent!=='Checking...'", 5000)
chk('newer: offers it, installs nothing yet (%s)'%txt(), txt()=='Get %s?'%nv and pg.evaluate("window.__inst")==0 and '4.1 MB' in pg.evaluate("document.getElementById('bUpd').title"))
pg.click('#bUpd'); until(pg, "()=>document.getElementById('bUpd').textContent.indexOf('Updated')===0", 5000)
chk('second click installs once and says so', pg.evaluate("window.__inst")==1 and txt()=='Updated to '+nv, txt())
errs=[e for e in g.errs if 'flatShading' not in e and 'ERR_FAILED' not in e and 'GL Driver' not in e and 'ERR_' not in e]; chk('no page errors', not errs, errs[:2])
done(g)
