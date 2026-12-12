# Layer moves: stamps moved onto a hidden or locked layer leave the selection (Layer box, Move All to Layer, a type section's Layer box); Layer-Split Overlap skips locked layers; unknown stamp types are left out on load
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import json
from playwright.sync_api import sync_playwright
LY = [{"id": 1, "name": "A"}, {"id": 2, "name": "B", "locked": True}, {"id": 3, "name": "C", "visible": False}]
PILE = {"version": 2, "width": 9, "pieces": [{"len": 300}], "layers": LY, "objects": [{"type": "tree", "id": i, "s": 100, "u": 0, "layer": 1} for i in (1, 2, 3)]}
ONE = {"version": 2, "width": 9, "pieces": [{"len": 300}], "layers": LY, "objects": [{"type": "tree", "id": 1, "s": 50, "u": 0, "layer": 1}, {"type": "tree", "id": 2, "s": 150, "u": 0, "layer": 2}]}
ODD = {"version": 2, "width": 9, "pieces": [{"len": 300}], "objects": [{"type": "tree", "id": 1, "s": 50, "u": 0}, {"type": "frobnicator", "id": 2, "s": 80, "u": 0}, {"type": "seg", "id": 3, "s": 90, "u": 0}]}
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1400, 'height': 900})
    pg.route('**/fonts.*/**', lambda r: r.abort()); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200])); pg.on('dialog', lambda d: d.accept())
    pg.goto(PE_URL); pe_ready(pg)
    J = lambda: json.loads(pg.evaluate("document.getElementById('json').value"))
    msg = lambda: pg.evaluate("document.getElementById('msg').textContent")
    head = lambda: pg.evaluate("(()=>{const e=document.getElementById('insp');return e.hidden?'':e.querySelector('.head').textContent})()")
    def load(L): pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}", json.dumps(L)); frames(pg)
    def sel_all(): pg.evaluate("document.querySelector('#tools [data-tool=\"select\"]').click()"); pg.mouse.move(700, 450); pg.keyboard.press('Control+a'); frames(pg)
    # Layer-Split Overlap: three trees piled on A; B below it is locked, so the pile goes A, C, then a new layer
    load(PILE); sel_all()
    chk('the pile of three is selected', head().startswith('3 stamps selected'), head())
    pg.click('#insp button[data-gact=split]'); frames(pg)
    ls = [o.get('layer', 1) for o in J()['objects']]
    chk('split: one stays on A, none goes onto locked B, one onto C, one onto a new layer', ls[0] == 1 and ls[1] == 3 and 2 not in ls and ls[2] not in (1, 2, 3), (ls, msg()))
    chk('split: all three still selected (C was shown, the new layer is open)', head().startswith('3 stamps selected'), head())
    # Move All to Layer onto locked B: they leave the selection
    load(PILE); sel_all()
    pg.select_option('#insp select[data-gk=layer]', '2'); frames(pg)
    ls = [o.get('layer', 1) for o in J()['objects']]
    chk('Move All to Layer B (locked): all moved, none left selected', ls == [2, 2, 2] and head() == '', (ls, head()))
    # A type section's Layer box (several stamps of one type) onto hidden C
    load(PILE); sel_all()
    pg.select_option('#insp .grp select[data-ok=layer]', '3'); frames(pg)
    ls = [o.get('layer', 1) for o in J()['objects']]
    chk("a type section's Layer box to C (hidden): all moved, none left selected", ls == [3, 3, 3] and head() == '', (ls, head()))
    # The Layer box of one stamp, onto hidden C
    load(ONE); sel_all()
    chk('one stamp selected (the other is on locked B)', head() != '' and 'stamps selected' not in head(), head())
    pg.select_option('#insp select[data-ok=layer]', '3'); frames(pg)
    ls = [o.get('layer', 1) for o in J()['objects']]
    chk('Layer box to C (hidden): moved, and no longer selected', ls == [3, 2] and head() == '', (ls, head()))
    # A file with a stamp type the editor doesn't know
    load(ODD)
    ts = [o.get('type') for o in J()['objects']]
    chk('an unknown stamp type is left out on load, the rest kept', ts == ['tree', 'seg'], ts)
    chk('the message says one was left out', 'Left out 1 stamp' in msg(), msg())
    sel_all(); chk('Select All after it works', head().startswith('2 stamps selected'), head())
    chk('no page errors', not errs, errs[:3]); b.close(); done()
