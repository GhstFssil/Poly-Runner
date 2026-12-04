# Shipped Defaults (fresh browser): Molly and Comet play with their own settings; Copy Settings carries every page and Apply puts each back; Comet keeps no mob stats
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys,json
from rig import *
g=Rig(w=1100,h=760,draw=False); pg=g.pg
st=lambda: pg.evaluate("(function(){var c=__comet();return {char:c.char,top:c.top}})()")
cfg=lambda: pg.evaluate("(function(){var p=__phys?__phys():{};return p})()")
chk('fresh Molly: her own top speed 80', st()=={'char':'molly','top':80}, st())
pg.evaluate("__setChar('comet')"); pg.wait_for_timeout(3000); chk('fresh Comet: her own top speed 50', st()=={'char':'comet','top':50}, st())
suit=pg.evaluate("(function(){var c=null;try{var r=__dbg();}catch(e){}return null})()")
g.open()
chk('the Rig Editor opens on Molly', g.ev(g.q('#rigH1')+'.textContent').startswith('Molly'))
g.click('#pages button[data-pg="comet"]',1500); chk('Comet page: top speed 50', g.ev(R+".querySelector('#s_stat_top').value")=='50')
g.typed('stat.top',66,200); g.click('#resetStats',300); chk('Reset Stats on Comet: back to her 50', g.ev(R+".querySelector('#s_stat_top').value")=='50')
g.typed('stat.top',61,200); g.click('#copyJson',300)
blk=json.loads(g.ev(g.q('#json')+'.value')); chk('Copy Settings carries every page, mob stats only in Mobs', all(k in blk for k in ('molly','comet','brass','mobs')) and not any(k.startswith('mn.') for k in blk['molly']) and not any(k.startswith('mn.') for k in blk['comet']) and len(blk['mobs'])>0 and blk['comet']['stat.top']==61, [k for k in blk])
blk['molly']['stat.top']=77; blk['comet']['stat.top']=55; blk['mobs']['mn.min.top']=19
g.ev("t=>{var R=document.getElementById('rigHost').shadowRoot;R.querySelector('#json').value=t;R.querySelector('#applyJson').click()}",json.dumps(blk)); pg.wait_for_timeout(800)
chk('Apply puts each page back', g.ev(g.q('#status')+'.textContent').startswith('Applied') and g.ev(R+".querySelector('#s_stat_top').value")=='55', g.ev(g.q('#status')+'.textContent'))
s=pg.evaluate("[JSON.parse(localStorage.getItem('runnerRig2'))['stat.top'],JSON.parse(localStorage.getItem('runnerRig2'))['mn.min.top'],JSON.parse(localStorage.getItem('cometRig'))['stat.top'],Object.keys(JSON.parse(localStorage.getItem('cometRig'))).filter(function(k){return k.indexOf('mn.')===0}).length]")
chk('stored: Molly 77, mob 19, Comet 55, no mob keys in Comet\'s store', s==[77,19,55,0], s)
chk_errors(g); done(g)
