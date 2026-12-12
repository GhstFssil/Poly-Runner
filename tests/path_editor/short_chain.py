# Short chain: a joined Seg Chain shorter than its Spacing keeps one seg (at its end), in the Path Editor and in the game; longer chains keep their count
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import json
from playwright.sync_api import sync_playwright
L = {"version": 2, "width": 9, "pieces": [{"len": 400}], "objects": [
    {"type": "segchain", "id": 1, "s": 20, "u": 0, "length": 60, "spacing": 12},
    {"type": "segchain", "id": 2, "after": 1, "turn": 0, "length": 5, "spacing": 12},
    {"type": "segchain", "id": 3, "after": 2, "turn": 0, "length": 36, "spacing": 12}]}
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1400, 'height': 900})
    pg.route('**/fonts.*/**', lambda r: r.abort()); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200])); pg.on('dialog', lambda d: d.accept())
    pg.goto(PE_URL); pe_ready(pg)
    pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}", json.dumps(L)); frames(pg)
    J = json.loads(pg.evaluate("document.getElementById('json').value"))
    cnt = [o.get('count') for o in J['objects']]
    chk('editor: the short joined chain has one seg, the others keep theirs', cnt == [6, 1, 3], cnt)
    chk('no page errors (editor)', not errs, errs[:3]); b.close()
from rig import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
pg.evaluate("j=>__sbStart(j)", L); ticks(pg, 0.5)
segs = pg.evaluate("(function(){var s=__dbg().SB.segs;return s.map(function(q){return [Math.round(q.x*10)/10,Math.round(q.z*10)/10]})})()")
chk('game: 6 + 1 + 3 segs built', len(segs) == 10, len(segs))
d = [round(((segs[i][0]-segs[i-1][0])**2+(segs[i][1]-segs[i-1][1])**2)**0.5, 1) for i in (6, 7)] if len(segs) == 10 else []
chk('game: the short chain\'s seg sits at its end, 5 past the joint, and the next chain carries on 12 past it', d == [5.0, 12.0], d)
chk_errors(g); done(g)
