# Remove the old window plates on the platform side and install recessed coaches.
basis();group('07_Local')
def coachPlate(f):
 pts,c,uvs,light=f
 Zs=[v[2] for v in pts]
 return max(Zs)-min(Zs)<.00001 and min(Zs)<-13.425 and (abs(Zs[0]+13.564)<.003 or abs(Zs[0]+13.606)<.002)
for i,f in enumerate(G[name]):
 if not coachPlate(f):continue
 pts,c,st,l=f
 # light-catching surround remains, scenery is now set into the window
 G[name][i]=(tuple((x,y,z+.027) for x,y,z in pts),'305267',solid,.14)
 types[(name,i)]=16
for X in [-17.78,-2.56,12.66]:
 for j in range(-5,6):
  u=X+j*1.311
  if not -18<u<19:continue
  if j in [-3,0,3]:
   for t in [-1,1]:
    front(u+t*.303,9.235,-13.611,.425,.862,'476b79',light=.12)
    front(u+t*.303,9.594,-13.616,.429,.06,'ffdda3',light=.779)
    front(u+t*.303,9.021,-13.616,.399,.176,'6f918e')
    front(u+t*.303,9.113,-13.619,.402,.023,'e7bd89')
    tag(16);front(u+t*.303,9.418,-13.622,.422,.061,'89baca');tag(0)
    box(u+t*.182,8.626,-13.631,.143,.09,.044,'e35736')
   box(u,10.064,-13.696,.88,.19,.138,ink)
   panel(u,10.064,-13.773,.778,.182,'dir9',.843)
  else:
   # raised smoked window with handles beyond the outer lip
   box(u,9.248,-13.599,1.064,1.196,.055,'294154')
   for t in [-1,1]:front(u+t*.232,9.293,-13.631,.416,.867,'51767c',light=.169)
   front(u,9.744,-13.634,1.023,.071,'ffebb6',light=.843)
   box(u,8.781,-13.639,1,.228,.039,'924b46')
   box(u,8.908,-13.662,1.04,.057,.054,'dbaf83')
   for q in [-1,0,1]:
    tx=u+.287*q
    front(tx,9.608,-13.649,.017,.235,'d2c7a6')
    halo(tx,9.432,-13.658,.065,'e2d9bb',.019,10)
   for t in [-1,1]:
    box(u+t*.497,9.272,-13.666,.032,1.093,.043,steel)
   tag(16);face([(u+.103,8.69,-13.692),(u-.409,9.817,-13.692),(u-.325,9.817,-13.692),(u+.186,8.69,-13.692)],'7798ad',light=.26);tag(0)
   bezel(u,9.25,-13.688,1.159,1.279,.072,.047,nav)
   for t in [-1,1]:box(u+t*.412,8.528,-13.526,.037,.057,.044,steel)
 for t in [-1,1]:
  x0=X+t*6.97
  for q in range(5):box(x0+q*.075*t,8.99,-13.561,.061,2.401,.148,steel if q%2 else nav)
 box(X,10.274,-13.457,14.84,.154,.285,'759993')
 tag(4)
 for j in range(14):box(X-3.3+j*.51,10.572,-13.062,.367,.194,.152,'799296')
 tag(0)
# Smaller fittings complete the tapers of the clock, lamp standards and viaduct.
group('02_SunsetClock')
for ang in [0,90,180,270]:
 basis(-6,4,ang)
 for x in [-1.092,1.092]:
  rod((x,4.115,-1.044),(x,6.45,-1.044),.067,'c79358',8)
  for y in [4.34,5.01,6.25]:rod((x,y,-1.044),(x,y+.086,-1.044),.092,steel,8)
 for j in [-1,0,1]:
  box(.547*j,4.42,-1.051,.387,.293,.163,'836342')
  front(.547*j,4.428,-1.137,.283,.147,'ffcb86',light=.897)
basis()
group('Inside_Clock')
for t in [-1,1]:
 for j in range(6):
  U=-10.67+(j+.5)*.947;V=4+t*2.821
  box(U,4.22,V,.927,.228,.46,'805449')
  leaf(U,4.292,V,.846,R(.42,.831),.031,'598755',.177*t)
  for q in range(3):
   X=U+(q-1)*.204
   leaf(X,4.044-.29*sin(j+q)**2,V+.311*t,.514,R(.438,.682),.08,'74954b',.11*t)
  if j in [0,5]:flower(U,4.65,V,.164)
for z in np.arange(1.451,6.793,.492):box(-8,3.491,z,5.422,.104,.109,'765049')
basis(-7.03,4,-90)
for U in [-.764,.753]:
 rod((U,.601,-.188),(U,3.321,-.188),.046,gold,6)
 rod((U,.633,-.188),(U,.885,-.188),.114,copper,9)
for q in range(9):
 U=(q-4)*.147
 box(U,.781,-.22,.035,.171,.114,'c19e68')
basis()
group('15_Furniture')
for x,z,ang in [(-13.6,4.90,0),(10,.42,-90),(-13.34,-1,180),(-1.4,44.6,90),(12.2,45,-90)]:
 basis(x,z,ang);tag(3)
 for j in range(4):box(0,.482,-.229+j*.148,2.29,.035,.108,'c48054')
 tag(4)
 for s in [-1,1]:
  curve((s*1.014,.458,-.21),(s*1.014,.917,-.363),(s*1.014,.761,.116),.03,steel,7)
  box(s*.92,.063,0,.247,.086,.684,'54878e')
  for j in range(3):
   rod((s*.924,.654+.146*j,.122),(s*.924,.654+.146*j,.16),.022,'d49b65',7)
 tag(0)
basis()
# Back-alley service items within their previous footprints
for x,z,ang in [(-19.32,32,90),(-19.32,33.32,90),(-10.33,41.65,180),(8.37,42.65,180),(9.65,42.65,180),(9.2,-8.78,180),(-9.36,-8.78,180),(-10.56,-8.78,180)]:
 group('08_NorthExit' if z<0 else '10_Yard');basis(x,z,ang)
 for s in [-1,1]:
  tag(4)
  box(.553*s,.98,-.399,.057,1.947,.144,'4b7478')
  box(.573*s,.352,0,.036,.35,.621,steel)
  for i in range(8):box(.597*s,.226+i*.037,0,.022,.018,.524,'9fa8a1')
  for y in [1.582,1.683,1.787]:box(.58*s,y,0,.03,.048,.72,ivory)
  tag(6);sideart(.579*s,1.093,-.054,.663,.736,sheet(34+int(abs(x))%6),s,.193);tag(0)
 bezel(-.144,.351,-.44,.71,.317,.086,.037,'8d8e7a')
 front(-.142,.315,-.482,.61,.127,'264354')
 box(.298,.635,-.511,.251,.338,.074,steel)
 box(.298,.609,-.562,.211,.068,.092,nav)
 rod((.312,.718,-.562),(.312,.718,-.589),.039,gold,9)
 box(0,1.839,-.471,1.009,.055,.081,'fff0c2',light=.952)
 for j in range(2):
  for i in range(6):syrup((i-2.5)*.143,1.001+j*.354,-.50,.052,i+j)
basis()
group('10_Yard')
for z in [31.5,34]:
 basis(-13.64,z,-90)
 for i in range(2):
  Y=.424+i*.71
  bezel(0,Y,-.455,.982,.69,.066,.04,'688491')
  box(0,Y,-.477,.64,.62,.043,'354451')
  for r in np.arange(.071,.321,.049):halo(0,Y,-.511,r,'9da29a',.014,17)
  for q in range(6):
   t=tau*q/6
   rod((0,Y,-.522),(.3*cos(t),Y+.3*sin(t),-.522),.013,steel,4)
  for t in [-1,1]:
   for q in [0,.26]:box(t*.518,Y,-.08+q,.033,.661,.044,'98a49d')
  tag(6);sideart(-.509,Y,.043,.293,.17,sheet(57),-1,.074);tag(0)
 for q in [-1,1]:
  curve((q*.41,1.45,-.204),(q*.46,1.938,-.253),(q*.45,2.201,.372),.033,'856349',8)
basis()
group('20_Corners')
for x,z,ang,w in [(-5.7,30.15,90,4.3),(-13,32.35,-90,8.7),(-19.75,53.4,-90,8.8)]:
 basis(x,z,ang)
 for j in range(round(w/1.95)):
  u=(j+.5)*w/round(w/1.95)-w*.5
  bezel(u,1.96,-.128,1.276,1.971,.086,.033,steel)
  for t in [-1,1]:rod((u+.87*t,0,-.145),(u+.87*t,3.82,-.145),.038,'976c59',6)
  box(u,2.99,-.204,1.171,.052,.231,wood)
 for j in range(4):box(0,.275+j*.069,-.281,w,.024,.051,'425668')
basis()
# Corner sill, porcelain labels, paper menus and the two sides of the reading table.
for key,x,z,ang,w,d,idx in rooms:
 group('Inside_'+key);basis(x,z,ang);s=w*.5
 if key in ['Soda','Juice']:
  for t in [-1,1]:
   for j in [0,2,3]:
    U=t*(1.83+.392*j)
    tag(6);front(U,.711,.234,.102,.141,'ffffff',list(reversed(sheet(j+33))),.24);tag(0)
   for i in range(2):
    u=t*(2.018+i*.721)
    rod((u,.55,.201),(u,.603,.201),.081,'e1d8b2',10)
    rod((u,.602,.201),(u,.611,.201),.079,'f3c043',10)
   for v in [.808,1.23,1.637]:box(t*(s-.765),v,d-1.268,.812,.021,.032,steel)
 if key=='Books':
  for j in range(6):
   tag(6);sideart(s-.828,.918+.063*j,1.46,.544,.059,sheet(j+2),-1);tag(0)
  openbook(s-.637,1.275,1.397,.207)
  # adjustable reading lamp articulated to a post on the table
  rod((s-.341,.881,1.794),(s-.341,1.276,1.796),.027,gold)
  rod((s-.341,.891,1.794),(s-.341,.907,1.794),.111,nav,12)
  for k in range(4):
   box(s-.83,.189+k*.153,1.402,.055,.065,1.113,'946450')
 if key=='Flower':
  for t in [-1,1]:
   for i in range(5):
    X=t*(s-.592);v=1.117+i*.757
    for a1 in range(4):
     leaf(X,.49,v,.58,.912,a1*1.34,'448445',.146)
    for j in range(4):
     h=1.141+.228*sin(j+i)
     for q in range(3):flower(X+.177*cos(j),h+.035*q,v+.211*sin(j),.143-.031*q)
 if key in ['Soda','Juice','Cafe','Roast','Ramen','Bakery','Film','Portrait','Garage','Inn','Hotel']:
  for t in [-1,1]:
   U=t*min(2.189,s-.445)
   if key not in ['Portrait','Film']:
    box(U,2.257,d-.225,.077,2.01,.12,walnut)
    for v in [1.499,3.163]:box(U,v,d-.253,.172,.089,.136,'d89a4d')
basis()




