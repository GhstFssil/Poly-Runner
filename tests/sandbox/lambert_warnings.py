# Lambert warnings: building a layout with every kind of mesh (ground, walls, decks, caves, ledges, platforms, doors, targets, signs, goals, mobs) logs no flatShading warning
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg
pg.click('#bDevT'); pg.click('#dtBlank'); pg.click('#pcLast'); until(pg, "()=>__dbg().playing", 15000)
J={'version':2,'width':9,'pieces':[{'len':200},{'len':60,'b0':0,'roll':85},{'len':300,'roll':85},{'len':300,'roll':0},{'len':100,'ang':0,'r':640,'dy':10},{'disc':1,'rad':40,'cs':1,'bk':0,'h':5},{'len':100}],'objects':[
 {'type':'cave','id':1,'s':60,'u':0,'rot':0,'shape':'rect','width':10,'height':8,'angle':45,'depth':60},
 {'type':'ledge','id':2,'x':-60,'z':-50,'heading':0,'bend':0,'length':30,'thickness':10,'height':5},
 {'type':'platform','id':4,'x':-60,'z':-120,'heading':0,'bend':0,'length':20,'width':10,'height':10,'thick':2,'yAbs':15},
 {'type':'door','id':11,'x':200,'z':-150,'width':12,'height':10,'yAbs':5,'mode':'closed'},
 {'type':'plate','id':3,'x':0,'z':-10,'width':8,'length':8},
 {'type':'target','id':5,'x':30,'z':-30,'size':6,'height':0.5,'tilt':90,'post':True,'breakSpeed':0},
 {'type':'goal','id':6,'x':0,'z':-100,'rot':0,'width':16},
 {'type':'sign','id':7,'x':60,'z':-80,'yAbs':20},
 {'type':'minion','id':8,'x':-60,'z':-125,'yAbs':15,'idle':True},
 {'type':'gazer','id':9,'x':20,'z':-100,'mode':'chase','height':6},
]}
g.errs.clear()
pg.evaluate("j=>__sbStart(j)",J); until(pg, "()=>__dbg().playing", 15000); ticks(pg, 1)
d=pg.evaluate("()=>{var B=__dbg().SB;return {caves:B.caves.length,meshes:B.meshes.length}}")
chk('the layout built (a cave, meshes)', d['caves']==1 and d['meshes']>5, d)
fs=[e for e in g.errs if 'flatShading' in e]
chk('no flatShading warnings', not fs, fs[:2])
chk_errors(g); done(g)
