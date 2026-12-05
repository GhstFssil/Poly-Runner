# Sunset Hill: its sunset sky still shows (not just the flat horizon colour) after Fog Distance is turned down in Settings mid-game
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from build import *
import io
from PIL import Image
from rig import *
html = sys.argv[1] if len(sys.argv) > 1 else HTML
W, H = 320, 240
g = Rig(w=W, h=H, html=html); pg = g.pg
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
pg.evaluate("j=>__sbStart(j)", {'width': 9, 'terrain': 'sunset', 'pieces': [{'t': 'straight', 'len': 300}], 'objects': []}); ticks(pg, 1.0)

def top_px():
    """Look almost straight up (the camera low behind her) and read the colour at the top middle of the view."""
    pg.evaluate("__yaw(Math.PI,-1.25)"); ticks(pg, 0.3); frames(pg, 3)
    im = Image.open(io.BytesIO(pg.locator('#view').screenshot())).convert('RGB')
    return im.getpixel((im.width // 2, 4))

def bluish(c): return c[2] > c[0]          # pale blue overhead; the horizon colour (0xe0601e) is orange
a = top_px()
chk('at full Fog Distance the sky overhead is the dome\'s pale blue', bluish(a), a)
pg.keyboard.press('Escape'); until(pg, "()=>!__dbg().playing", 3000)
pg.evaluate("()=>{var s=document.getElementById('gFog');s.value=30;s.dispatchEvent(new Event('input'))}")
pg.evaluate("document.getElementById('bResume').click()")
until(pg, "()=>__dbg().playing", 5000)
b = top_px()
chk('game resumed', pg.evaluate("__dbg().playing"))
chk('at 30% Fog Distance the sky overhead is still the dome\'s pale blue', bluish(b), b)
errs = [e for e in g.errs if 'flatShading' not in e and 'ERR_FAILED' not in e and 'GL Driver' not in e]
chk('no page errors', not errs, errs[:3])
done(g)
