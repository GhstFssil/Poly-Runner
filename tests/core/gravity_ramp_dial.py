# Gravity Ramp dial: Gravity Ramp is a built-in dial (Dev Mode, one value for every character, starting at 0), not a character stat; a Gravity Ramp saved on a character is dropped
import sys, os, json; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g = Rig(w=480, h=320, draw=False, storage={'runnerRig2': json.dumps({'stat.gramp': 50, 'stat.top': 90, 'fmt': 2})}); pg = g.pg
pg.wait_for_function("()=>window.__physDials&&window.__physDials.rows.length>0")
row = pg.evaluate("()=>{var r=__physDials.rows.find(r=>r.k==='phys.gramp');return r?{built:!!r.set,d:r.d,v:r.v()}:null}")
chk('Gravity Ramp is a built-in dial, at 0', row and row['built'] and row['d'] == 0 and row['v'] == 0, row)
chk('no Gravity Ramp character stat left', not pg.evaluate("__physDials.rows.some(r=>r.k==='stat.gramp')"))
chk('a saved Gravity Ramp (50) is dropped; the other saved stats load (Top Speed 90)', pg.evaluate("__physDials.rows.find(r=>r.k==='stat.top').v()") == 90 and row['v'] == 0)
pg.evaluate("__physDials.set('phys.gramp',40)")
v = pg.evaluate("()=>{var a=__physDials.rows.find(r=>r.k==='phys.gramp').v();__setChar('comet');return [a,__physDials.rows.find(r=>r.k==='phys.gramp').v()]}")
chk('set to 40, it stays 40 for another character', v == [40, 40], v)
pg.evaluate("()=>{__setChar('molly');__physDials.reset()}")
chk('Reset puts it back to 0', pg.evaluate("__physDials.rows.find(r=>r.k==='phys.gramp').v()") == 0)
chk_errors(g); done(g)
