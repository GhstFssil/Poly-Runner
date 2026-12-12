# Labels (Rig Editor): headings, buttons, tabs, field and stat names are in Title Case (GLOSSARY.md, Labels); a sentence after a colon and text in parentheses are left alone
import sys, os, re; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
SMALL = {'a', 'an', 'the', 'and', 'but', 'or', 'nor', 'for', 'so', 'yet', 'as', 'at', 'by', 'in', 'of', 'on', 'to', 'per', 'via', 'vs'}   # tcLabel's small words
UNITS = {'cm', 'm', 's', 'ms', 'x', 'deg'}
def bad(t):
    t = re.sub(r'\([^)]*\)', ' ', t).split(': ')[0]           # parentheses left out; after a colon may be a sentence
    out = []
    for i, w in enumerate(re.findall(r"[A-Za-z][A-Za-z']*(?:-[A-Za-z][A-Za-z']*)*", t)):
        for k, part in enumerate(w.split('-')):
            if (i or k) and part.lower() in SMALL and not k: continue
            if part[0].islower() and part not in UNITS: out.append(w); break
    return out
g = Rig(); g.open(); pg = g.pg
labs = pg.evaluate("""()=>{var R=document.getElementById('rigHost').shadowRoot,out=[];
 R.querySelectorAll('h1,h2,h3,h4,button,.tab,[role=tab],label,summary,option').forEach(function(e){
  var c=e.cloneNode(true);c.querySelectorAll('input,select,textarea,kbd,.k,option').forEach(function(q){q.remove()});
  var t=(c.textContent||'').replace(/\\s+/g,' ').trim();if(t&&t.length<60)out.push(t)});return out}""")
chk('labels found', len(labs) > 40, len(labs))
off = sorted({t for t in labs if bad(t)})
chk('every label is in Title Case', not off, off[:20])
for t in ['Points Tool', 'Hair Locks', 'Draw Tool', 'Cycle', 'See-Through']:
    chk('label "%s" shows' % t, t in labs)
chk_errors(g); done(g)
