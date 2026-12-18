from levels import *
import inspect,mesh
from collections import Counter
random.seed(37)
# Work from the exterior source, omitting the solid plug and the original stationary door leaves.
def entrance():
 code=inspect.getsource(basilica)
 code=code[:code.index(" block('Wall',(0,6.5,69)")] + """
 block('Wall',(0,22.68,69),(18,14.66,11.2))
 for j in [-1,1]:
  block('Wall',(6.59*j,5.61,69),(5.02,19.5,11.2))
 """+code[code.index(' for i in range(4):\n   x=j*(3.85'):]
 code=code.replace("block('Glow',(0,11.7,62.003),(.068,7.39,.06))","block('Gold',(0,15.55,62.48),(7.42,.26,1.62))").replace("node('RoyalGate')","node('Portal')")
 code=code.replace("def basilica():","def framed():")
 ns=globals().copy();exec(code,ns);ns['framed']()
 # old exterior lights stay on RoyalGate, interior assembly carries its own lamps
 lights.clear()
 for j in [-1,1]:
  node('GateL' if j<0 else 'GateR',(j*3.66,8,62.4))
  with move((-j*3.66,-8,-62.4)):
   block('Iron',(1.82*j,11.8,62.65),(3.632,7.5,.50))
   for i in range(4):
    x=j*(.478+.902*i)
    for side in [-1,1]:
     z=62.65+.34*side
     block('Dock',(x,11.825,z),(.82,7.58,.178))
     for s in [-1,1]:rod('Gold',(x+s*.36,8,z+side*.114),(x+s*.36,15.56,z+side*.114),.039,8)
     arch(x,13.48,z+side*.135,.305,1.41,.087,.11,'Gold',7,0)
   for side in [-1,1]:
    z=62.65+.529*side
    for y in [8.26,9.1,11.72,14.98]:
     block('Iron',(1.82*j,y,z),(3.64,.24,.13))
     for k in range(7):rod('Gold',(j*(.24+.49*k),y,z),(j*(.24+.49*k),y,z+.14*side),.071,7)
    hoop('Gold',(j*.67,10.86,z+side*.175),.285,.056,Z,20)
    star((1.89*j,12.9,z+side*.09),.68,12,'Gold',.036)
    block('Gold',(.049*j,11.74,z),(.073,7.48,.11))
 node('Vestibule')
 for z in [66.84,70.44,74.04]:
  for j in [-1,1]:
   pier(3.8*j,7.83,z,.35,5.26,2)
   if z>67:
    cluster(j*3.32,8,z,7,.65);point((j*3.15,9.03,z),2.14,4.7)
  arch(0,12.66,z,3.5,2,.39,.48,'Pale',10,2)
 for j in [-1,1]:
  block('Wall',(j*12.33,12.2,74.93),(16.56,27.4,1.1))
  for x in [6,10,14,18]:
   with move((j*x,8,75.64)):
    arch(0,4.85,0,1.48,3.36,.34,.46,'Pale')
    for k in [-1,1]:pier(1.68*k,-.21,0,.283,5.11)
    star((0,5.9,.15),.81,12,'Gold',.049)
    if x in [6,14]:pennant(0,4.56,.13,1.32,3.66)
 block('Wall',(0,22.5,75),(9,14,1.14))
def funerary_lamp(c,lit=True,w=1):
 with move(c,m=np.eye(3)*w):
  turn('Iron',(0,0,0),[(0,.021),(.036,.18),(.1,.178),(.16,.116),(.59,.137),(.65,.21),(.84,.046),(.87,.008)],8)
  turn('Window' if lit else 'Bell',(0,0,0),[(.11,.132),(.16,.171),(.56,.169),(.608,.132)],8)
  for i in range(4):
   with move(axis=Y,d=i*90):
    rod('Gold',(.157,.114,0),(.157,.62,0),.026,5)
    if lit:rod('Glow',(.121,.201,.121),(.121,.509,.121),.026,5)
  for y,r in [(.12,.173),(.59,.175)]:hoop('Gold',(0,y,0),r,.029,Y,10,5)
  hoop('Gold',(0,.91,0),.087,.019,Z,10,5)
def stable(x,y,z):
 block('Pale',(x,y+.004,z),(5,.016,6))
 block('Dark',(x,y+.017,z),(4.77,.018,5.77))
 block('Pale',(x,y+.023,z),(4.51,.019,5.51))
 inlay(x,y+.054,z,1.85,'Iron',12)
 hoop('Cold',(x,y+.061,z),1.87,.023,Y,64)
 for j in [-1,1]:
  block('Cold',(x+2.36*j,y+.033,z),(.042,.024,5.75))
  block('Cold',(x,y+.033,z+2.86*j),(4.78,.024,.04))
def roads():
 for name,indices in [('Heights',[0,1,5,6,7]),('Ford',[2,3,4]),('Bed',[8,9,10,11,12]),('Choir',[13])]:
  node(name)
  for i in indices:
   l,r,n,f,y,dz,dx=zones[i]
   paving(l,r,n,f,y,dz,dx,'Floor' if i not in [3,9,11] else 'Soaked',i in [0,2,3,6,8,9,10,12])
   x=(r+l)/2;z=(f+n)/2
   if i in [0,1,5,6,7,13]:
    block('Wall',(x,y-4,z),(r-l-.19,6.28,f-n-.19))
    block('Dark',(x,y-1.03,z),(r-l,.28,f-n))
    block('Gold',(x,y-1.22,z),(r-l-.08,.073,f-n-.08))
   if dx!=0 or dz!=0:
    steps=max(9,int((r-l if dx else f-n)*1.57))
    for k in range(steps):
     t=(k+.45)/steps
     block('Pale' if k%3 else 'Gold',(l+(r-l)*t if dx else x,y+(dz+dx)*t+.005,n+(f-n)*t if dz else z),(.083 if dx else r-l-.9,.019,.083 if dz else f-n-.8),(.083*dx/(r-l),.083*dz/(f-n)))
   if i in [8,9,10,11,12]:
    N=int((r-l if i==11 else f-n)/2)
    for k in range(N):
     t=(k+.48)/N;u=(l+(r-l)*t if i==11 else x);v=(z if i==11 else n+(f-n)*t)
     with move((u,y+t*dz+.05,v),X,-atan2(dz,f-n)/D):
      hoop('Gold',(0,0,0),.62,.048,Y,22,6)
      hoop('Cold',(0,0,0),.44,.021,Y,22,5)
      block('Gold',(0,0,0),(.075,.028,1.13) if i!=11 else (1.13,.028,.075))
   if i==3:
    for j in [-1,1]:
     block('Gold',(3.21*j,5.269,100),(.08,.031,11.97))
     for z in [94.6,97.3,100,102.7,105.4]:
      block('Iron',(3.22*j,5.278,z),(.39,.066,.39))
      hoop('Gold',(3.22*j,5.32,z),.114,.022,Y,12)
     for i in range(11):
      block('Wax',(3.04*j,5.274,94.77+i*1.04),(.114,.04,.79))
     for z in [96.17,100.11,103.83]:
      if j==1:continue
      rod('Iron',(4.029*j,4,z),(4.029*j,6.011,z),.068,8)
      rod('Window',(4.029*j,5.73,z),(4.029*j,5.95,z),.086,8)
      rod('Gold',(4.029*j,5.956,z),(4.029*j,6.021,z),.106,8)
    inlay(0,5.29,100,2.36,'Pale')
   if i==7:stable(22,8,102)
   if i==13:
    inlay(0,7.028,138,4.36,'Gold',24)
    for rad in [4.79,4.98,5.16]:hoop('Iron',(0,7.031,138),rad,.033,Y,96)
    for j in [-1,1]:
     stable(j*8,7,138)
     for x in [5.4,10.6]:block('Gold',(x*j,7.02,138),(.088,.02,23.72))
    for z in (128.43,147.57):block('Gold',(0,7.015,z),(23.74,.024,.14))
 node('Sills')
 # underwater voussoirs and copper gutters to mark the body of the bridge
 for j in [-1,1]:
  with move((j*4.02,0,100),Y,90):
   for off in [-6,-2,2,6]:pier(off,1.79,0,.42,3.24,1)
   for off in [-4,0,4]:arch(off,2.97,0,1.59,1.46,.27,.51,'Wall',7,1)
 for z in [96.06,103.94]:
  for i in range(4):
   x=4+2*i
   pier(x,1.98,z,.31,3.18+.6875*i,1)
   arch(x+1,3.03+.6875*i,z,.79,1.37,.19,.31,'Wall',7,0)
 for j in [-1,1]:
  for x in [5.5,8.3,11.1]:
   pier(x*j,2,125.98,.338,4.4,1)
   if x<10:arch((x+1.4)*j,4.72,125.92,1.09,1.21,.225,.51,'Pale',8,1)
  pennant(8.2*j,6.14,125.49,1.23,3.69,180)
  for z in [128.63,147.37]:
   point((4.72*j,10.08,z),1.76,8.83,(.49,.69,.91))
 for a,b in [((-17,8,76),(-17,8,84)),((-10,8,84.1),(-4.05,8,84.1)),((4.1,8,84.1),(21.88,8,84.1)),((21.94,8,84.1),(21.94,8,95.86)),((12.19,8,95.9),(21.9,8,95.9)),((28.07,8,76),(28.07,8,110)),((12,8,104.16),(12,8,110)),((12,8,110),(15.1,8,110)),((23,8,110),(28,8,110))]:
  rail(a,b)
 for j in [-1,1]:
  for a,b in [((4.11*j,7,125.92),(12*j,7,125.92)),((12.06*j,7,126),(12.06*j,7,150))]:rail(a,b)
  for z in [128,135,141,148]:
   funerary_lamp((11.97*j,7.87,z));point((11.4*j,8.63,z),1.6,4.95)
  for z in [94.5,97,103,105.5]:
   if j>0 and z in (97,103):continue
   x=4.23*j
   rod('Iron',(x,2.8,z),(x,6.25,z),.064,8)
   for h in [5.27,5.62,6.12]:
    rod('Cold' if h==5.62 else 'Gold',(x,h-.046,z),(x,h+.046,z),.099,8)
   funerary_lamp((x,6.22,z),True,.79)
  for z in [94.6,105.4]:point((4.03*j,6.97,z),1.91,4.83)
  for z in [86,89,92]:
   pier(j*3.9,2,z,.28,6.03-(z-84)*.275,1)
   funerary_lamp((j*3.9,8.04-(z-84)*.275,z),True,.81)
 for x,z in [(-13,81),(0,80),(24,80),(25,91)]:inlay(x,8.034,z,2.18,'Gold')
 for x,z in [(-16,83),(-10,83),(4.5,83),(-4.6,83),(21.8,84.12),(27.9,84),(27.99,95),(12.19,95.92)]:
  funerary_lamp((x,8.94 if x>8 else 8,z),True,1.21);point((x,9.47,z),2.43,5.24)
 # short drainage openings in the abutments
 for i in range(5):
  x=5.6+i*3.41
  arch(x,4.88,84.16,1.26,1.75,.21,.47,'Pale',7,1)
  for side in [-1,1]:pier(x+side*1.42,2.22,84.12,.226,2.72)
 for j in [-1,1]:
  with move((4.19*j,0,91),Y,90):
   arch(0,3.25,0,2.62,1.64,.31,.42,'Wall',7)
def coffin(z,x,angle,drift=0):
 h=rnd(-.24,.11)+drift
 with move((x,4.66+h,z),Y,angle):
  with move(axis=Z,d=rnd(-8,8)):
   outline=P([[-.31,-1.21],[.31,-1.21],[.56,.49],[.345,1.17],[-.345,1.17],[-.56,.49]])
   def lift(out,y):return np.stack([out[:,0],0*out[:,0]+y,out[:,1]],1)
   for m,bot,top,size in [('Dock',.015,.518,.96),('Iron',.51,.57,1.01),('Dock',.57,.67,1.03)]:
    a=lift(outline*size,bot);b=lift(outline*size,top)
    for i in range(6):quad(m,a[i-1],b[i-1],b[i],a[i])
   c=lift(outline,.672);put('Dock',c,[[0,i+1,i] for i in range(1,5)])
   for p in (.25,-.21):block('Iron',(p,.674,-.15),(.018,.018,1.86))
   for y in [.16,.48]:
    for i in (0,2,4):beam('Gold',a[i]+[0,y-.48,0],a[i-1]+[0,y-.48,0],.039)
   for k in [-1,1]:
    for v in [-.72,.39,.94]:rod('Gold',(.267*k,.65,v),(.267*k,.703,v),.033,6)
   # knotted strip, frayed end hangs below the waterline
   t=np.linspace(-1,1,10)[None,:];side=P([-.54,-.49,-.42,-.2,.15,.39,.53,.562,.615,.68])[:,None]
   y=P([.31,.56,.714,.715,.726,.74,.732,.68,.31,-.012])[:,None]+.014*np.sin(14*t)
   p=np.stack([side+t*.008,y,t*.178+.189+.48*side+.063*np.sin(5*side)],2)
   for f in [0,1]:grid('Red',p,flip=f)
   tube('Gold',p[:,1],.009,5)
   if rnd(0,1)>.61:hoop('Gold',(-.11,.735,.073),.131,.021,Y,12,5)
  block('Dark',(0,-1.39,0),(.82,2.84,1.83))
  rod('Iron',(-.57,-1.8,-.78),(-.57,1.24,-.78),.04,6)
  tube('Gold',[(-.57,1.14,-.78),(-.57,1.38,-.78),(-.47,1.46,-.78),(-.29,1.45,-.78),(-.24,1.31,-.78)],.029,6)
  funerary_lamp((-.24,.744,-.78),True,.571)
def vigil():
 node('ThirtySeven')
 rows=[]
 for j in [-1,1]:
  for i in range(8 if j<0 else 4):
   for x in [5.56,8.29]:
    rows.append((85.8+i*3.24,x*j,rnd(-15,15)))
 for i in range(5):
  for j in [0,1]:rows.append((86.74+j*4,11.13+i*2.09,rnd(-34,-10)))
 for i in range(3):rows.append((112+i*.27,6.36+i*2.38,36))
 assert len(rows)==37
 for i,(z,x,a) in enumerate(rows):
  coffin(z,x,a,-.19 if i%5==0 else .04)
  if i%4==0:point((x,6.33,z),2.07,4.66)
 node('Lanternbank')
 for i in range(4):
  x=-7.07+i*.49
  rod('Iron',(x,3.6,105.7),(x,6.83,105.7),.052,7)
  rod('Gold',(x,6.1,105.7),(x,6.26,105.7),.124,8)
 for i in [0,1,2]:
  hoop('Gold',(-6.33,6.63,105.41),.88+i*.12,.043,Z,32)
 star((-6.33,6.63,105.36),.89,12,'Gold',.034,1)
 for x,z in [(-13,105),(-12,114),(0,113)]:
  point((x,5.66,z),1.48,5.34,(.19,.62,.81))
