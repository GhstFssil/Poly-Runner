# Inspector layout: for every stamp kind, labels are one or two words, the boxes with a fixed slot sit in it (Shape: row 6, column 1), every box has the same slot in the next-stamp panel as when placed, nothing runs off the side, and a typed value lands on the stamp
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from build import *
from check import *
import json
from playwright.sync_api import sync_playwright
SLOT = {'noat': [1, 1], 'after': [1, 1], 'layer': [1, 2], 'X': [2, 1], 's': [2, 1], 'Z': [2, 2], 'u': [2, 2], 'rot': [3, 1], 'th': [3, 1], 'turn': [3, 1], 'ya': [3, 2],
        'len': [4, 1], 'd': [4, 1], 'r': [4, 1], 'w': [4, 2], 'hgt': [5, 1], 'h': [5, 1], 'bend': [5, 2], 'follow': [6, 1]}
PLACED_ONLY = {'after', 'addlink', 'angSet', 's', 'u', 'noat'}   # boxes only a placed stamp has (or that the click sets), which go in their slot or last
SKIP = {'select', 'erase', 'pathdraw', 'stretch', 'forest', 'preset', 'crag'}
READ = """()=>{var I=document.getElementById('insp'),ir=I.getBoundingClientRect(),out={over:I.scrollWidth>I.clientWidth+1,boxes:[]};
 I.querySelectorAll('.fields > label').forEach(function(c){var q=c.querySelector('[data-ok]');if(!q)return;var tn=c.firstChild,r=c.getBoundingClientRect();
  out.boxes.push({k:q.dataset.ok,t:tn&&tn.nodeType===3?tn.nodeValue.trim():'',row:c.style.gridRow,col:c.style.gridColumn,off:r.right>ir.right+1||r.left<ir.left-1})});return out}"""
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1500, 'height': 900}); pg.route('**/fonts.*/**', lambda r: r.abort())
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
    pg.goto(PE_URL); pe_ready(pg)
    base = {"version": 2, "width": 9, "pieces": [{"len": 300}], "objects": [{"type": "start", "id": 1, "s": 10, "u": 0}]}
    load = lambda j: (pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}", json.dumps(j)), frames(pg))
    J = lambda: json.loads(pg.evaluate("document.getElementById('json').value"))
    tools = [t for t in pg.evaluate("Array.from(document.querySelectorAll('#tools [data-tool]')).map(b=>b.dataset.tool)") if t not in SKIP]
    bx = pg.locator('#cv').bounding_box(); cx = bx['x'] + bx['width'] * 0.7; cy = bx['y'] + bx['height'] * 0.3
    tool = lambda t: pg.evaluate("t=>document.querySelector('#tools [data-tool=\"'+t+'\"]').click()", t)
    long_, wrong, moved, over, seen = [], [], [], [], 0
    for t in tools:
        load(base); tool(t); frames(pg); gh = pg.evaluate(READ)
        pg.mouse.click(cx, cy); frames(pg)
        pg.locator('body').click(position={'x': 3, 'y': 3}); pg.keyboard.press('s'); frames(pg); pg.mouse.click(cx, cy); frames(pg); pl = pg.evaluate(READ)
        if not pl['boxes']: continue
        seen += 1
        for side, R in (('next', gh), ('placed', pl)):
            if R['over'] or any(q['off'] for q in R['boxes']): over.append((t, side))
            for q in R['boxes']:
                if len(q['t'].split()) > 2: long_.append((t, q['t']))
                if q['k'] in SLOT and [int(q['row'] or 0), int(q['col'] or 0)] != SLOT[q['k']]: wrong.append((t, side, q['k'], q['row'], q['col']))
        G = {q['k']: (q['row'], q['col']) for q in gh['boxes']}
        for q in pl['boxes']:
            if q['k'] in G and q['k'] not in PLACED_ONLY and G[q['k']] != (q['row'], q['col']): moved.append((t, q['k'], G[q['k']], (q['row'], q['col'])))
    chk('every kind read, placed and before placing (%d kinds)' % len(tools), seen == len(tools), seen)
    chk('labels are one or two words', not long_, long_[:8])
    chk('boxes with a fixed slot sit in it (Shape: row 6, column 1)', not wrong, wrong[:8])
    chk('every box has the same slot before placing as placed', not moved, moved[:8])
    chk('nothing runs off the side of the inspector', not over, over[:8])
    # a typed value and the Shape set in the next-stamp panel land on the stamp
    load(base); tool('segchain'); frames(pg)
    shp = pg.evaluate("(()=>{var c=document.querySelector('#insp select[data-ok=follow]');if(!c)return null;var l=c.closest('label');return [l.style.gridRow,l.style.gridColumn]})()")
    chk('Seg Chain, next stamp: the Shape box is at row 6, column 1', shp == ['6', '1'], shp)
    pg.select_option('#insp select[data-ok=follow]', '0'); frames(pg)
    pg.fill('#insp input[data-ok=len]', '77'); pg.locator('#insp input[data-ok=len]').dispatch_event('change'); frames(pg)
    pg.mouse.click(cx, cy); frames(pg)
    sc = [o for o in J()['objects'] if o['type'] == 'segchain']
    chk('typed Length and Shape land on the placed Seg Chain', len(sc) == 1 and sc[0].get('length') == 77 and sc[0].get('follow') is False, sc)
    chk('no page errors', not errs, errs[:3]); b.close(); done()
