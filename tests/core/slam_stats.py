# Slam stats: the Barrier Slam stats ship to the game, the Rig Editor holds them to their limits, and the game takes typed values when the editor closes
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys
from rig import *
g=Rig(w=900,h=640,draw=False)
SHIP=json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),'src','data','molly-settings.json')))
d={k:v for k,v in g.ev("__phys2()").items() if k.startswith('SLAM')}; chk('the shipped slam stats in the game (x2 in units)', d=={'SLAM_ACC':SHIP['stat.slamAcc']*2,'SLAM_MAX':SHIP['stat.slamMax']*2}, d)
g.open(); a=[g.typed('stat.slamAcc',90),g.typed('stat.slamMax',120),g.typed('stat.slamAcc',0),g.P('stat.slamAcc')]; chk('typed: slam accel 90, slam top 120; 0 is held to 1', a[0].startswith('90|') and a[1].startswith('120|') and a[3]==1, a)
g.typed('stat.slamAcc',90); g.click('#rigClose',600)
d={k:v for k,v in g.ev("__phys2()").items() if k.startswith('SLAM')}; chk('the game takes them when the editor closes', d=={'SLAM_ACC':180,'SLAM_MAX':240}, d)
chk_errors(g); done(g)
