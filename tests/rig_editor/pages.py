# Pages: the Rig Editor's Molly / Comet / Mobs pages. Comet's stats are her own (cometRig), start as Molly's, and her Save to Game keeps her model apart; Mobs has the minion tabs
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys
from rig import *
SP=sys.argv[1] if len(sys.argv)>1 else '/tmp'
g=Rig(w=1100,h=760); g.open(); pg=g.pg
vis=lambda sel: g.ev("s=>{var e=document.getElementById('rigHost').shadowRoot.querySelector(s);return !!e&&getComputedStyle(e).display!=='none'}",sel)
chk('Molly page: stats and Barrier, no Comet or Mobs boxes', vis('#statBox') and vis('[data-m=barrier]') and not vis('#cometBox') and not vis('#mobBox'))
g.typed('stat.top',91)
g.click('#pages button[data-pg="comet"]')
h=g.ev(g.q('#rigH1')+'.textContent'); chk('Comet page: her title, stats and Comet box, no Barrier or Mobs', h=='Comet: Rig Editor' and vis('#statBox') and vis('#cometBox') and not vis('#mobBox') and not vis('[data-m=barrier]'), h)
v=g.ev(R+".querySelector('#s_stat_top').value"); chk('Comet starts with her own defaults (top speed 50)', v=='50', v)
a,b=g.typed('stat.top',70), g.typed('comet.star.range',75); chk('her typed stats take', a=='70|70' and b=='75|75', (a,b))
pg.screenshot(path=SP+'/rig_comet.png')
g.click('#pages button[data-pg="mobs"]')
t=g.ev("[...document.getElementById('rigHost').shadowRoot.querySelectorAll('#minTabs button')].map(b=>b.textContent)"); chk('Mobs page: the three mob tabs and the Mobs box only', t==['Minions','Big Minions','Roost Gazers'] and vis('#mobBox') and not vis('#statBox') and not vis('#chips') and not vis('#modes'), t)
g.click('#minTabs button[data-mt="big"]'); t=g.ev(g.q('#minNote')+'.textContent'); chk('the Big Minions tab says its game height', t.startswith('Big Minion:') and 'tall in the game' in t, t)
pg.screenshot(path=SP+'/rig_mobs.png')
g.click('#pages button[data-pg="molly"]'); h=g.ev(g.q('#rigH1')+'.textContent'); chk('back to Molly: the heading in Title Case as on opening', h=='Molly: Rig Editor', h); v=g.ev(R+".querySelector('#s_stat_top').value"); chk('back to Molly: her own top speed', v=='91', v)
st=pg.evaluate("[JSON.parse(localStorage.getItem('runnerRig2'))['stat.top'],JSON.parse(localStorage.getItem('cometRig'))['stat.top'],JSON.parse(localStorage.getItem('cometRig'))['comet.star.range']]")
chk('stored apart: Molly top, Comet top, Comet star range', st==[91,70,75], st)
g.click('#pages button[data-pg="comet"]'); g.click('#exportGlb',0); until(g.pg, "()=>/Saved\\.|could not/.test(%s.textContent)"%g.q('#status'), 30000); chk("Comet's Save to Game", g.status().startswith('Saved'), g.status())
g.close_editor()
c=pg.evaluate('__comet()'); chk('the game still plays Molly, at her top speed', c['char']=='molly' and c['top']==91, (c['char'],c['top']))
pg.evaluate("__setChar('comet')"); until(pg, "__comet().char==='comet'", 5000); chk('as Comet: her own top speed', pg.evaluate('__comet().top')==70, pg.evaluate('__comet().top'))

chk_errors(g); done(g)
