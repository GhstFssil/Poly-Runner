# Load refused: a file that fails part way through loading (a null segment, a null extra path) leaves the layout as it was, editable, with the box's text kept and no empty undo step
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import json
from playwright.sync_api import sync_playwright
GOOD={"version":2,"width":9,"pieces":[{"len":200}],"objects":[{"type":"tree","id":5,"x":3,"z":-20}]}
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':900}); pg.route('**/fonts.*/**', lambda r: r.abort()); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
    pg.goto(PE_URL); pe_ready(pg)
    val=lambda i: pg.evaluate("i=>document.getElementById(i).value||document.getElementById(i).textContent", i)
    def load(t): pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}", t); frames(pg)
    for bad in ['{"pieces":[null]}', '{"pieces":[{"len":100}],"extraPaths":[null]}', '{"pieces":{}}']:
        load('{"pieces":[{"len":300}]}'); load(json.dumps(GOOD)); good=val('json'); stats=val('stats'); errs.clear()
        load(bad)
        chk('%s is refused'%bad, val('msg')=='That is not a path file.', val('msg'))
        chk('%s: the box keeps the text to fix'%bad, val('json')==bad)
        chk('%s: the layout is as it was'%bad, val('stats')==stats, val('stats'))
        pg.locator('#pieces [data-p="0"] button[data-act="addSeg"]').first.click(); frames(pg)
        chk('%s: the layout can still be edited'%bad, val('stats')!=stats and not errs, errs)
        pg.click('#undo'); frames(pg)
        chk('%s: one undo takes back the edit'%bad, val('json')==good)
        pg.click('#undo'); frames(pg)
        chk('%s: the next undo goes to the layout before the good one, with no empty step'%bad, '"len": 300' in val('json'))
    pg.reload(); pe_ready(pg); frames(pg)
    chk('after a reload the saved layout is a good one', '"len": 300' in val('json') and not errs, errs)
    chk('no page errors: %s'%errs, not errs)
    b.close()
done()
