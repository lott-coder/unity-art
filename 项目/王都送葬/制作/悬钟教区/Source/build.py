from masonry import *
def bell():
 # cast hollow shell. Angular notch drifts along the height of the casting
 p=P([[-2.46,1.16],[-2.39,1.19],[-2.32,1.16],[-2.25,1.065],[-2.11,.956],[-2.04,.948],[-1.94,.895],[-1.85,.87],[-1.53,.80],[-1.28,.754],[-1.05,.727],[-.84,.70],[-.69,.692],[-.62,.721],[-.56,.715],[-.49,.662],[-.42,.643],[-.34,.559],[-.29,.38],[-.25,.014]])
 a=P([.11,.10,.12,.106,-.036,-.033,.024,.012,-.12,-.02,-.085,.02,-.036,-.047,.049,.02,.046,.09,.027,.022])
 def shell(q,reverse=False):
  t=np.linspace(0,1,97)
  ang=t[None,:]*(tau-.096)+a[:,None]+2.22
  pts=np.stack([np.cos(ang)*q[:,1,None],q[:,0,None]+0*ang,-np.sin(ang)*q[:,1,None]],2)
  grid('Bell' if not reverse else 'Iron',pts,flip=reverse)
  return pts
 outer=shell(p);q=p.copy();q[:,1]=np.maximum(.006,q[:,1]-.105);q[:,0]-=np.linspace(0,.12,len(q));inner=shell(q,True)
 grid('Gold',[outer[:,0],inner[:,0]]);grid('Gold',[inner[:,-1],outer[:,-1]])
 grid('Gold',[inner[0],outer[0]])
 for j in [0,-1]:tube('Gold',outer[:,j],.018)
 for i in [1,4,6,10,12,14,17]:
  y,r=p[i];turn('Gold',(0,y,0),[(-.025,r),(-.006,r+.023),(.012,r+.024),(.032,r-.003)],64,start=(2.23+a[i])/D,end=360+(2.11+a[i])/D)
 for j in [2,5,7,9,11,14]:
  with move(axis=Y,d=(2.17+a[j])/D):
   y,r=p[j]
   rod('Gold',(r+.033,y-.044,-.172),(r+.033,y+.044,.172),.032,8)
   for i in [-1,1]:rod('Gold',(r-.065,y+.044*i,.155*i),(r+.066,y+.044*i,.155*i),.048,8)
 for i in range(14):
  with move(axis=Y,d=4+i*360/14):
   if i==5:continue
   points=archline(.144,.28,5)+[0,-1.12,-.735];points[:,2]=-np.interp(points[:,1],p[:,0],p[:,1])
   tube('Gold',points,.016,5)
   for s in [-1,1]:tube('Gold',[(.144*s,-1.12,-.735),(.145*s,-1.51,-.791),(.143*s,-1.92,-.886)],.021,6)
   rod('Gold',(0,-1.27,-.76),(0,-1.72,-.856),.018,6)
   hoop('Gold',(0,-1.335,-.776),.061,.014,Z,14,5)
 rod('Iron',(0,-.23,0),(0,-2.54,0),.068);orb('Gold',(0,-2.43,0),(.18,.26,.18))
 hoop('Bell',(0,-.22,0),.26,.079,Z,24,8)
 for i in [-1,1]:hoop('Gold',(i*.21,-.26,0),.18,.05,Z,18,7)
 point((-.83,-1.02,-2.31),2.35,4.67)
def tower():
 node('Tower',(0,8,12))
 with move(axis=X,d=-90):
  paving(-4,4,0,36,0)
  for x in [-3.82,3.82]:
   block('Wall',(x,.44,18),(.66,.9,36));block('Pale',(x,.94,18),(.71,.13,36))
   block('Gold',(x,1.029,18),(.69,.049,36))
   for i in range(12):
    z=i*3+1.5
    block('Iron',(x,.54,z),(.7,.47,2.74))
    for j in [-1,1]:
     side=(x-.36*math.copysign(1,x),.54,z+.54*j)
     hoop('Gold',side,.196,.023,X,12,5)
    if i%3==0:
     # four enclosed ceramic studs set into the cap in either orientation
     for index in range(4):
      _=[rnd(0,1) for ii in range(4)]
      zz=z+(index-1.5)*.174
      rod('Wax',(x,1.036,zz),(x,1.13,zz),.077,8)
      rod('Glow',(x,1.124,zz),(x,1.148,zz),.047,8)
  for i in range(1,4):
   inlay(0,.035,i*9,2.15,'Gold')
   for j in [-1,1]:block('Gold',(0,.016,i*9+j*2.32),(7,.019,.046))
  for z in [0.45,35.55]:
   block('Iron',(0,.015,z),(7,.025,.57))
   for x in np.arange(-3,3.1,.55):rod('Gold',(x,.021,z),(x,.058,z),.061,8)
 for j in [-1,1]:
  for z in [-6.62,-.15]:
   for i in range(4):
    pier(j*3.89,i*9,z,.461,9,2)
    for yy in [i*9+.55,i*9+8.45]:block('Pale',(j*3.89,yy,z),(.94,.18,.92))
   spire(3.89*j,36,z,.48,1.92)
  for i in range(5):
   yy=9*i
   if i==0 and j<0:
    beam('Pale',(-3.89,0,-6.22),(-3.89,1,-6.92),.30)
    beam('Gold',(-3.89,.25,-.06),(-3.89,1.33,-.95),.11)
    continue
   block('Wall',(j*3.883,yy,-3.34),(.71,.66,6.66))
   for sy in [-1,1]:block('Gold',(j*3.88,yy+.31*sy,-3.4),(.78,.053,6.62))
   block('Pale',(j*3.875,yy,-3.59),(.76,.13,5.78))
  for i in range(4):
   yy=i*9
   with move((3.88*j,yy,-3.45),Y,90):
    arch(0,4.1,0,2.94,4.12,.366,.56,'Wall',10,2)
    for s in [-1,1]:
     arch(1.51*s,4.03,0,1.34,2.25,.12,.22,'Pale',7,1)
    rod('Gold',(0,4.17,0),(0,6.2,0),.057,7)
    rod('Gold',(0,7.58,0),(0,8.33,0),.057,7)
    rod('Pale',(0,4.07,0),(0,4.6,0),.181,8,.041)
    star((0,6.88,0),.78,10,'Gold',.039,1)
   if i in [2,3]:
    pennant(j*4.21,yy+7,-3.09,1.7,4.53,90*j)
 for i in range(4):
  arch(0,i*9+3.73,-6.62,3.52,4.46,.408,.71,'Pale',12,2)
  block('Dark',(0,i*9+8.72,-6.62),(8.6,.47,.97))
  for j in [-1,1]:
   block('Gold',(0,i*9+8.72+j*.205,-6.62),(8.46,.072,1.09))
   star((j*2.53,i*9+7.51,-6.66),.64,8,'Gold',.038)
  if i==2:
   for j in [-1,1]:chain((3.74*j,i*9+8.46,-6.68),(0,i*9+5.1,-6.68),1.14,.106,'Iron')
 block('Pale',(0,.25,-6.56),(8.32,.51,.91))
 # bell yoke anchored only to the west rib, free right-hand carriageway
 rod('Iron',(-3.85,4.47,-1.44),(-1.47,4.47,-1.44),.14,12)
 beam('Gold',(-3.76,5.73,-1.46),(-2.72,4.49,-1.46),.155)
 rod('Gold',(-1.91,4.47,-1.44),(-1.58,4.47,-1.44),.215,14)
 for x in [-3.77,3.77]:
  rod('Gold',(x-.62,0,0),(x+.62,0,0),.36,14)
 node('Tower/Bell',(-1.8,4.47,-1.44));bell()
 node('Belfry')
 for j in [-1,1]:
  for z in [5.65,12.48]:
   pier(3.9*j,3.69,z,.44,4.28,2);block('Gold',(3.9*j,7.78,z),(1,.16,1))
  if j>0:chain((j*3.88,7.65,5.65),(j*3.88,7.65,12.42),.68,.128,'Gold')
 node('Approach',active=False);paving(-4,4,5,12,8,mat='Dock')
 for x in [-3.71,3.71]:rail((x,8,5.12),(x,8,11.6))
def machines():
 node('Shortcut',(15,8,-12),(68,0,0))
 L=math.sqrt(164)
 paving(-3,3,-L,0,0,mat='Dock')
 for x in [-2.87,2.87]:
  block('Iron',(x,.076,-L/2),(.24,.14,L))
  for i in range(1,9):
   z=-i*L/9
   block('Gold',(x,.141,z),(.28,.04,.22))
   rod('Gold',(x,.15,z),(x,.19,z),.061,6)
 for i in range(2,9,2):block('Iron',(0,.009,-i*L/9),(5.95,.02,.12))
 node('Crank',(15,8,-11))
 for j in [-1,1]:
  pier(j*3.35,-8,-1.3,.61,12.21,1)
  spire(j*3.35,4.21,-1.3,.56,2.6)
  beam('Iron',(j*3.35,.13,-1),(j*.5,.13,-1),.23)
  block('Gold',(1.73+j*.58,.4,0),(.19,.86,.39));block('Iron',(1.73+j*.58,.11,0),(.49,.21,1.11))
 node('Crank/Wheel',(1.73,.846,0))
 rod('Dock',(-.66,0,0),(.78,0,0),.44,16)
 for i in range(9):hoop('Iron',(-.4+.102*i,0,0),.45,.052,X,20,6)
 for side in [-1,1]:
  x=.73*side;hoop('Gold',(x,0,0),.65,.06,X,24)
  for i in range(8):
   with move((x,0,0),X,i*45):rod('Gold',(0,0,0),(0,.78,0),.041,7)
 node('Coffin',(-15,0,-30))
 block('Dark',(0,.07,0),(1.28,.14,2.73))
 for s in [-1,1]:
  block('Pale',(.627*s,.275,0),(.17,.55,2.63))
  block('Pale',(0,.257,s*1.31),(1.43,.52,.12))
  for y in [.095,.485]:
   block('Gold',(.627*s,y,0),(.19,.052,2.67));block('Gold',(0,y,s*1.314),(1.445,.052,.145))
  for z in [-.91,-.45,0,.45,.91]:
   with move((.72*s,.296,z),Y,90):
    hoop('Iron',(0,0,0),.134,.026,Z,14,5)
    rod('Gold',(0,-.135,0),(0,.135,0),.023,6)
  cluster(.985*s,0,1.19,8)
 node('Coffin/Lid',(-.73,.553,0))
 for y,w,l,mat in [(0,1.5,2.77,'Dark'),(.06,1.44,2.72,'Gold'),(.102,1.4,2.68,'Pale'),(.164,1.23,2.44,'Dark')]:block(mat,(.73,y,0),(w,.085,l))
 inlay(.73,.227,.23,.49)
 block('Gold',(.73,.215,-.39),(.055,.03,1.51));block('Gold',(.73,.219,-.537),(.53,.035,.055))
 for i,p in enumerate([(-15,0,-25),(15,8,-7),(0,8,55)]):
  node('Vigil'+str(i),p)
  turn('Iron',(0,0,0),[(0,.14),(.007,.48),(.11,.425),(.17,.29),(.24,.22),(.55,.105),(.7,.27),(.74,.36),(.87,.379)],12,flutes=6,amp=.1)
  for h,r in [(.16,.32),(.28,.225),(.56,.187),(.85,.39)]:hoop('Gold',(0,h,0),r,.04,Y,20)
  for j in range(8):
   with move(axis=Y,d=j*45):
    rod('Gold',(.37,.84,0),(.45,1.16,0),.04,6,.003)
    hoop('Gold',(.218,.72,0),.084,.017,Z,12,5,1.56)
  for s in [-1,1]:
   if s==1:hoop('Gold',(0,1.12,0),.56,.02,Y*0+Z,32,5,1.45)
   cluster(.61*s,0,.24,7,.89)
  inlay(0,.028,0,.98,'Gold')
  node('Vigil'+str(i)+'/Flame',(0,.8,0))
  tube('Glow',[(0,.01,0),(0,.18,0),(-.04,.46,0),(.07,.74,.015),(.046,.98,.028),(-.035,1.11,0)],[.087,.18,.144,.075,.043,.004],12)
  for j in range(5):fire(.152*cos(j*1.257),0,.152*sin(j*1.257),.069,.43+.135*sin(j*2.32))
  point((0,.64,0),4.75,5.44)
 node('Shackle',(0,8,3))
 turn('Iron',(0,0,0),[(0,.1),(.01,.85),(.13,.78),(.22,.42),(.36,.38),(.366,.08)],12)
 hoop('Gold',(0,.14,0),.74,.05,Y)
 node('Shackle/Bound')
 hoop('Gold',(0,.87,0),.436,.134,Z,28,8,1.54)
 rod('Glow',(0,.43,0),(0,1.23,0),.045);point((0,1.1,-.4),2,3)
 for j in [-1,1]:chain((j*.23,1.39,0),(j*3.82,11.1,2.44),1.24,.21,'Gold',12)
 node('Shackle/Released',active=False)
 for j in [-1,1]:
  with move((j*.44,.2,.01),X,79):hoop('Iron',(0,0,0),.34,.089,Z,20,7,1.67)
 node('Warning')
 for state in [False,True]:
  node('Warning/'+('Taut' if state else 'Slack'),active=not state)
  for a,b in [((-17.9,4.82,-19.45),(-17.9,3.64,-11.48)),((-12.1,4.82,-19.45),(-12.1,3.64,-11.48)),((-17.9,3.9,-8.52),(-17.9,7.73,2.1)),((-8.92,12.2,-7.58),(-8.92,12.1,-14.36)),((-8.92,12.1,-4.42),(-8.92,12.1,4.25))]:
   chain(a,b,.09 if state else 1.41,.149,'Gold' if state else 'Iron',12)
 node('WarningBells')
 for x,y,z in [(-8.92,8,-14.36),(-8.92,8,4.25)]:pier(x,y,z,.29,4.43);spire(x,y+4.43,z,.25,1.22)
 for i,(x,y,z) in enumerate([(-15,5.46,-11.72),(-15,9.42,2.1),(-6,13.65,-7.68),(15,13.01,-.36)]):
  with move((x,y,z)):
   rod('Iron',(0,0,0),(0,1.6,0),.055)
   hoop('Gold',(0,.06,0),.13,.04)
  node('WarningBells/Toll'+str(i),(x,y,z))
  turn('Bell',(0,0,0),[(-1.02,.46),(-.94,.42),(-.77,.34),(-.21,.25),(-.13,.18),(-.09,.04)],20)
  for dy,r in [(-1.02,.47),(-.78,.35),(-.26,.26)]:hoop('Gold',(0,dy,0),r,.027,Y,18,6)
  rod('Gold',(0,-.15,0),(0,-1.05,0),.041);orb('Gold',(0,-1.05,0),(.11,.13,.11),10,6)
  node('WarningBells')
 node('Curtain',(9,8,-7),active=False)
 for z in np.arange(-2.8,3,.72):chain((0,0,z),(0,4.42,z),0,.123,'Gold',8)
