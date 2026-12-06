# Type sections: with ledges on the path, free and joined selected together, a box only some of them have (Start, Across, Rotation) changes only those; the others keep their place and nothing turns null
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import json
from playwright.sync_api import sync_playwright
ON={"type":"ledge","id":1,"s":50,"u":0,"len":40,"w":4,"hgt":5}
FREE={"type":"ledge","id":2,"follow":False,"x":60,"z":-100,"th":0,"bend":0,"len":40,"w":4,"hgt":5}
JOIN={"type":"ledge","id":3,"after":2,"turn":0,"bend":0,"len":40,"w":4,"hgt":5}
def nulls(v): return any(nulls(x) for x in (v.values() if isinstance(v,dict) else v)) if isinstance(v,(dict,list)) else v is None
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':900}); pg.route('**/fonts.*/**', lambda r: r.abort()); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
    pg.goto(PE_URL); pe_ready(pg)
    cv=pg.locator('#cv').bounding_box()
    objs=lambda: {o['id']:o for o in json.loads(pg.evaluate("document.getElementById('json').value"))['objects']}
    def run(order, edits):
        pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}",json.dumps({"version":2,"width":9,"pieces":[{"len":400}],"objects":order})); frames(pg)
        pg.mouse.click(cv['x']+cv['width']*0.98, cv['y']+cv['height']*0.98); pg.keyboard.press('Control+a'); frames(pg)
        before=objs()
        for k,v in edits:
            e=pg.locator('#insp .grp[data-gt="ledge"] [data-ok="%s"]'%k)
            chk('the ledge section has a %s box'%k, e.count()==1)
            if e.count(): e.fill(v); e.press('Tab'); frames(pg)
        return before, objs()
    # the first is on the path: Start and Across show; they move it and leave the free and the joined ledge alone
    b0,a=run([ON,FREE,JOIN],[('s','120'),('u','3')])
    chk('the ledge on the path takes Start and Across: %s'%a[1], a[1].get('s')==120 and a[1].get('u')==3)
    chk('the free ledge keeps its place: %s'%a[2], a[2]==b0[2])
    chk('the joined ledge is unchanged: %s'%a[3], a[3]==b0[3])
    chk('no null in the export', not nulls(a))
    # the first is free: Rotation shows; it turns it and leaves the ledge on the path alone
    b0,a=run([FREE,ON,JOIN],[('th','45')])
    chk('the free ledge takes Rotation: %s'%a[2], a[2].get('rot')==45 and a[2].get('x')==60)
    chk('the ledge on the path is unchanged: %s'%a[1], a[1]==b0[1])
    chk('the joined ledge is unchanged: %s'%a[3], a[3]==b0[3])
    chk('no null in the export', not nulls(a))
    # a box every one of them has still sets them all
    b0,a=run([ON,FREE,JOIN],[('hgt','9')])
    chk('Height sets all three', all(a[i].get('height')==9 for i in (1,2,3)), [a[i].get('height') for i in (1,2,3)])
    chk('no page errors: %s'%errs, not errs)
    b.close()
done()
