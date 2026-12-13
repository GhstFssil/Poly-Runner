# Tip text: typing into a placed tip's Text box makes one undo step of its own; Undo brings back the old text and nothing else
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import json
from playwright.sync_api import sync_playwright
T = lambda i, s, tx: {"type": "tip", "id": i, "s": s, "u": 0, "text": tx}
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1400, 'height': 900})
    pg.route('**/fonts.*/**', lambda r: r.abort()); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200])); pg.on('dialog', lambda d: d.accept())
    pg.goto(PE_URL); pe_ready(pg)
    J = lambda: json.loads(pg.evaluate("document.getElementById('json').value"))
    head = lambda: pg.evaluate("(()=>{const e=document.getElementById('insp');return e.hidden?'':e.querySelector('.head').textContent})()")
    def load(L): pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}", json.dumps(L)); frames(pg)
    def sel_all(): pg.evaluate("document.querySelector('#tools [data-tool=\"select\"]').click()"); pg.mouse.move(700, 450); pg.keyboard.press('Control+a'); frames(pg)
    def width(v): pg.evaluate("v=>{const w=document.getElementById('width');w.value=v;w.dispatchEvent(new Event('change'))}", v); frames(pg)
    def undo(): pg.click('#undo'); frames(pg)
    texts = lambda: [o['text'] for o in J()['objects'] if o['type'] == 'tip']
    for name, L in (('one tip', [T(1, 50, 'old')]), ('a tip among others', [{"type": "tree", "id": 2, "s": 150, "u": 0, "layer": 2}, T(1, 50, 'old')])):
        load({"version": 2, "width": 9, "pieces": [{"len": 300}], "layers": [{"id": 1, "name": "A"}, {"id": 2, "name": "B", "visible": False}], "objects": L}); sel_all()
        width('20')
        pg.click('#insp textarea'); pg.keyboard.press('End'); pg.keyboard.type('NEW'); frames(pg)
        chk(name + ': the text is set as it is typed', all(t == 'oldNEW' for t in texts()), texts())
        undo()
        chk(name + ': one Undo brings back the old text', all(t == 'old' for t in texts()), texts())
        chk(name + ': and leaves the edit before it', J()['width'] == 20, J()['width'])
        undo()
        chk(name + ': the next Undo takes back that edit', J()['width'] == 9 and all(t == 'old' for t in texts()), (J()['width'], texts()))
    # the next-stamp panel (Tip tool, the placed tip still selected): its text is for the next tip, never the placed one
    load({"version": 2, "width": 9, "pieces": [{"len": 300}], "objects": [T(1, 50, 'old')]}); sel_all()
    pg.evaluate("document.querySelector('#tools [data-tool=\"tip\"]').click()"); frames(pg)
    pg.click('#insp textarea'); pg.keyboard.press('Control+a'); pg.keyboard.type('next one'); frames(pg); pg.keyboard.press('Tab'); frames(pg)
    chk('typing in the next-stamp panel leaves the placed tip alone', texts() == ['old'], texts())
    chk('the panel keeps the text for the next tip', pg.evaluate("document.querySelector('#insp textarea').value") == 'next one', pg.evaluate("document.querySelector('#insp textarea').value"))
    chk('no page errors', not errs, errs[:3]); b.close(); done()
