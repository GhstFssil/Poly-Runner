# Brass (v210): Character Select offers her; playing as her is remembered; her card shows 70 Zips, twice Molly's collision box and no Strafe/Runner's Pose/Barrier;
# 2 raises no Barrier and Q/E no strafe; her Power Line takes her yellow; the Rig Editor has a Brass page with her own defaults (twice the size), stored in brassRig
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import sys, os
from rig import *
g=Rig(w=900,h=600,draw=False); pg=g.pg
ok=True
def chk(name, c, extra=''):
    global ok; ok = ok and bool(c); print('PASS' if c else 'FAIL', name, extra)
pg.evaluate("localStorage.removeItem('pr_char');localStorage.removeItem('brassRig')")
pg.click('#bChars'); pg.wait_for_timeout(300)
chk('Characters page: three cards', pg.evaluate("document.querySelectorAll('#charStats > div').length")==3)
card=pg.evaluate("document.querySelectorAll('#charStats > div')[2].textContent")
chk('Brass card: name, 70 Zips, height 7.2, no Barrier row', 'BRASS' in card and '70Zips' in card.replace(' ','') and 'Height7.2' in card.replace(' ','') and "No Strafe, Runner's Pose or Barrier" in card, card[:160])
pg.click('#chBack'); pg.click('#bLevels'); pg.wait_for_timeout(200)
pg.click('#bLevel1'); pg.wait_for_timeout(300)
btns=pg.evaluate("[...document.querySelectorAll('#pickCards .pickChar')].map(b=>b.textContent)")
chk('three Play buttons', btns==['Play as Molly (last time)','Play as Comet','Play as Brass'], btns)
pg.click("#pickCards .pickChar[data-ch=brass]"); pg.wait_for_timeout(3500)
chk('playing as Brass, remembered', pg.evaluate("__comet().char")=='brass' and pg.evaluate("localStorage.getItem('pr_char')")=='brass')
bg=pg.evaluate("getComputedStyle(document.getElementById('segline')).backgroundColor")
chk('Power Line is her yellow', bg in ('rgb(255, 194, 26)',), bg)
pg.evaluate("window.__fill&&__fill()")
x0=pg.evaluate("__dbg().x")
pg.keyboard.press('Digit2'); pg.wait_for_timeout(300)
chk('2 raises no Barrier', not pg.evaluate("__dbg().ballOn"))
pg.keyboard.press('KeyE'); pg.wait_for_timeout(300)
chk('E does not strafe her', abs(pg.evaluate("__dbg().x")-x0)<0.3, pg.evaluate("__dbg().x")-x0)
g.close(); g=Rig(w=1100,h=760); pg=g.pg
g.open(); g.click('#pages button[data-pg="brass"]', 2500)
chk('Rig Editor Brass page: twice the size, 70 Zips, 12 s', g.P('scale')==2 and g.P('stat.top')==70 and g.P('stat.accelT')==12, (g.P('scale'), g.P('stat.top'), g.P('stat.accelT')))
chk('Brass page heading', 'Brass' in g.ev(g.q('#rigH1')+".textContent"))
chk('Barrier, Runner\'s Pose and Sidestep modes hidden', g.ev("['barrier','set','step'].every(m=>getComputedStyle("+R+".querySelector('[data-m='+m+']')).display==='none')"))
g.slide('stat.top', 65, 200); g.click('#pages button[data-pg="molly"]', 1500)
chk('her stats are her own (Molly untouched, kept in brassRig)', g.P('stat.top')==80 and '"stat.top":65' in (pg.evaluate("localStorage.getItem('brassRig')") or ''), g.P('stat.top'))
print('ALL PASS' if ok else 'SOME FAILED')
g.close()
