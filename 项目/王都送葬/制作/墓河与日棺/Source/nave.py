from crypt import *
def lancet(x,y,z,w,h,glass='Glass'):
 with move((x,y,z)):
  p=archline(w,h*.36,9)+[0,h*.64,0]
  pts=np.vstack([[-w,0,0],p,[w,0,0]])
  put(glass,pts,[[0,k,k+1] for k in range(1,len(pts)-1)],pts[:,:2]/(2*w))
  arch(0,h*.64,-.1,w,h*.36,.24,.42,'Pale',8,1)
  for side in [-1,1]:
   rod('Dark',(side*w,0,-.11),(side*w,h*.65,-.11),.163,6)
   rod('Gold',(side*w*.38,0,-.11),(side*w*.38,h*.62,-.11),.045,5)
   arch(side*w*.49,h*.61,-.116,w*.468,h*.133,.074,.094,'Dark',6,0)
  hoop('Gold',(0,h*.796,-.142),w*.34,.061,Z,12,5)
  rod('Dark',(0,0,-.13),(0,h*.72,-.13),.053,6)
  for j in [.14,.31,.49,.605]:block('Iron',(0,j*h,-.058),(2*w,.079,.088))
def aisle_side(left):
 # x-local towards south on the east bank. Negative local z looks into the nave.
 s=-1 if left else 1
 with move((s*(19.21 if left else 30.4),0,75.46),Y,s*90):
  for i in range(8):
   t=-(5.25+i*10.5)*s
   for x in [t-5.25*s]+([t+5.25*s] if not i else []):
    pier(x,1.82,0,1.28,14.3,2)
    pier(x,16.12,0,.894,9.6,1)
    for j in [-1,1]:rod('Gold',(x+.512*j,6,-.61),(x+.512*j,15.4,-.61),.047,6)
    spire(x,25.63,0,.79,4.36)
   block('Wall',(t,14.5,4.5),(10.5,32,1.26))
   block('Dark',(t,6.42,2.87),(10.5,12.84,2.46))
   arch(t,11.12,-.41,4.41,5.19,.804,2.4,'Wall',11,1)
   for y,h,w,m in [(2,1.8,5,'Dark'),(5.11,.26,3.34,'Gold'),(5.57,.44,3.89,'Pale'),(16.89,.96,5.32,'Wall'),(17.39,.11,5.44,'Gold'),(17.56,.22,5.84,'Pale'),(26.87,1,6.2,'Dark')]:
    block(m,(t,y,1.97),(10.5,h,w))
   for j in [-1,1]:
    x=t+1.79*j
    lancet(x,17.78,2.33,1.53,8)
    lancet(x,6.07,1.26,1.46,6.03,'Shade')
   if i%2==0:
    pennant(t+4.71*s,16.28,-1.416,1.76,7.3,180)
    star((t,13.47,.18),1.43,12,'Gold',.071,0)
   else:
    chain((t,16.19,.03),(t,13.44,.03),0,.145)
    with move((t,10.38,.03),m=np.eye(3)*3.04):funerary_lamp((0,0,0))
    point((t,11.26,-1.61),3,7.6)
   if i in (1,4):point((t,19.8,-.54),2.45,11.62,(.3,.61,.87))
def basilican():
 node('WestWall');aisle_side(True)
 node('EastWall');aisle_side(False)
 node('RiverVault')
 block('Dark',(5.5,1.51,117),(64,1.04,86))
 block('Wall',(4.92,25.68,74.3),(55,13.59,1.33))
 block('Wall',(26.1,10.66,74.7),(12.4,20,1.93))
 for x in [21.86,26.24]:
  with move((x,8.02,75.84),Y,180):lancet(0,0,0,1.76,8.34,'Shade')
 for z in [76,86,96,106,116,126]:
  arch(0,17.38,z,18.34,12.06,1.16,1.42,'Wall',16,1)
  for off in [-.69,.69]:tube('Pale',archline(18.02,11.84,15)+[0,17.38,z+off],.27)
  if z<126:
   # ribbed vault and crossing webs
   for v in [-1,1]:
    a=archline(18.29,12,16)
    a[:,2]=a[:,0]*(5/18.29)*v
    tube('Pale',a+[0,17.82,z+5],.21)
   arc=archline(18.58,12.14,16)
   grid('Wall',[arc+[0,17.61,z],arc+[0,17.61,z+10]],flip=False)
   grid('Roof',[arc+[0,17.61,z],arc+[0,17.61,z+10]],flip=True)
   turn('Gold',(0,29.29,z+5),[(0,.15),(.31,.58),(.7,.9)],10)
  if z<=116:
   # inner colonnade separates the bypass from the water, clear of both ramps
   if z==96:x=20.54
   elif z==106:x=11.12
   elif z==116:x=13.19
   else:x=20.54
   pier(x,1,z-.47 if z!=96 else 94.49,1.16,16.64,2)
   beam('Wall',(x,17.31,z),(18.42,17.31,z),1.44,1.22)
  if z>=106:
   for j in [-1,1]:
    x=17.69*j
    chain((x,16.4,z),(x*.53,24.71,z),1.7,.25)
    block('Dark',(x,18,z),(2.1,9.08,3.48))
 block('Roof',(24.77,23.89,115.5),(13.22,1.47,81.43))
 # stone corbels along upper springing, returned around the east aisle
 for j in [-1,1]:
  x=j*17.69
  for z in (106,116,126):
   turn('Wall',(x,10.54,z),[(0,.084),(1.02,.56),(2.77,1.19),(3.02,1.76)],8)
   turn('Gold',(x,11.44,z),[(0,.53),(.062,.66),(.129,.63)],8)
   hoop('Gold',(x,13.46,z),1.7,.081,Y,12)
   beam('Pale',(x,12.89,z),(x+j*1.21,17.38,z),.42)
   if j<0 or z==126:pier(x,1.47,z,.84,10.19,2)
  # distant sacrarium between clerestories
  with move((17.7*j,0,142.5),Y,90*j):
   block('Dark',(0,9.76,2.92),(34.56,20.36,1.91))
   for i in [-1,0,1]:
    for side in [-1,1]:lancet(i*11+side*2.18,4.91,1.89,1.68,11.52,'Shade')
    star((i*11,13.3,1.43),1.59,12,'Gold',.064,0)
    for y in [5.36,7.31,17.36]:block('Pale',(i*11,y,1.48),(11,.27,.51))
    point((i*11,9.22,.24),1.52,6.48,(.32,.58,.78))
 block('Wall',(27,11.86,160.11),(19.02,28.1,2.68))
 block('Wall',(24.76,11.7,125.93),(13.37,26.3,1.34))
 for x in [20.3,24.7,29]:
  lancet(x,5.61,125.11,1.68,11.82)
  arch(x,13.86,124.24,2.04,4.36,.219,.29,'Wall',8,1)
 for z in [76,86,96,106,116,126]:
  for side in [-1,1]:
   # major vault rods meet the actual pier neck
   h=17.38
   v=18.5*side
   if side>0 and z<=96:
    beam('Pale',(20.54,12.34,z-1.51 if z==96 else z-.47),(18.54,17.46,z),.64)
   if z<=96 and side<0:beam('Pale',(-19.21,14.3,z),(-18.54,17.54,z),.7)
   turn('Gold',(v,h-.31,z),[(0,.37),(.17,.98),(.29,.98),(.35,.89)],8)
 # enclosure over the north choir, open central bay
 node('ChoirAisle')
 for j in [-1,1]:
  for z in [126,137,148,159]:
   x=j*14.41
   pier(x,1.22,z,1.31,16.7,2)
   pier(x,17.92,z,.901,7.48,1)
   spire(x,25.39,z,1.23,6.41)
   pennant(x-j*.61,17.71,z-.94,2.2,10 if z!=137 else 7.42)
   if z<159:
    with move((x,0,z+5.5),Y,90*j):
     arch(0,12.45,0,4.57,5.61,.928,1.77,'Wall',13,1)
     for i in [-1,1]:
      lancet(i*2.13,18.77,3.37,1.75,7.15)
     block('Wall',(0,21.96,3.96),(11,11.51,1.04))
     block('Pale',(0,18.96,1.28),(11,.39,4.92))
     block('Dark',(0,25.94,1.28),(11,.5,5.1))
    for b in [-1,1]:spire(x-b*.71,23.6,z+1.31*b,.448,3.76)
  for z in ([126,158] if j==1 else []):
   p=archline(14.26,12,16)+[0,17.8,z]
   tube('Pale',p,.83,8)
   tube('Gold',p-Y*.66,.087,6)
  for z in [129,145]:
   chain((14*j,18,z),(6.61*j,23.8,z+.7),1.85,.22)
   rod('Iron',(6.61*j,23.8,z+.7),(14*j,25.21,z),.19,8)
  for z in (129,134,142,147):
   cluster(11.54*j,7.03,z,7,1.42)
 # tracery behind the gate from inside
 node('Return')
 star((0,17.91,75.78),2.11,16,'Gold',.095)
 arch(0,12.91,75.68,3.76,2.99,.54,.92,'Wall',14,2)
 for j in [-1,1]:
  pier(4.07*j,8,75.78,.56,5.08,2)
  cluster(4.71*j,8,76.64,14,1.48)
  point((4.33*j,9.34,77.09),3.25,6.15)
 for x,z in [(-6.7,92),(7.22,89),(3.41,104),(-7,111),(5.21,121)]:
  point((x,8.83,z),1.72,10.54,(.26,.6,.9))
