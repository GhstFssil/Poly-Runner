# File values: a layout file's Width is held to 2 to 40 and a number given as text reads as the boxes read it (Path Editor and game); a stamp's X / Z boxes stop at 99999; joined chains past 61 pieces lay out in order, and a long loop is broken on load
import sys, os, json; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
from playwright.sync_api import sync_playwright
from rig import *
s = open(PE_FILE).read()
s = s.replace("  function at(s) {\n", "  window.__pe = { ends: function () { return S.objs.map(function (o) { return Math.round(shapeAt(o, o.len).z); }); } };\n  function at(s) {\n", 1)
open('/tmp/polyrun-work/pe_file_values.html', 'w').write(s)
def lay(objs, **kw): return dict({"version": 2, "width": 9, "pieces": [{"len": 400}], "objects": objs}, **kw)
TEXT = [{"type": "tree", "id": 1, "x": "abc", "z": "25", "rot": "north"}]
def chain(n):
    first = {"type": "segchain", "id": 1, "follow": False, "x": 0, "z": 0, "heading": 0, "length": 10, "spacing": 10}
    return [first] + [{"type": "segchain", "id": i, "after": i - 1, "turn": 0, "length": 10, "spacing": 10} for i in range(2, n + 1)]
loop = chain(120); loop[0]["after"] = 120
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1400, 'height': 900}); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200])); pg.route('**/fonts.*/**', lambda r: r.abort())
    pg.goto('file:///tmp/polyrun-work/pe_file_values.html'); pe_ready(pg)
    def load(L): pg.evaluate("j=>{document.getElementById('json').value=j;document.getElementById('load').click()}", json.dumps(L)); frames(pg)
    J = lambda: json.loads(pg.evaluate("document.getElementById('json').value"))
    for given, want in ((500, 40), (0.5, 2), ("abc", 9), ("20", 20)):
        load(lay([], width=given))
        chk('editor: Width %r in a file is taken as %r' % (given, want), J()['width'] == want, J()['width'])
    load(lay(TEXT)); o = J()['objects'][0]
    chk('editor: X, Z and Rotation given as text read as numbers, or 0', (o['x'], o['z'], o.get('rot', 0)) == (0, 25, 0), o)
    cv = pg.locator('#cv').bounding_box(); pg.mouse.click(cv['x'] + cv['width'] * 0.95, cv['y'] + cv['height'] * 0.9); pg.keyboard.press('Control+a'); frames(pg)
    for k, key, typed, want in (('X', 'x', '1e9', 99999), ('Z', 'z', '-1e9', -99999)):
        box = pg.locator('#insp [data-ok="%s"]' % k).first; box.fill(typed); box.press('Tab'); frames(pg)
        chk('editor: %s typed as %s stops at %d' % (k, typed, want), J()['objects'][0][key] == want, J()['objects'][0][key])
    load(lay(chain(80))); ends = pg.evaluate("window.__pe.ends()")
    chk('editor: 80 joined pieces end one after the other', ends == [-10 * i for i in range(1, 81)], ends[55:66])
    load(lay(loop)); free = [o['id'] for o in J()['objects'] if 'after' not in o]
    chk('editor: a loop of 120 joined pieces is broken on load', len(free) == 1, free)
    chk('no editor errors', not errs, errs[:3])
    b.close()
g = Rig(w=480, h=320, draw=False); pg = g.pg
def start(L):
    pg.evaluate("j=>__sbStart(j)", L); until(pg, "__dbg().SB && __dbg().SB.samples && __dbg().SB.samples.length > 0")
for given, want in ((500, 40), ("abc", 9)):
    start(lay([], width=given)); w = pg.evaluate("__dbg().SB.width")
    chk('game: Width %r in a layout is taken as %r' % (given, want), w == want, w)
start(lay([{"type": "minion", "id": 1, "x": "30", "z": "abc"}])); q = pg.evaluate("(function(){var o=__dbg().SB.objs[0];return [o.x,o.z]})()")
chk('game: X and Z given as text read as numbers, or 0', q == [30, 0], q)
start(lay(chain(80))); z = pg.evaluate("__dbg().SB.segs.map(function(q){return Math.round(q.z)})")
chk('game: 80 joined pieces lay their segs one after the other', z == [-10 * i for i in range(0, 81)], (len(z), z[55:66]))
chk_errors(g)
done(g)
