from fixtures import *
from walk import postpole,pennant
def breakline(r,i):
 seed(9823+i)
 # ribbed buttresses drop well below the playable ledge. Reed islands catch snow between the ribs.
 for side in [False,True]:
  fn=r.branch if side else r.at
  for s in (-1,1):
   z=55 if side else r.lo+.77
   while z<(85 if side else r.hi):
    z+=U(1.35,4.9)
    if side and (z>77 or (z<63 and s==-r.s)):continue
    if not side and ((s==r.s and 50<z<85) or (i==0 and z<22) or (i==0 and s<0 and 34<z<50) or (i==1 and z<10 and s>0)):continue
    x,w,h=fn(z);p=V([x+s*w,h,z])
    part('Bluffs/RockVeins'+str(int(z/56)))
    depth=3 if i==0 else (13 if i==1 else 24);u=U(1.05,2.3)
    rock(p+X*s*.91-Y*(depth*.54+.48),(u,depth*.54,U(1.4,3.96)),C([25,26,29,17,30]),True,8)
    part('Bluffs/Rime'+str(int(z/56)))
    if U(0,1)<.67:
     for j in range(6):
      d=U(.096,.234)
      icicle(p+X*s*.122+Z*.131*j-Y*.161,U(.09,.9),d*.413)
    if (side and z<66) or 108<=z<=119:continue
    for j in range(2 if side else 4):
     a=p-X*s*U(.24,1.08)+Z*U(-.767,.76)
     if abs(a[2]-z)>.3 and abs(fn(z+.5)[0]-fn(z-.5)[0])>.64:continue
     part('Bluffs/Sage'+str(int(z/56)))
     col=C([17,18,48,49,49,50] if i!=1 else [48,50,51,61,60])
     size=U(.47,.989);a-=Y*.053
     oval(a,(.481*size,.271*size,.41*size),col,8,5,rug=.19)
     for l in range(5):
      t=l*2.399;top=a+size*polar(t)*.37+Y*U(.157,.436)*size
      u=unit(top-a)
      oval(mix(a,top,.61),(.068*size,.119*size,.261*size),C([18,49,50,51,52,62]),6,4,pose(u))
      if l<2:oval(top,.051*size,9 if i!=2 else 11,6,3)
     if U(0,1)<.32:oval(a+Y*.21*size,(.38*size,.13*size,.374*size),37,7,4,rug=.17)
 # tapered granite walls behind side shrines, flared foot at the main gap
 for j in range(6):
  part('Bluffs/Island')
  a=pi*j/5
  x=r.token+cos(a)*3.22;z=55-sin(a)*.57
  rock((x,r.y-2.71,z),(U(1.04,2.16),U(2.21,2.63),1.81),C([26,29,30]),True,9)
 for j in range(4):
  p=V(r.side(58,r.s*3.16))+Z*(j-2)*1.26
  part('Bluffs/Island')
  rock(p-Y*1.4,(U(.92,1.86),U(1.41,1.95),U(1,2)),C([29,26,27]),True)
  part('Pilgrimage/Offerings')
  if not i:spool(p[0],p[1]+.167,p[2],.483,5,.227)
  if i==1 and j==1:postpole(p,3.22)
  if i==2 and j in (0,2):post(p,p+Y*U(1.05,2.1),[.441,.286],28,6)
 if i==0:
  part('Moorings/Gabions')
  for z in [7.81,16.12]:
   for k in (-1,1):
    for j in range(4):rock((k*(2.1+.492*j),-.98,z),(U(.76,1.24),U(.88,1.27),U(.631,1.13)),C([26,29,30]),True,9)
 if i==1:
  for j in range(3):
   part('Rigging/Spines')
   p=V(r.pos(156+(1-j%2)*.45,7.13*(j-1)))
   for l in range(3):
    t=l*tau/3
    beam(p+polar(t)*1.05,p+Y*2.61,.177,2)
   postpole(p,7.2,9)
   wrap(p+Y*5.88,Y,.161,7)
   part('Winter/Lattice')
   for d in (-1,1):post(p+Y*5.6,p+[1.95*d,6.11,0],.067,6)
   for l in range(8):icicle(p+[U(-1.7,1.7),5.79,0],U(.26,.94),.096)
   top=p+Y*7.98
   part('Spring/Sail'+str(j)+'/Paper')
   pennant(zero,14 if j==1 else 9,1.504)
   clay.job.node('Spring/Sail'+str(j),top)
   clay.job.keys['Fly'+str(j)]=['Spring/Sail'+str(j),'sway',4.07+j*.73,12]
 if i==2:
  part('Pilgrimage/LastStair')
  for j in range(4):
   for k in [-1,1]:
    p=V(r.pos(152.34+j*.504,1.21*k))
    paving(*list(p+.053*j*Y),[2.366,.129,.516],C([26,27,29]))
 # Additional road furniture is kept to the shoulders, behind both combat circles
 for z in [22,46,67,76,101,125,156]:
  x,w,h=r.at(z);s=-r.s if z in (67,76) else C([-1,1])
  if z==156 or (z==46 and i==0):continue
  p=V([x+s*(w-.651),h,z])
  part('CopperWaylights/Pair'+str(int(z/51)))
  postpole(p,2.286)
  beam(p+Y*2.18+X*s*.31,p+Y*2.18-X*s*.946,.103,3)
  beam(p+Y*1.61,p+Y*2.136-X*s*.51,.072,3)
  wrap(p+Y*1.66,Y,.135,3)
  lantern(p+Y*1.661-X*s*.776,.656)


