# Copy Settings: the Physics panel's button copies every dial's value, the ones changed from their defaults listed first, and shows the text to copy by hand
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=900, h=700, draw=False); pg = g.pg
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
J = {'width': 9, 'terrain': 'grass', 'pieces': [{'t': 'straight', 'len': 800}], 'objects': []}
pg.evaluate("j=>__sbStart(j)", J); ticks(pg, 1.2)
pg.keyboard.press('Escape'); until(pg, "()=>!__dbg().playing", 3000)
pg.evaluate("()=>{document.getElementById('bDev').click();document.getElementById('dvphysPanel').click();}")
until(pg, "()=>document.getElementById('scr-phys').classList.contains('on')", 3000)
t = pg.evaluate("__physSettingsText()")
n = pg.evaluate("__physDials.rows.length")
chk('defaults: nothing listed as changed, every dial listed', 'Changed from default (0)' in t and t.split('All dials:')[1].strip().count('\n') + 1 == n, (n, t[:200]))
pg.evaluate("()=>__physDials.set('phys.scrub', 0.5)")
t = pg.evaluate("__physSettingsText()")
head = t.split('All dials:')[0]
chk('a changed built-in dial: listed as changed with its value and default', 'Changed from default (1)' in head and 'phys.scrub = 0.5 x (default 0.1)' in head, head)
chk('the version and the character are named', 'v' in t.split('\n')[0] and 'Molly' in t.split('\n')[0], t.split('\n')[0])
pg.context.grant_permissions(['clipboard-read', 'clipboard-write'])
pg.evaluate("()=>document.getElementById('physCopy').click()")
until(pg, "()=>!document.getElementById('physCopyText').hidden", 3000)
chk('the button: the text shows in the box below it', 'phys.scrub = 0.5' in pg.evaluate("document.getElementById('physCopyText').value"))
until(pg, "()=>document.getElementById('physCopy').textContent!=='Copy Settings'", 3000)
chk('the button: says Copied (or how to copy by hand)', pg.evaluate("document.getElementById('physCopy').textContent") in ('Copied', 'Select and copy the text below'), pg.evaluate("document.getElementById('physCopy').textContent"))
pg.evaluate("()=>__physDials.reset()")
chk_errors(g)
done(g)
