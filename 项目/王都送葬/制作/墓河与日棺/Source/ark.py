from weir import *
def leaf(x,y,z,angle,length,w):
 with move((x,y,z),Z,angle):
  v,u=np.meshgrid(np.linspace(.008,.992,7),np.linspace(-1,1,5),indexing='ij')
  a=np.sin(v*pi)**.81
  p=np.stack([a*w*u+v**2*.25*length,v*length,-a*w*(1-u*u)*.71-.042*v],2)
  grid('Gold',p,flip=True)
  tube('Gold',p[:,2],.026,5)
def funeral_barge(detail=True):
 # keel, iron bands and a shield of beaten bronze
 t=np.linspace(0,tau,101)[None,:]
 profile=[(-1.77,6.52,1.46),(-1.56,7.73,1.88),(-1.37,8.15,1.97),(-1.17,8.52,2.09),(.08,9.21,2.36),(.21,9.25,2.38),(.39,9.34,2.46),(.57,8.71,2.17),(1.01,7.57,1.86),(1.27,7.28,1.73),(1.46,6.86,1.57),(1.79,5.96,1.37),(1.93,5.7,1.12),(2.17,1.01,.42),(2.23,.04,.04)]
 y,x,z=P(profile).T[:,:,None]
 px=x*np.sign(np.cos(t))*np.abs(np.cos(t))**.62
 py=y+1.37*(np.abs(px)/9.34)**6
 pz=-z*np.sign(np.sin(t))*np.abs(np.sin(t))**.81
 p=np.stack([px,py,pz],2)
 for i,m in enumerate(['Dark','Gold','Iron','Roof','Gold','Gold','Iron','Dark','Gold','Roof','Iron','Gold','Roof','Gold']):
  grid(m,p[i:i+2])
  if i in [2,4,6,8,10,12]:tube('Gold',p[i],.072,7)
 for j in [-1,1]:
  with move(axis=Y,d=90+90*j):
   a=P([[6.25,-1.41,0],[7.42,-.84,0],[8.34,-.071,0],[9.39,1.21,0],[9.84,2.58,0],[9.73,3.17,0],[9.58,3.53,0],[9.24,3.71,0],[8.88,3.55,0],[8.64,3.13,0],[8.78,2.83,0],[8.91,3.09,0]])
   tube('Gold',a,[.13,.26,.37,.52,.47,.43,.39,.29,.24,.13,.047,.01],12)
   for k in [-1,1]:
    tube('Iron',a+Z*.297*k,.087,6)
    for i in range(8):
     v=a[3]+(a[6]-a[3])*i/8
     tube('Gold',[v+[.08,0,k*.26],v+[.27,.18,k*.25],v+[.57,.13,k*.17],v+[.81,.006,k*.11]],[.088,.13,.087,.012],7)
   for ang in [0,12,24,36,48]:leaf(9.72,2.15,-.29,ang-46,2.09-abs(ang-24)*.021,.146)
   # two sculpted strakes curling up the sides
  for side in [-1,1]:
   with move(axis=Y,d=90+90*side):
    path=[]
    for i in range(15):
     x=3.07+i*.376;h=.92*(i/14)**2
     v=-2.38+.82*(x/8.6)**5
     path.append((x*j,-1.11+h,v))
     if detail:
      leaf(x*j,-1.09+h,v,-j*(28+1.51*i),.55+.37*abs(sin(i*.43)),.157)
      leaf(x*j,-1.09+h,v,-j*(75+1.31*i),.39+.31*abs(cos(i*.43)),.091)
    tube('Gold',path,.049,6)
 for i in (-6,-2.1,2.1,6):
  tube('Gold',[(i,.43,-2.28),(i,1.18,-1.76),(i,1.85,-1.14),(i,2.06,0),(i,1.85,1.14),(i,1.18,1.76),(i,.43,2.28)],.083)
 for j in [-1,1]:
  with move(axis=Y,d=90+90*j):
   for x in [-1.56,0,1.56]:
    for r in [1.22,1.31]:hoop('Gold',(x,-.084,-2.52),r,.052,Z,48)
   star((0,-.084,-2.62),1.01,12,'Gold',.063,0)
   orb('Shade',(0,-.084,-2.64),(.639,.639,.263),24,13)
   hoop('Window',(0,-.084,-2.68),.666,.039,Z,48)
   for i in range(27):
    x=i*.53-6.89
    rod('Gold',(x,.41,-2.36+.41*(x/7)**4),(x,.41,-2.48+.41*(x/7)**4),.067,6)
 turn('Gold',(0,2.17,0),[(0,.6),(.24,.34),(.57,.16),(.89,.046)],10)
 for i in range(2):
  with move(axis=Y,d=90*i):star((0,3.1,0),.68,12,'Gold',.044,0)
def corona(still):
 with move((0,17.38,159.2)):
  # sunken choir window, a broken radiance before the last toll
  rod('Shade',(0,0,.6),(0,0,1.42),10.18,88)
  for i in range(24):
   with move(axis=Z,d=15*i):
    a=i%2==0
    r=8.4 if a else 7.58
    arch(0,5.43,0,.682,r-5.38,.129,.56,'Gold',7,0)
    for s in [-1,1]:
     beam('Gold',(.294*s,2.49,0),(.751*s,5.43,0),.089)
    hoop('Gold',(0,5.63,-.148),.612,.067,Z,16,6,3.34)
    rod('Gold',(0,2.91,0),(0,r+.59,0),.136,7,.026)
    if still or a:
     rod('Glow' if still else 'Window',(0,3.41,-.233),(0,r-.61,-.233),.034 if not still else .084,6,.011)
    if a:
     hoop('Gold',(0,8.57,-.186),.56,.098,Z,14,5)
     rod('Gold',(0,8.57,-.16),(0,11.43,-.16),.247,7,.025)
  for r,m,w in [(2.43,'Glow',.079),(2.59,'Window',.094),(2.76,'Gold',.157),(3.2,'Gold',.052),(8.1,'Gold',.187),(9.25,'Gold',.121),(9.57,'Pale',.333),(10.07,'Gold',.175)]:
   hoop(m,(0,0,-.36),r,w,Z,96,7)
  orb('Shade',(0,0,-.49),(2.39,2.39,1.83),48,28)
  if still:
   for i in range(37):
    with move(axis=Z,d=i*360/37):
     orb('Glow',(0,9.94,-.81),(.158,.158,.158),9,6)
   hoop('Glow',(0,0,-.43),8.08,.106,Z,96)
  for j in [-1,1]:point((j*3.01,-1.3,-2.21),4.5,7,(1,.68,.31) if still else (1,.41,.17))
def smallseat():
 node('Keystone')
 # a flush socket under the choice point; no obstruction in the dueling ground
 for r,h,m in [(1.91,.042,'Pale'),(1.83,.066,'Iron'),(1.62,.079,'Gold'),(1.54,.103,'Dark')]:
  rod(m,(0,6.99,148),(0,7+h,148),r,48)
 inlay(0,7.134,148,1.26,'Gold',16)
 for j in [-1,1]:
  for k in range(4):
   x=(3.21+k*2.39)*j
   block('Dark',(x,4.5,150.25),(2.4,5.47,1.05))
   block('Pale',(x,7.36,150.25),(2.41,.256,1.32))
   cluster(x,7.49,150.25,18,2.16)
   if k%2==1:point((x,8.84,149.2),2.5,6.34)
  for i in range(2):
   x=j*(11.53+1.88*i)
   buttress(x,2,159.43,1.57,28.65)
   block('Wall',(x+j*5,14,160.53),(10.53,36,2.21))
   if j>0:arch(0,16,159.94,10.27+i*1.36,13.32+i*1.45,.91,1.16,'Wall',18,2)
  for z in (151.74,155.96):
   spire(j*10.91,7.13,z,.79,5.33)
   pier(j*10.91,1,z,.85,6.17,1)
 node('Ark')
 with move((0,9.16,154)):funeral_barge()
 for j in [-1,1]:
  point((j*3.26,10.66,150.29),3.17,7.3)
  point((j*8.26,12.86,152.05),2.3,6.8,(.74,.78,.91))
  chain((j*7.26,8.63,154.65),(j*12.7,16.41,157),1.38,.243)
 # the cradle stands just above low water
 for y,w,d,h,m in [(4.78,18.2,7.16,3.8,'Wall'),(6.43,18.7,6.76,.59,'Pale'),(6.94,17.9,6.55,.51,'Dark'),(7.22,17.48,5.77,.074,'Gold'),(7.31,16.1,5.32,.166,'Iron')]:
  block(m,(0,y,154),(w,h,d))
 for state in ['City','Ordinary']:
  node(state,active=state=='Ordinary')
  # gable tucked around the opening
  block('Wall',(0,14.86,161.65),(24,30.4,2.06))
  for step in range(7):
   w=24-step*3.1
   block('Wall',(0,30.1+step*.54,161.65),(w,.65,2.11))
   for side in [-1,1]:spire(side*(w/2-.43),30.37+step*.54,161.44,.43,2.71 if step%2 else 1.43)
  arch(0,16,160.32,11.21,15.42,.535,1.64,'Pale',17,1)
  corona(state=='City')
  for j in [-1,1]:
   chain((11.77*j,23.68,158.31),(j*.76,17.11 if state=='City' else 23.25,155.62),1.23,.218)
  if state=='City':
   with move((0,17.31,155.61),m=rot(Y,-37)*1.32):bell()
   for i in range(37):
    x=(i-18)*.484
    funerary_lamp((x,7.17,151.19),True,1.1)
   for x in (-6,0,6):point((x,8.81,151.2),3.9,8.37)
  else:
   with move((0,23.55,155.61),m=rot(Y,-37)*1.32):bell()
 node('Sea',active=False)
 # black sea seen through the opened rose
 x,z=np.meshgrid(np.linspace(-115,115,152),np.linspace(156,310,152))
 grid('Sea',np.stack([x,3.27+.22*np.sin(z*1.42+np.sin(x)),z],2),np.stack([x,z],2)/24,flip=True)
 with move((0,5.18,186),m=rot(Y,-31)*.87):funeral_barge(False)
 for j in [-1,1]:
  x=j*5.54
  beam('Gold',(x,5.34,186+3.4*j),(0,11.87,186),.176)
  chain((j*10.56,15.66,159),(j*11.62,4.49,159),1.41,.266)
  for i in range(6):
   needle((20+i*5.82)*j,2,177+i*7.92,rnd(1.16,2.98),rnd(9,25),1)
  point((j*3,9.12,184),4.82,12,(.45,.61,.86))
 with move((0,11.65,186),m=rot(Y,-45)*1.33):bell()
 for i in range(4):
  hoop('Foam',(0,3.42+i*.019,186),10.5+i*.63,.023,Y,64,5,.62,-31)
if __name__=='__main__':
 entrance();roads();vigil();basilican();weir();river();smallseat();export('River')
