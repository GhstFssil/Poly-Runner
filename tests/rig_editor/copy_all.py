# Copy and apply all four pages: dragged points, added or deleted points and hair locks are kept, on the open page and on the others
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
D="document.getElementById('rigHost').__rigdbg()"
g=Rig(draw=False); g.open(); pg=g.pg
lock={'id':'lock1','a':60,'b':90,'up':1,'len':9,'thick':4,'curl':0,'ang':0,'flip':0,'solo':0}
mine={'pts':{'Head:r0:0':[1,2,3]},'ptOps':[{'k':'d','id':'Head:r1:0'}],'locks':[lock]}
def kept(o): return {k:o.get(k) for k in mine}
g.paste(mine)
chk('the edits are on Molly', kept(json.loads(g.ev("JSON.stringify(%s.P)"%D)))==mine, kept(json.loads(g.ev("JSON.stringify(%s.P)"%D))))
def copy():
    g.click('#copyJson'); return json.loads(g.ev(g.q('#json')+'.value'))
g.click('#pages button[data-pg="comet"]')
block=copy()
chk("copied from Comet's page, Molly's edits are in the block", kept(block['molly'])==mine, kept(block['molly']))
g.click('#resetAll')
g.paste(block)
chk("the block is applied", g.status().startswith('Applied Molly, Comet, Brass and Mobs'), g.status())
g.click('#pages button[data-pg="molly"]')
got=kept(json.loads(g.ev("JSON.stringify(%s.P)"%D)))
chk("applying the block from Comet's page leaves Molly's edits", got==mine, got)
chk_errors(g, 'GPU stall')
done(g)
