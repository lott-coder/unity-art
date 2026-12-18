from build import *
def needle(x,y,z,w,h,tier=0):
 # taper and flying pinnacles
 with move((x,y,z)):
  turn('Wall',(0,0,0),[(0,w*1.14),(.75*h,w),(.78*h,1.05*w),(.8*h,.78*w),(.97*h,.78*w),(h,.89*w)],8)
  if tier:
   for j in range(4):
    with move(axis=Y,d=45+j*90):
     rod('Dark',(0,0,w),(0,h*.79,w),w*.18,6,.11*w)
     spire(0,h*.75,w,.19*w,rnd(.14,.32)*h,0)
    with move(axis=Y,d=j*90):
     for k in range(-1,2):
      x1=w*k*.28
      block('Shade',(x1,h*.885,.786*w),(.165*w,.119*h,.07*w))
      if rnd(0,1)<.55:block('Window',(x1,h*.895,.824*w),(.053*w,.078*h,.032*w))
   for y1 in [.45,.72,.778,.98]:
    turn('Pale',(0,y1*h,0),[(0,.73*w),(.063*w,1.074*w),(.12*w,1.066*w)],8)
  spire(0,h,0,.98*w,rnd(2.3,4.65)*w,tier>1)
def buttress(x,y,z,w,h):
 block('Wall',(x,y+h*.45,z),(w*1.69,h*.9,1.95*w))
 for side in [-1,1]:pier(x+side*.59*w,y,z-.87*w,.32*w,h*.9,2)
 for i in range(4):
  yy=y+h*(.21*i+.024)
  block('Pale',(x,yy,z),(1.96*w,.276*w,2.18*w))
  arch(x,yy+h*.12,z-w,w*.425,h*.063,.123*w,.23*w,'Gold',7,0)
  for j in [-1,1]:rod('Pale',(x+j*.477*w,yy,z-1.04*w),(x+j*.477*w,yy+h*.121,z-w),.066*w,6)
 spire(x,y+.9*h,z,w,h*.25)
def basilica():
 node('RoyalGate')
 paving(-11,11,48,62,8);foundations(-11,11,48,62,8)
 for j in [-1,1]:
  rail((10.88*j,8,48),(10.88*j,8,61))
  rail((4.37*j,8,48),(10.88*j,8,48))
  for i in [0,1,2]:
   x=j*(8.25+.45*i);z=49.1+i*4.36
   pier(x,8,z,.64,3.62,2);spire(x,11.62,z,.68,3.31)
   cluster(x-j*.94,8,z,8,1.43)
   point((x-1.35*j,8.87,z),2.6,5.4)
  buttress(8.46*j,6,62.77,1.72,39)
  buttress(11.6*j,1,65.16,1.78,34)
  for k in range(3):needle(j*(14.42+k*3.18),-15,68+2*k,2.64,51+(6 if k==1 else 0),1)
  for i in range(11):
   x=j*(4.82+i*.52)
   cluster(x,8,60.5-rnd(0,.62),3,.95)
 inlay(0,8.043,55,4.62,'Pale',24)
 # deep recessed tripartite portal
 block('Wall',(0,6.5,69),(18,48,11.2))
 for j in [-1,1]:
  block('Iron',(1.81*j,11.8,62.72),(3.61,7.5,.66))
  for i in range(4):
   x=j*(.48+.88*i)
   block('Dock',(x,11.91,62.268),(.81,7.7,.2))
   for side in [-1,1]:rod('Gold',(x+side*.35,8,62.12),(x+side*.35,15.56,62.12),.041)
   arch(x,13.48,62.11,.305,1.41,.087,.11,'Gold',7,0)
  for y in [8.26,9.1,11.72,14.98]:
   block('Iron',(1.81*j,y,62.085),(3.62,.24,.13))
   for k in range(7):rod('Gold',(j*(.24+.49*k),y,62.04),(j*(.24+.49*k),y,61.954),.071,7)
  hoop('Gold',(j*.67,10.86,61.87),.285,.056,Z,20)
  for i in range(4):
   x=j*(3.85+.50*i)
   pier(x,8,62.27-i*.265,.312,7.6,2)
   cluster(x,8,60.96-i*.19,5,1.43)
  point((j*2.21,11,60.55),3.75,6.1)
 block('Glow',(0,11.7,62.003),(.068,7.39,.06))
 for i in range(4):arch(0,15.57,62.27-i*.26,3.6+.52*i,4.36+i*.525,.53,1.1,'Pale' if i%2 else 'Wall',16,2)
 star((0,16.86,61.72),1.67,12,'Gold',.064,2)
 for i in range(3):
  arch(0,26,62.43-i*.36,6.33+i*.47,8.75+i*.51,.456,1.32,'Wall',19,2)
  for side in [-1,1]:
   pier(side*(6.54+i*.472),7.54,62.43-i*.36,.31,18.47,1)
 # west transept echoes the same eclipse through the first refuge
 for x,y,z,r in [(0,26.16,62.27,5.47),(-15.74,31.3,60.75,3.79)]:
  block('Wall',(x,y,z+3.66),(r*2.32,2.77*r,6))
  for i in range(4):
   hoop('Gold' if i%2==0 else 'Pale',(x,y,z+.19*i),r*(1+.043*i),r*.026,Z,80,8)
  rod('Shade',(x,y,z+.44),(x,y,z+.13),r,80)
  star((x,y,z-.12),r,16,'Gold',.082,2)
  hoop('Window',(x,y,z-.175),r*.222,.055,Z,64,6)
  hoop('Window',(x,y,z-.098),r*.992,.048,Z,64,6)
  for i in range(16):
   with move((x,y,z-.04),Z,(i+.5)*22.5):
    hoop('Window',(0,.529*r,0),.056*r,.033,Z,18,5,3.62)
    hoop('Gold',(0,.532*r,0),.067*r,.059,Z,18,6,3.72)
  for j in [-1,1]:point((x+j*r*.54,y,z-1.9),2.9,6.3)
  with move((x,y-r*1.09,z)):
   for j in [-1,1]:rod('Gold',(r*.86*j,0,0),(r*.86*j,r*2.12,0),.071)
 for x in [-6,-4,-2,0,2,4,6]:
  needle(x,29.43,66,1.36,9.65-abs(x)*.82,1)
 for j in [-1,1]:
  for i in range(5):
   z=49+i*3.1
   buttress(j*10.93,-27,z,.78,35.8)
   if i<4:
    with move((j*11.07,0,z+1.55),Y,90):arch(0,.05,0,1.15,5.36,.342,.64,'Wall',10,1)
   if i<3:pennant(j*11.82,6.66,z,1.29,8+rnd(0,4),90*j)
 for x in [-9,-4.56,0,4.56,9]:
  pier(x,-28,47.7,1.05,35.12,1)
  if x<8:arch(x+2.23,.24,47.83,1.86,5.6,.4,.58,'Pale',10,1)
 for x in [-21.2,-12.86]:
  needle(x,-16,65,1.83,53+(6 if x<-20 else 0),2)
  buttress(x,6,63,1.16,30)
 for x in [-17.2,-12,12,17]:
  needle(x,-19,73,3.66,55+rnd(-5,6),1)
 for j in [-1,1]:
  for i in range(4):
   x=j*(21.8+9.5*i)
   pier(x,-31,71,1.69,54,0)
   arch(x+4.75*j,15,71,3.87,6.94,1.27,3,'Wall',9,0)
   block('Wall',(x+j*4.75,23.16,71),(9.5,1.27,3.37))
   spire(x,23.73,71,.87,3.22,0)
def horizon():
 node('Sea')
 # wave-shaped coast, irregular outcrops
 x,z=np.meshgrid(np.linspace(-165,165,124),np.linspace(-148,182,161))
 h=-34+.33*np.sin(x*.57+np.cos(.55*z))+.44*np.sin(.33*z+np.cos(.35*x))
 grid('Sea',np.stack([x,h,z],2),uv=np.stack([x,z],2)/22,flip=True)
 for j in range(5):
  node('Horizon'+str(j))
  for i in range(15):
   a=(j*15+i)*tau/75;r=rnd(68,125)
   x=r*sin(a);z=17+r*cos(a);y=rnd(-26,-3)
   if abs(x)<27 and z>48:continue
   k=rnd(5,12)
   turn('Dark',(x,-43,z),[(0,k*1.55),(16,k*1.38),(43+y,k),(45+y,k*.76)],9,flutes=4,amp=.14)
   for u in range(3):
    needle(x+rnd(-3.5,3.5),y+1,z+rnd(-2.9,2.9),rnd(1.3,3.6),rnd(8,29),0)
 for j in [-1,1]:
  node('Littoral'+('L' if j<0 else 'R'))
  for i in range(7):
   x=(27+rnd(0,16))*j;z=-39+i*9.21
   y=rnd(-15,-7)
   needle(x,-36,z,rnd(3.78,6) if j<0 or i<5 else 2.67,36+y+5,1)
   if i%3==0:needle(x+j*2,-36,z+1,3.8,49 if j<0 or i<4 else 26,1)
  for i in range(11):
   x=j*rnd(12,35);z=rnd(19,48);y=rnd(-24,-11)
   turn('Dark',(x,-42,z),[(0,7),(10,4),(42+y,1.26),(44+y,.02)],7,flutes=3,amp=.27)
   if i%4==0:needle(x,-33,z,2.84,rnd(22,33) if j<0 else 19,1)
  for i in range(4):
   z=-39+9*i;x=25.79*j
   pier(x,-28,z,1.25,32,0)
   with move((x,0,z+4.5),Y,90):arch(0,-5,0,3.86,7.73,.68,2.66,'Wall',10,0)
   block('Wall',(x,3.62,z+4.5),(2.77,1.17,9))
  # buttressed lower houses and gables below the cross-lane
  for i in range(4):
   x=(11.42+i*3.41)*j
   needle(x,-28,-42,rnd(2,3.33),rnd(33,41),1)
 # chancel roof in front of lower court
 node('Temenos')
 for x in [-21.92,-8.53]:
  for z in [-21,-10]:
   if x>-10 and z>-15:continue
   pier(x,-19,z,.96,23.3,1);spire(x,4.31,z,.75,3.83)
   pennant(x,4.2,z,1.46,3.4)
 for x,z in [(-19.72,-32.09),(-9.45,-32.73),(-6.1,-23),(5.78,-23.41),(18.91,-32),(15.34,-32)]:
  cluster(x,0,z,13,1.15)
  point((x,1.03,z),2.3,4.7)
 block('Wall',(-.5,-9,-35.9),(41,18,3.8))
 block('Floor',(-.5,-.077,-35.94),(41,.143,3.86))
 for z in (-15,-6,2,9):
  for s in [-1,1]:
   if s<0 and z==9 or s>0 and z!=-6:continue
   y=4 if z>0 else 0
   if s>0:y=8
   x=-19.66 if s<0 else 18.66
   cluster(x,y,z,10,1.33);point((x+.9,y+.84,z),2.41,4.8)
