# Wall Climb: in Pyrarmor, W + Space at a wall grabs it; W climbs at up to 20 Zips; at a top she can stand on she pulls herself up onto it; Space jumps her off away from the wall; S climbs down onto the ground and lets go; without Pyrarmor, no grab
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=320, h=240, draw=False); pg = g.pg
B = lambda: pg.evaluate("__brass()")
D = lambda: pg.evaluate("(d=>({y: d.y, z: d.z, ground: d.ground}))(__dbg())")   # only the fields used (copying all of __dbg() takes about 30 s)
pg.evaluate("__setChar('brass')"); until(pg, "()=>__comet().char==='brass'", 10000); frames(pg)
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
J = {'width': 30, 'pieces': [{'t': 'straight', 'len': 400}], 'objects': [{'type': 'ledge', 'id': 1, 'x': 0, 'z': -60, 'heading': 90, 'bend': 0, 'length': 40, 'thickness': 16, 'height': 60, 'ends': 'square'}]}
pg.evaluate("j=>__sbStart(j)", J); ticks(pg, 1.0)
base = pg.evaluate("__gH(0,-30)"); top = pg.evaluate("__gH(0,-60)")
chk('the wall stands up out of the ground', top - base > 50, (round(base, 2), round(top, 2)))
def put(z):                                   # standing facing the wall (heading 0: toward -z)
    pg.evaluate("z=>{__put(0,__gH(0,z),z);__setHd(0);__spd(0)}", z); ticks(pg, 0.3)
def wait(js, s):
    t = 0
    while t < s:
        if pg.evaluate(js): return True
        ticks(pg, 0.1); t += 0.1
    return False
def grab():
    pg.keyboard.down('KeyW'); pg.keyboard.press('Space'); ticks(pg, 0.1)
# no Pyrarmor: W + Space at the wall is a plain jump, no grab
put(-49.5); grab(); ok = not B()['clm']; pg.keyboard.up('KeyW'); ticks(pg, 1.0)
chk('without Pyrarmor: no grab', ok, B()['clm'])
pg.evaluate("__setPower(100)"); pg.keyboard.press('Digit2'); ticks(pg, 0.1)
chk('Pyrarmor on', B()['pyr'], B()['pyr'])
# grab and climb
put(-49.5); grab()
chk('W + Space at the wall grabs it', B()['clm'], B())
y0 = D()['y']; ticks(pg, 0.5); b = B()
chk('W climbs: up to 20 Zips', b['clm'] and abs(b['clmV'][0] - 20) < 0.5 and D()['y'] > y0 + 2, (b['clmV'], round(D()['y'] - y0, 2)))
ok = wait("!__brass().clm && !__brass().pull", 4); pg.keyboard.up('KeyW'); ticks(pg, 0.3); d = D()
chk('at the top she pulls herself up and stands on it', ok and abs(d['y'] - top) < 0.3 and abs(d['ground'] - top) < 0.3, (ok, round(d['y'], 2), round(top, 2), round(d['ground'], 2)))
# Space jumps her off, away from the wall
put(-49.5); grab(); pg.keyboard.up('KeyW'); ticks(pg, 0.3)
chk('grabbed again', B()['clm'], B()['clm'])
pg.keyboard.press('Space'); ticks(pg, 0.3); d = D()
chk('Space jumps her off, away from the wall', not B()['clm'] and d['z'] > -46, (B()['clm'], round(d['z'], 2)))
pg.evaluate("j=>__sbStart(j)", J); ticks(pg, 1.0)                # a fresh start (the jump-off's speed gone), Pyrarmor back on
pg.evaluate("__setPower(100)"); pg.keyboard.press('Digit2'); ticks(pg, 0.1)
# S climbs down onto the ground and lets go
put(-49.5); grab(); ticks(pg, 0.3); pg.keyboard.up('KeyW')
chk('grabbed and climbed a little', B()['clm'], (B()['clm'], round(D()['y'] - base, 2), round(D()['z'], 2)))
y1 = D()['y']; pg.keyboard.down('KeyS'); ok = wait("!__brass().clm", 3); pg.keyboard.up('KeyS'); d = D()
chk('S climbs down and lets go on the ground', y1 > base + 1 and ok and abs(d['y'] - d['ground']) < 0.2, (round(y1 - base, 2), ok, round(d['y'] - d['ground'], 2)))
chk_errors(g); done(g)
