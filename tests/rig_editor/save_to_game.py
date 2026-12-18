# Save to Game: saving works from the run, rest, jump (in wireframe) and Barrier preview modes and updates Molly in the game, the slide's hold time reaches the game, and a big build is kept
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
D="document.getElementById('rigHost').__rigdbg()"
SAVED='Saved. Molly is updated in the game.'
def molly(): return json.loads(g.ev("JSON.stringify(__molly())"))
def save(ms=20000):
    g.ev(g.q('#status')+".textContent=''"); g.click('#exportGlb')
    return until(g.pg, "s=>(%s.textContent||'').indexOf(s)>=0"%g.q('#status'), ms, SAVED)
def ok(m, verts): return m['on'] and m['nan']==0 and m['verts']==verts and m['stored']>0

g=Rig(draw=False); g.open()
m0=molly()
chk('the game has the built-in Molly', m0['on'] and m0['nan']==0 and m0['stored']==0, m0)
for label,steps in [('the run mode',[]),
                    ('the rest mode',['#modes [data-m="rest"]']),
                    ('the jump in wireframe',['#wire','#modes2 [data-m="jump"]']),
                    ('the Barrier mode',['#wire','#modes2 [data-m="barrier"]'])]:
    for s in steps: g.click(s)
    saved=save(); m=molly()
    chk('Save to Game from '+label, saved and ok(m, m0['verts']), (g.status(), m['on'], m['nan'], m['verts'], m['stored']))
g.click('#modes2 [data-m="slide"]')
g.typed('m.slide.3.t',50)
saved=save(); m=molly()
frac=round(m['hold'][0]/m['durs'][5],3)
chk('the slide held at 50% in the editor is held at 50% in the game', saved and g.P('m.slide.3.t')==0.5 and frac==0.5, (g.P('m.slide.3.t'),frac))
chk('the faceplant hold is untouched', round(m['hold'][1]/m['durs'][6],3)==m0['holdF']['Faceplant'], (m['hold'],m['durs'][6]))
g.click('#resetAnim')

st=m['stored']
g.typed('sides',48); g.typed('rings',8); until(g.pg, "()=>!%s.isDirty()"%D, 15000)
saved=save(40000); m=molly()
chk('a big build (48 sides) is saved and kept', saved and m['on'] and m['nan']==0 and m['stored']>st and m['verts']>m0['verts'], (g.status(), st, m['stored'], m['verts']))
chk_errors(g, 'GPU stall')
done(g)
