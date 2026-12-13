# Plates and targets: on a small layout of its own (a plate, a target and a door linked to both, in a line), standing on the plate presses it, the target is solid to her on foot and breaks to the Barrier at speed, and the linked door opens once both are beaten
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
L = {'width': 12, 'pieces': [{'t': 'straight', 'len': 400}], 'objects': [
    {'type': 'plate', 'id': 3, 's': 40, 'u': 0, 'width': 8, 'length': 8},
    {'type': 'target', 'id': 4, 's': 100, 'u': 0, 'size': 6, 'height': 2, 'breakSpeed': 20},
    {'type': 'door', 'id': 5, 's': 160, 'u': 0, 'width': 12, 'height': 10, 'mode': 'closed', 'links': [3, 4], 'after': {'mode': 'open'}}]}
g = Rig(w=480, h=320, draw=False); pg = g.pg
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
pg.evaluate("j=>__sbStart(j)", L); ticks(pg, 1)
st = lambda: pg.evaluate("(function(){var B=__dbg().SB,d=B.movers.filter(function(q){return q.door})[0];return {plate:!!B.trig[3].on,target:!!B.trig[4].on,k:+d.k.toFixed(2),dy:+d.dy.toFixed(2),z:+__dbg().z.toFixed(2)}})()")
s0 = st(); chk('at the start: plate up, target whole, door shut', not s0['plate'] and not s0['target'] and s0['k'] == 0, s0)
def put(z, spd=0): pg.evaluate("a=>{__put(0,__gH(0,a[0]),a[0]);__setHd(0);__spd(a[1])}", [z, spd])
# the target is solid on foot: she runs into it and stops in front of it
put(-80, 20); pg.keyboard.down('KeyW'); ticks(pg, 2); pg.keyboard.up('KeyW'); s1 = st()
chk('on foot, the target is solid: she stops in front of it, it stays whole', not s1['target'] and -100 < s1['z'] < -94, s1)
# the plate: standing on it presses it
put(-40); until(pg, "()=>__dbg().SB.trig[3].on", 3000); s2 = st()
chk('standing on the plate presses it; the door stays shut (the target is not beaten)', s2['plate'] and s2['k'] == 0 and ticks(pg, 0.5) and st()['k'] == 0, s2)
# the Barrier at speed breaks the target
pg.evaluate("__setPower(100)"); pg.keyboard.press('Digit2'); until(pg, "()=>__ball()", 3000)
put(-60, 80); pg.keyboard.down('KeyW'); until(pg, "()=>__dbg().SB.trig[4].on", 4000); pg.keyboard.up('KeyW'); s3 = st()
chk('the Barrier at 40 Zips breaks the target', s3['target'], s3)
# both beaten: the linked door opens
ok = until(pg, "()=>__dbg().SB.movers.filter(function(q){return q.door})[0].dy<-5", 8000); s4 = st()
chk('plate pressed and target broken: the linked door opens', ok and s4['dy'] < -5, s4)
chk_errors(g); done(g)
