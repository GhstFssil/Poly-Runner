# Rig Editor undo (stage 5, 2026-12-01): Ctrl+Z undoes each saved change and Ctrl+Y (or Ctrl+Shift+Z) redoes it; one slider drag is one step; a new change after
# an undo drops what could be redone; each runner has her own history; the Mobs, Comet and Brass rows show the undone values; locks added and Ctrl+R mirror copies undo too; the undone stats are what is saved
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys, os, json
from rig import *
D="document.getElementById('rigHost').__rigdbg()"
def key(k): g.pg.keyboard.press(k); g.settle()
def apart(): g.pg.wait_for_timeout(800)   # timed input: changes closer than UNDO_JOIN (0.6 s) are one undo step
def saved(k, store='runnerRig2'): return g.ev("([s,k])=>JSON.parse(localStorage.getItem(s))[k]", [store,k])
IDS="()=>%s.locks().map(function(l){return l.id})"%D

g=Rig(w=1000,h=760); g.open()
g.click('#chips .chip[data-id="Hair"]')
v0=g.P('hairVol'); s0=g.P('hair.spread')
g.typed('hairVol',1.2); apart(); g.typed('hair.spread',12); apart()
key('Control+z')
chk('Ctrl+Z undoes the last change', g.P('hair.spread')==s0 and g.P('hairVol')==1.2, (g.P('hair.spread'),g.P('hairVol')))
chk('the panel shows it', g.ev("()=>%s.querySelector('#s_hair_spread').value"%R)==str(s0), g.ev("()=>%s.querySelector('#s_hair_spread').value"%R))
chk('and it is what is saved', saved('hair.spread')==s0)
key('Control+z')
chk('again: the one before', g.P('hairVol')==v0)
key('Control+z')
chk('nothing more to undo', 'Nothing to undo' in g.status(), g.status())
key('Control+y'); key('Control+Shift+z')
chk('Ctrl+Y and Ctrl+Shift+Z redo both', g.P('hairVol')==1.2 and g.P('hair.spread')==12)
for v in (13,14,15,16,17,18): g.slide('hair.spread',v,False); g.pg.wait_for_timeout(40)   # one drag: steps closer than UNDO_JOIN
g.settle(); apart(); key('Control+z')
chk('one slider drag is one step', g.P('hair.spread')==12, g.P('hair.spread'))
g.typed('hairVol',1.1); apart(); key('Control+y')
chk('a new change after an undo: nothing to redo', 'Nothing to redo' in g.status() and g.P('hairVol')==1.1, g.status())

# locks and mirror copies
n0=g.ev(IDS)
g.ev("()=>{var d=%s;d.locks().push({id:'lock20',a:40,b:30,up:0,len:5,thick:3,curl:0,ang:0,flip:0,solo:0});}"%D); g.typed('hairVol',1.15); apart()   # saved with the change
g.ev("()=>{var d=%s;d.ui.sel='Hair';d.ptMirror(true)}"%D); g.settle(); apart()
n1=g.ev(IDS); key('Control+z')
chk('Ctrl+R mirror copies undo in one step', len(n1)==len(n0)+2 and g.ev(IDS)==n0+['lock20'], (n0,n1,g.ev(IDS)))

# each runner her own history
g.click('#pages button[data-pg="comet"]'); g.click('#chips .chip[data-id="Hair"]')
c0=g.P('hair.spread'); g.typed('hair.spread',30); apart()
g.click('#pages button[data-pg="molly"]'); m0=g.P('hair.spread')
key('Control+z')
chk('Molly\'s undo leaves Comet alone', saved('hair.spread','cometRig')==30)
g.click('#pages button[data-pg="comet"]'); key('Control+z')
chk('Comet\'s undo is her own', g.P('hair.spread')==c0 and saved('hair.spread','cometRig')==c0, (c0,g.P('hair.spread')))
# the Mobs page's, Comet's and Brass's own stats show the undone values too
for page,k in (('mobs','mn.min.top'),('comet','comet.hov.top'),('brass','brass.punch.reach')):
    g.click('#pages button[data-pg="%s"]'%page)
    inp=lambda: float(g.ev("k=>%s.querySelector('#s_'+k.replace(/\\./g,'_')).value"%R, k))
    v=g.P(k); apart(); g.typed(k,v+2); apart(); key('Control+z')
    chk('%s page: undo puts the old value back in its row'%page, g.P(k)==v and inp()==v, (v,g.P(k),inp()))
errs=[e for e in g.errs if 'flatShading' not in e and 'ERR_FAILED' not in e and 'GPU stall' not in e]
chk('no errors', not errs, errs[:3])
g.close()
done()
