# Tavern Account: the shipped game holds the Tavern project (publishable key only); hidden and the library never runs while TAVERN_URL/TAVERN_KEY are blank; once set, the main and pause menus show
# Tavern Account, sign-in by username (login_email) or email against a mocked Tavern project shows the username and Dev, survives a reload, and signs out
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import json
from rig import *

import re
src=open(OUT+'t/'+HTML, encoding='utf-8').read()
cfg=re.compile(r"var TAVERN_URL = '[^']*', TAVERN_KEY = '[^']*';")
m=cfg.findall(src)
chk('the game has one Tavern project setting', len(m)==1)
# shipped: the Tavern project, with its publishable key only (never a secret key)
chk('shipped: Tavern project set, https, publishable key', bool(re.fullmatch(r"var TAVERN_URL = 'https://[a-z0-9]+\.supabase\.co', TAVERN_KEY = 'sb_publishable_[A-Za-z0-9_-]+';", m[0] if m else '')))
put=lambda name, line: open(OUT+'t/'+name+HTML,'w',encoding='utf-8').write(cfg.sub(line, src))

# a test copy with the setting blank
put('tavern_blank_', "var TAVERN_URL = '', TAVERN_KEY = '';")
g=Rig(w=900,h=600,draw=False,html='tavern_blank_'+HTML); pg=g.pg
chk('blank: Tavern Account hidden on the main and pause menus', pg.evaluate("document.getElementById('bAcct').hidden&&document.getElementById('bPAcct').hidden"))
chk('blank: the vendored library never ran', pg.evaluate("typeof window.supabase==='undefined'&&!!document.getElementById('supabase-lib')"))
chk_errors(g); g.close()

# a test copy with a mocked Tavern project
put('tavern_', "var TAVERN_URL = 'https://mock.supabase.co', TAVERN_KEY = 'sb_publishable_test';")
g=Rig(w=900,h=600,draw=False,html='tavern_'+HTML); pg=g.pg
USER={'id':'00000000-0000-0000-0000-00000000000a','aud':'authenticated','role':'authenticated','email':'dev@x.test','user_metadata':{},'app_metadata':{},'created_at':'2026-01-01T00:00:00Z'}
H={'access-control-allow-origin':'*','access-control-allow-headers':'*','access-control-allow-methods':'*'}
def mock(route):
    q=route.request; u=q.url; j=lambda o,s=200: route.fulfill(status=s, headers=H, content_type='application/json', body=json.dumps(o))
    if q.method=='OPTIONS': return route.fulfill(status=204, headers=H)
    if '/rpc/login_email' in u: return j('dev@x.test' if json.loads(q.post_data)['p_username']=='dev_1' else None)
    if '/auth/v1/token' in u:
        if json.loads(q.post_data)['password']!='pw123456': return j({'error':'invalid_grant','msg':'Invalid login credentials','code':'invalid_credentials'},400)
        import time; return j({'access_token':'x.y.z','token_type':'bearer','expires_in':3600,'expires_at':int(time.time())+3600,'refresh_token':'r','user':USER})
    if '/rest/v1/profiles' in u: return j({'username':'dev_1','name':'Dev'})
    if '/rpc/is_dev' in u: return j(True)
    if '/auth/v1/logout' in u: return route.fulfill(status=204, headers=H)
    return j({},404)
pg.route('https://mock.supabase.co/**', mock)
until(pg, "()=>!document.getElementById('bAcct').hidden")
chk('set: Tavern Account shows on the main and pause menus', pg.evaluate("!document.getElementById('bAcct').hidden&&!document.getElementById('bPAcct').hidden"))
pg.click('#bAcct')
chk('opens its screen, not signed in', pg.evaluate("document.getElementById('scr-acct').classList.contains('on')&&document.getElementById('acLine').textContent==='Not signed in.'"))
pg.fill('#acWho','dev_1'); pg.press('#acWho','KeyW')
chk('typing in the form does not reach the game keys', not pg.evaluate("__dbg().playing") and pg.evaluate("document.getElementById('scr-acct').classList.contains('on')"))
pg.fill('#acWho','dev_1'); pg.fill('#acPw','wrong'); pg.click('#acIn')
chk('wrong password: says incorrect', until(pg, "()=>/incorrect/.test(document.getElementById('acMsg').textContent)"))
pg.fill('#acWho','nobody'); pg.fill('#acPw','pw123456'); pg.click('#acIn')
chk('unknown username: says incorrect', until(pg, "()=>/incorrect/.test(document.getElementById('acMsg').textContent)&&document.getElementById('acWho').value==='nobody'"))
pg.fill('#acWho','dev_1'); pg.fill('#acPw','pw123456'); pg.click('#acIn')
chk('signs in by username: username and Dev shown', until(pg, "()=>document.getElementById('acLine').textContent==='Signed in as dev_1 (Dev), Dev'"), pg.evaluate("document.getElementById('acLine').textContent"))
chk('menu button names the account, form hidden, Sign Out shown', pg.evaluate("document.getElementById('bAcct').textContent==='Tavern Account: dev_1'&&document.getElementById('acForm').hidden&&!document.getElementById('acOut').hidden"))
pg.click('#acBack')
chk('Back returns to the main menu', pg.evaluate("document.getElementById('scr-main').classList.contains('on')"))
pg.reload(); ready(pg)
chk('the sign-in survives a reload', until(pg, "()=>document.getElementById('bAcct').textContent==='Tavern Account: dev_1'"))
pg.click('#bAcct'); pg.click('#acOut')
chk('Sign Out', until(pg, "()=>document.getElementById('acLine').textContent==='Not signed in.'&&document.getElementById('bAcct').textContent==='Tavern Account'"))
pg.fill('#acWho','DEV@x.test'); pg.fill('#acPw','pw123456'); pg.click('#acIn')
chk('signs in by email too', until(pg, "()=>/^Signed in as dev_1/.test(document.getElementById('acLine').textContent)"))
chk_errors(g, 'Failed to load resource')
done(g)
