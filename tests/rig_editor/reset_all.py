# Reset All: Molly's defaults are her shipped settings, a clean browser opens on them, and Reset All puts every changed stat and its slider back
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
D="document.getElementById('rigHost').__rigdbg()"
def js(x): return json.loads(g.ev("JSON.stringify(%s)"%x))

g=Rig(draw=False); g.open()
emb=json.loads(g.ev("document.getElementById('molly-settings').textContent"))
P0=js(D+".P"); DEF=js(D+".DEF")
diff=[(k,DEF[k],emb[k]) for k in emb if k in DEF and DEF[k]!=emb[k]]
chk('the defaults are the shipped settings', not diff, diff[:5])
chk('a clean browser opens on the defaults', P0==DEF, [(k,P0.get(k),DEF[k]) for k in DEF if P0.get(k)!=DEF[k]][:5])

g.ev(g.q('#statBox')+".open=true")
g.click('#modes [data-m="run"]'); g.click('#chips [data-id="Thigh"]')
g.typed('stat.top',123); g.typed('runM.stride',55); g.typed('Thigh.dia',30)
chk('the changes took', g.P('stat.top')!=DEF['stat.top'] and g.P('runM.stride')!=DEF['runM.stride'] and g.P('Thigh.dia')!=DEF['Thigh.dia'])
g.click('#resetAll')
chk('Reset All puts every stat back', until(g.pg, "([d,D])=>JSON.stringify(eval(d).P)===JSON.stringify(D)", arg=[D,DEF]), [(k,g.P(k)) for k in ('stat.top','runM.stride','Thigh.dia')])
for k in ('stat.top','runM.stride'):
    shown=g.ev(g.q('#s_'+k.replace('.','_'))+".value")
    chk('the %s slider shows it'%k, float(shown)==DEF[k], (shown,DEF[k]))
card=re.findall(r'TOP SPEED\s+([\d.]+)', g.ev(g.q('#statLive')+".innerText"))
chk('the stat card shows it', bool(card) and float(card[0])==DEF['stat.top'], (card, DEF['stat.top']))
chk_errors(g, 'GPU stall')
done(g)
