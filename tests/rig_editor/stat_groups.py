# Stat groups: the Rig Editor's Stats tab lists every character stat once, under the headings Running, Grip and Turning, Slopes, Gravity and Air, Body, then the characters' own moves, names and values as before
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
HEADS = ['Running', 'Grip and Turning', 'Slopes', 'Gravity and Air', 'Body', "Molly's Moves", "Comet's Moves", 'Lock Heading (Molly and Comet)']
g = Rig(); g.open(); pg = g.pg
R = pg.evaluate("""()=>{var h=document.getElementById('rigHost').shadowRoot.getElementById('statRows'),out=[],cur=null;
 Array.prototype.forEach.call(h.children,function(c){if(c.tagName==='H3'){cur={h:c.textContent,rows:[]};out.push(cur);}else if(c.classList.contains('row')&&cur){var l=c.querySelector('label');cur.rows.push(l?l.textContent:'');}});return out}""")
chk('the headings, in order', [q['h'] for q in R] == HEADS, [q['h'] for q in R])
D = pg.evaluate("()=>__physDials.rows.filter(r=>!r.set).map(r=>r.l)")
got = [t for q in R for t in q['rows']]
chk('every stat once, under a heading, with its name unchanged (%d)' % len(D), sorted(got) == sorted(D) and len(got) == len(set(got)), sorted(set(got) ^ set(D)))
first = {q['h']: q['rows'][0] for q in R if q['rows']}
chk('Top Speed leads Running, Jump Height leads Gravity and Air, Hearts leads Body', first.get('Running') == 'Top Speed' and first.get('Gravity and Air') == 'Jump Height' and first.get('Body') == 'Hearts', first)
v = pg.evaluate("()=>{var s=document.getElementById('rigHost').shadowRoot.querySelector('#s_stat_top');return s?s.value:null}")
chk('values unchanged (Top Speed slider at 80)', v is not None and float(v) == 80, v)
chk_errors(g); done(g)
