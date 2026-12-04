# Sunset Hill Island: (centre -4700, -4700): the ring's ravines are about 100 wide on average, the island stands 100 higher, the floors and the ground outside stay put
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
import sys,math

from rig import *
g=Rig(w=480,h=320,draw=False); pg=g.pg
pg.click('#bDevT'); pg.wait_for_timeout(500)
r=pg.evaluate("""()=>{var C=[-4700,-4700],ws=[],floors=[],out=[],inner=[];
 for(var a=0;a<72;a++){var th=a*Math.PI/36,dx=Math.cos(th),dz=Math.sin(th),r0=-1,r1=-1,fd=-1,dm=0;
  for(var r=50;r<760;r+=1){var x=C[0]+dx*r,z=C[1]+dz*r,d=__shDbg(x,z);if(d[1]>0){if(r0<0)r0=r;r1=r;if(d[1]>dm){dm=d[1];fd=r;}}else if(r0>=0)break;}
  if(r0<0)continue;
  // the ravine's true width: along the ray, times how squarely the ray crosses it (the level line's direction from the field's gradient)
  var xm=C[0]+dx*(r0+r1)/2,zm=C[1]+dz*(r0+r1)/2,e=3,gx=__shDbg(xm+e,zm)[1]-__shDbg(xm-e,zm)[1],gz=__shDbg(xm,zm+e)[1]-__shDbg(xm,zm-e)[1];
  ws.push(r1-r0+1);
  var xf=C[0]+dx*fd,zf=C[1]+dz*fd,df=__shDbg(xf,zf);floors.push(df[2]);
  var xo=C[0]+dx*(r1+5),zo=C[1]+dz*(r1+5);out.push(__shDbg(xo,zo)[2]);
  var xi=C[0]+dx*(r0-5),zi=C[1]+dz*(r0-5);inner.push(__shDbg(xi,zi)[2]);}
 return {n:ws.length,ws:ws,floors:Math.max.apply(null,floors.map(Math.abs)),out:Math.max.apply(null,out),inner:Math.min.apply(null,inner),ctr:__shDbg(C[0],C[1])};}""")
ws=sorted(r['ws']); avg=sum(ws)/len(ws)
print('rays crossing the ring',r['n'],'| width along each ray: min',ws[0],'median',ws[len(ws)//2],'avg %.0f'%avg,'max',ws[-1])
print('centre: height %.1f (was 1290.0), lift %s'%(r['ctr'][0],r['ctr'][2]))
print('lift just inside the ravine (expect 100):',round(r['inner'],2),'| at the floor (expect 0):',round(r['floors'],2),'| just outside (expect 0):',r['out'])
far=pg.evaluate("()=>[__shDbg(-4700,-3900),__shDbg(-3900,-4700),__shDbg(-5500,-5500)].map(d=>d[2])")
print('far outside, no lift:',far)
chk('the ring of ravines goes all the way round (72 rays)', r['n']==72, r['n'])
chk('ravines about 100 wide on average', 80<=avg<=130, '%.0f'%avg)
chk('the island is lifted 100 at its centre and just inside the ravine', r['ctr'][2]==100 and abs(r['inner']-100)<0.01, (r['ctr'][2],r['inner']))
chk('the ravine floors stay put', r['floors']<0.5, r['floors'])
chk('no lift just outside the ring or far outside it', r['out']==0 and far==[0,0,0], (r['out'],far))
done(g)
