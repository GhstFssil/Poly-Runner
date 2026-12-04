# Comet modes: in the Rig Editor, Comet's Star Throw, Hover and Fly modes show her pose and stars and their stats change them
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys
from rig import *
SP=sys.argv[1] if len(sys.argv)>1 else '/tmp'
g=Rig(w=1100,h=760); g.open(); pg=g.pg
vis=lambda sel: g.ev("s=>{var e=document.getElementById('rigHost').shadowRoot.querySelector(s);return !!e&&getComputedStyle(e).display!=='none'}",sel)
chk('the Molly page has no Star Throw button', not vis('[data-m=cThrow]'))
g.click('#pages button[data-pg="comet"]',1500); chk('the Comet page has Star Throw, Hover and Fly', vis('[data-m=cThrow]') and vis('[data-m=cHover]') and vis('[data-m=cFly]'))
g.click('#views button[data-v="tq"]',300)
for m,ph in [('cThrow',0.3),('cThrow',0.62),('cHover',0.25),('cFly',0.3)]:
    g.click('#modes2 button[data-m="%s"]'%m,500)
    g.ev("p=>{var R=document.getElementById('rigHost').shadowRoot;var e=R.querySelector('#phase');e.value=p;e.dispatchEvent(new Event('input',{bubbles:true}))}",str(ph)); pg.wait_for_timeout(700)
    n=g.ev(R+".querySelectorAll('#animSec input[type=range]').length")
    pg.screenshot(path=SP+'/ed_%s_%s.png'%(m,ph)); t=g.ev(g.q('#animTitle')+'.textContent'); chk('%s at %s: its stats and title'%(m,ph), n>0 and t=={'cThrow':'Star Throw animation','cHover':'Hover animation','cFly':'Fly animation'}[m], (n,t))
g.click('#modes2 button[data-m="cFly"]',300); chk('Fly: a typed arm raise takes', g.typed('comet.pf.aLp',90,400)=='90|90'); pg.screenshot(path=SP+'/ed_cFly_edit.png')
chk_errors(g); done(g)
