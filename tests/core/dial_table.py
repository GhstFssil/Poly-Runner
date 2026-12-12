# Dial Table: every movement number has one row (key, range, default), the stat dials follow the character stats, built-in dials change only from Dev Mode and reset, and the Physics Readout names the limit holding her
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=480, h=320, draw=False); pg = g.pg
LEVEL = {'version': 2, 'width': 9, 'terrain': 'grass', 'pieces': [{'len': 800}], 'objects': [{'type': 'start', 'id': 1, 's': 10, 'u': 0}]}
pg.evaluate("j=>__sbStart(j)", LEVEL); ticks(pg, 1.2)
pg.wait_for_function("()=>window.__physDials&&window.__physDials.rows.length>0")
OLD = {'stat.top': 80, 'stat.accelT': 7, 'stat.brake': 3, 'stat.jumpH': 7.2, 'stat.grav': 20, 'stat.gripZ': 20, 'stat.fadeSlope': 0, 'stat.driftGrip': 1, 'stat.fall': 50, 'stat.hearts': 3,
       'stat.colH': 3.6, 'stat.colW': 1, 'stat.wallGrip': 1, 'stat.fadeWall': 1, 'stat.fric': 11.4, 'stat.slamAcc': 40, 'stat.slamMax': 60, 'stat.strafe': 2, 'stat.sidestep': 6, 'stat.water': 0, 'stat.driveFade': 0, 'stat.overDrag': -1, 'stat.fadeFric': 0, 'stat.minUp': 30,
       'stat.bounceKeep': 50, 'stat.dashRate': 20, 'stat.dashMax': 120, 'stat.rpTime': 3, 'stat.rpSpeed': 50, 'stat.fpMin': 60, 'stat.fpDecel': 25, 'stat.hovFp': 40, 'stat.skim': 25,
       'stat.lhCool': 1, 'stat.lhTripDeg': 30, 'stat.lhTripZips': 20, 'stat.fpForce': 0, 'stat.starForce': 0}   # RIGCFG's defaults before phase 3, and the old constants' values (phase 7)
rows = pg.evaluate("()=>__physDials.rows.map(r=>({k:r.k,d:r.d,lo:r.lo,hi:r.hi,u:r.u,built:!!r.set,v:r.v()}))")
stat = {r['k']: r for r in rows if not r['built']}; built = [r for r in rows if r['built']]
chk('stat dials: one row per stat, same keys', sorted(stat) == sorted(OLD), sorted(set(stat) ^ set(OLD)))
chk('stat dials: defaults unchanged', all(stat[k]['d'] == OLD[k] for k in OLD if k in stat))
chk('every slider row has a range around its default', all(r['u'] == 'tog' or r['lo'] <= r['d'] <= r['hi'] for r in rows))
chk('built-in dials: 30 (9 + 12 Camera Follow + 7 from phase 7 + Gravity Ramp + Mud Grip Speed), each at its default on a fresh load', len(built) == 30 and all(abs(r['v'] - r['d']) < 1e-9 for r in built), [(r['k'], r['v']) for r in built])
v = pg.evaluate("()=>{__cfgSet('stat.top',100);var t=__physDials.rows.find(r=>r.k==='stat.top').v();__cfgSet('stat.top',80);return t;}")
chk('a stat dial reads the live stat (Top Speed 100 Zips)', abs(v - 100) < 1e-9, v)
r = pg.evaluate("()=>{var R=__physDials,row=R.rows.find(r=>r.k==='phys.steepRelMin');R.set('phys.steepRelMin',40);var a=row.v();R.set('phys.steepRelMin',9999);var b=row.v();var c=R.set('stat.top',5);R.reset();return [a,b,c,row.v()];}")
chk('a built-in dial sets (40 Zips), holds to its range (80), refuses stats, resets (10)', r == [40, 80, False, 10], r)
pg.evaluate("()=>{__st({speed:200});__fstep(5,1000/60,{w:true,s:false,a:false,d:false,jump:false});}")
L = pg.evaluate("__physDials.live()")
chk('readout: past top speed while holding W', L['lim'] == 'Past Top Speed' and L['speed'] > 80, L)
pg.evaluate("()=>{__st({speed:159.99});__fstep(5,1000/60,{w:true,s:false,a:false,d:false,jump:false});}")
L = pg.evaluate("__physDials.live()")
chk('readout: at top speed (80 Zips)', L['lim'] == 'Top Speed' and abs(L['speed'] - 80) < 1e-6, L)
pg.evaluate("__unhold()")
done()
