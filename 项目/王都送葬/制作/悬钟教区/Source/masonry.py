from mesh import *
random.seed(917)
pick=random.choice
rnd=random.uniform
def archline(r,h,n=12):
 t=np.linspace(0,1,n+1)
 x=r*(1-(.65*t*t+.35*t**3));y=h*t
 return np.vstack([np.c_[-x,y,0*t],np.c_[x,y,0*t][-2::-1]])
def arch(x,y,z,r,h,w,depth,mat='Pale',n=10,detail=1):
 # vault with a pointed crown, separate reveal and soffit
 with move((x,y,z)):
  p=archline(r,h,n);q=archline(r+w,h+w*1.16,n)
  v=Z*depth*.5
  for a,b in [(p-v,q-v),(q-v,q+v),(q+v,p+v),(p+v,p-v)]:
   grid(mat,[a,b],flip=True)
  if detail:
   for f in [-1,1]:
    tube('Gold',p+v*f,w*.107,6)
    tube('Dark',q+v*f,w*.19,7)
    if detail>1:
     tube('Pale',.46*p+.54*q+v*f,w*.25,9)
     for j in range(1,len(p)-1):
      beam('Dark',p[j]+v*f,q[j]+v*f,w*.045)
def spire(x,y,z,r,h,detail=1):
 turn('Roof',(x,y,z),[(0,.008),(0,1.05*r),(.12*h,.87*r),(.7*h,.2*r),(h,.012)],8)
 if detail:
  turn('Gold',(x,y,z),[(0,r),(.03*h,1.08*r),(.05*h,1.04*r)],8)
  for t in np.arange(0,tau,.5*pi):
   v=P([cos(t),0,sin(t)])*r
   tube('Gold',[(x,y,z)+v,(x,y+h*.12,z)+v*.87,(x,y+h*.7,z)+v*.205,(x,y+h,z)],max(.017,r*.022),5)
  rod('Gold',(x,y+h*.86,z),(x,y+h*1.13,z),r*.082,8,.006)
def pier(x,y,z,r,h,detail=1,mat='Wall'):
 base=P([x,y,z])
 turn(mat,base,[(0,r*.94),(.12*h,r*.91),(.16*h,.69*r),(.79*h,.59*r),(.94*h,.86*r),(h,r*.94)],8)
 if detail:
  for t in np.arange(0,tau,pi/2):
   v=base+r*.64*(X*cos(t)+Z*sin(t));rod('Pale',v+.12*h*Y,v+h*.875*Y,.17*r,8,.145*r)
  for dist,flip in [(0,1),(h,-1)]:
   b=base+Y*dist
   turn('Pale',b,[(0,.65*r),(.01*r,r),(.24*r,r),(.35*r,.9*r),(.44*r,.94*r),(.61*r,.7*r)],8,Y*flip)
   turn('Gold',b,[(.26*r,1.021*r),(.29*r,1.055*r),(.39*r,1.01*r),(.46*r,.94*r)],8,Y*flip)
  if detail>1:
   for dy in (.24,.72,.82):
    turn('Gold',base+Y*dy*h,[(0,r*.74),(.065*r,.864*r),(.13*r,.82*r),(.21*r,.72*r)],12)
def star(c,r,n,mat='Gold',th=.04,detail=1):
 with move(c):
  for radius,mult in ((.21,1.3),(.77,1),(.95,1.45),(1.03,.66)):hoop(mat,(0,0,0),r*radius,th*mult,Z,max(32,n*4),6)
  for i in range(n):
   with move(axis=Z,d=i*360/n):
    a=pi/n
    if detail:
     pts=[(0,r*.2,0),(-r*.35*sin(a),.36*r,0),(-sin(a)*.71*r,.58*r,0),(-.51*sin(a)*r,.69*r,0),(0,.8*r,0),(.51*sin(a)*r,.69*r,0),(sin(a)*.71*r,.58*r,0),(r*.35*sin(a),.36*r,0)]
     tube(mat,pts,th*.68,5,True)
     if detail>1:hoop(mat,(0,r*.87,0),r*.097,th*.65,Z,12,5)
    rod(mat,(0,r*.2,0),(0,r*(1.22 if i%2==0 else 1.08),0),th*.78,5,th*.15)
def chain(a,b,sag=.8,r=.14,mat='Iron',res=10):
 a,b=P(a),P(b);l=np.linalg.norm(a-b);n=max(2,round((l+.65*sag*sag/l)/(r*2.24)))
 def at(t):return a+(b-a)*t-Y*(sag*4*t*(1-t))
 for i in range(n):
  t=(i+.5)/n;c=at(t);u,v,w=frame(at(t+.01)-at(t-.01));axis=u if i%2 else v
  t=np.arange(res)*tau/res
  tube(mat,c+np.cos(t)[:,None]*w*(r*1.64)+np.sin(t)[:,None]*axis*r,.34*r,5,True)
def pennant(x,y,z,w,h,mode=0):
 with move((x,y,z),Y,mode):
  v,u=np.meshgrid(np.linspace(0,1,17),np.linspace(-.5,.5,18),indexing='ij')
  a=(np.sin(20*u+v*4)*.04+np.cos(11*u+2*v)*.065)*w
  points=np.stack([w*(u+.27*v**2),-v*(1-(abs(u)*.38+.055*np.sin(u*11)+.038*np.sin(66*u))*v**3)*h,a+.15*h*v**1.5+.18*w*np.sin(v*6)*v],2)
  for flip in [False,True]:grid('Red',points,flip=flip)
  for col in (1,16):tube('Gold',points[:,col],.017*w,5)
  rod('Gold',(-w*.62,0,0),(w*.62,0,0),.047*w)
def fire(x,y,z,w=.12,h=.36):
 turn('Glow',(x,y,z),[(0,.001),(.14*h,.67*w),(.42*h,.88*w),(.84*h,.25*w),(h,.001)],8,flutes=3,amp=.16)
def cluster(x,y,z,n=6,sz=1):
 for i in range(n):
  a=rnd(-.31,.31)*sz+x;b=rnd(-.25,.25)*sz+z;r=rnd(.032,.074)*sz;h=rnd(.12,.51)*sz
  rod('Wax',(a,y,b),(a,y+h,b),r,7);fire(a,y+h,b,r*.7,r*2.45)
def inlay(x,y,z,r,mat='Gold',n=12):
 with move((x,y,z),X,90):
  star((0,0,0),r,n,mat,.017 if r<3 else .026,1)
def rail(a,b,tall=False):
 a,b=P(a),P(b);d=b-a;n=max(1,round(np.linalg.norm(d)/3.6))
 for i in range(n+1):
  p=a+d*(i/n)
  block('Wall',p+Y*.42,(.44,.88,.44));block('Pale',p+Y*.85,(.54,.14,.54))
  if tall and i%2==0:spire(*list(p+Y*.93),.22,.86)
  else:rod('Gold',p+.93*Y,p+Y*1.14,.12,6,.015)
  if i<n:
   q=p+d/n;beam('Pale',p+.115*Y,q+.115*Y,.24,.28)
   if i%4!=2:
    beam('Dark',p+.72*Y,q+.72*Y,.16,.15);beam('Gold',p+.8*Y,q+.8*Y,.045)
    for j in range(1,5):
     t=p+d/n*j/5;rod('Wall',t+.18*Y,t+.68*Y,.072,6)
def paving(l,r,n,f,y,dy=0,dx=0,mat='Floor',border=1):
 w=r-l;d=f-n;h=y+(dx+dy)*.5;x=(l+r)/2;z=(n+f)/2
 block('Wall',(x,h-.54,z),(w, .79,d),(dx,dy))
 block(mat,(x,h-.08,z),(w,.16,d),(dx,dy))
 if border:
  for j in [-1,1]:
   for width,off,height,m in [(.24,.14,.014,'Pale'),(.046,.36,.019,'Gold'),(.023,.44,.016,'Iron')]:
    a=(w/2-off)*j
    block(m,(x+a,h+dx*a/w+height-.036,z),(width,.072,d),(dx*width/w,dy))
def foundations(l,r,n,f,y):
 x=(l+r)*.5;z=(n+f)*.5;w=r-l;d=f-n
 block('Wall',(x,y-20,z),(w-.64,38.3,d-.64))
 for j in [-1,1]:
  for k in range(max(1,round(d/4))):
   q=n+(k+.5)*d/max(1,round(d/4))
   pier(x+j*(w/2-.45),y-25,q,1.2,24,0)
  for k in range(max(1,round(w/4))):
   a=l+(k+.5)*w/max(1,round(w/4));pier(a,y-25,z+j*(d/2-.45),1.32,24,0)
 for yy,c,m in [(-1.1,.3,'Pale'),(-1.3,.11,'Gold'),(-2.6,.24,'Dark'),(-8,.65,'Dark')]:block(m,(x,y+yy,z),(w,c,d))
def aisle(x,y,z,i):
 with move((x,y,z)):
  h=[5.05,3.9,3.9,4.15,4.35][i];rise=[4.5,3.7,3.7,3.8,3.7][i]
  for j in [-1,1]:
   block('Wall',(2.91*j,h*.5,0),(.72,h,2.85))
   for zz in [-1.39,1.39]:
    pier(j*2.91,0,zz,.395,h,2)
    spire(j*2.91,h,zz,.33,1.68)
    rod('Gold',(j*2.91,h,zz),(j*2.91,h+.33,zz),.46,8,.34)
    if zz<0:cluster(j*2.92,.02,zz-.39,5,.77)
   for dy,s,m in [(0,.26,'Pale'),(.28,.09,'Gold'),(1.26,.12,'Pale'),(h-.42,.31,'Pale'),(h-.11,.08,'Gold')]:
    block(m,(j*2.9,dy+s/2,0),(.83,s,3.21))
   for zz in [-.8,0,.8]:rod('Gold',(j*2.54,1.25,zz),(j*2.54,h-.4,zz),.05,6)
  arch(0,h,0,2.54,rise,.73,3.1,'Wall',14,2)
  for side in [-1,1]:
   for off in [.11,.33]:tube('Pale',archline(2.54+off,rise+off)+[0,h,side*1.6],.067,7)
   for j in [-1,1]:
    with move((j*2.91,h+.41,side*1.56),Z,-30*j):beam('Gold',(0,0,0),(0,.85,0),.115)
   star((0,h+rise-.255,side*1.72),.535,12,'Gold',.031)
  # sanctuary border exactly at the sheltered footprint
  for zz in [-1.65,1.65]:
   for off,m,w in [(0,'Pale',.12),(.105,'Gold',.043),(.19,'Cold',.025)]:
    block(m,(0,.012,zz-math.copysign(off,zz)),(5.1,.02,w))
  inlay(0,.033,0,1.34,'Silver',12)
  hoop('Cold',(0,.034,0),1.26,.015,Y,48,6)
  for j in [-1,1]:
   block('Pale',(2.52*j,.013,0),(.08,.025,3.3))
   point((j*2.22,1.9,-.93),1.26,3.3,(.43,.73,.89))
def mainwalk():
 node('Street')
 paving(-21,20,-34,-22,0);foundations(-21,20,-34,-22,0)
 for i in range(7):
  x=-20+6.42*i
  pier(x,-2,-37.3,.83,8,1);spire(x,6,-37.3,.68,2.6)
  if i<6:arch(x+3.21,4,-37.3,2.86,3.8,.53,.85,'Wall')
 for i in [-6,0,6]:inlay(i,.032,-28,2.35,'Pale')
 for t in [(-21,-22,-21,-34),(20,-34,20,-22),(-9.9,-22,11.9,-22),(18.1,-22,20,-22)]:rail((t[0],0,t[1]),(t[2],0,t[3]),True)
 node('Footfall')
 paving(-20,-10,-22,-8,0);paving(-20,-10,-8,2,0,4);paving(-20,-10,2,13,4)
 paving(-9,9,-16,5,8)
 for side in [-1,1]:
  for i in range(13):
   z=-19.25+i*1.65;y=max(0,(z+8)*.4)
   if z>1:y=.4*(z+8)
   with move((-15+4*side,y+.02,z),X,-21.801 if z>-8 else 0):
    block('Iron',(0,0,0),(.39,.025,1.55));block('Gold',(0,.017,0),(.06,.012,1.53))
    for j in [-1,1]:rod('Gold',(0,.01,j*.53),(0,.06,j*.53),.087,7)
 for i in range(18):
  z=-8+i*.55555;block('Pale',(-15,i*.22222+.005,z),(8.75,.014,.062),(0,.0248))
 inlay(0,8.033,-5.1,5.83,'Gold',24)
 for r in [6.2,6.45,3.6]:hoop('Iron',(0,8.025,-5.1),r,.044,Y,96,6)
 for i in range(24):
  with move((0,8.018,-5.1),Y,i*15):block('Pale',(0,0,6.78),(.108,.024,.68))
 node('Masonry')
 foundations(-20,-10,-22,-8,0);foundations(-20,-10,2,13,4);foundations(-9,9,-16,5,8)
 block('Wall',(-15,-10,-3),(9.38,22,9.98),(0,4))
 for x in [-20.06,-9.94]:
  rail((x,0,-22),(x,0,-8));rail((x,0,-8),(x,4,2));rail((x,4,2),(x,4,5.84))
 rail((-20.06,4,5.84),(-20.06,4,13));rail((-20.06,4,13),(-10,4,13),True)
 for z in [-16.07,5.07]:
  if z<0:rail((-9,8,z),(9,8,z))
  else:
   rail((-9,8,z),(-4.1,8,z));rail((4.1,8,z),(9,8,z))
 rail((-9.1,8,-16),(-9.1,8,5))
 rail((9.1,8,-16),(9.1,8,-10));rail((9.1,8,-4),(9.1,8,5))
 for a in range(5):
  x=-7.3+a*3.65
  pier(x,-5,-16.37,.55,12.76)
  if a<4:arch(x+1.825,4,-16.39,1.53,2.7,.39,.69,'Pale')
  pennant(x,7.09,-16.88,1.56,5.7,180)
 node('UpperWalk')
 for data in [(-10,5,6,12,4),(5,13,6,12,4,0,4),(13,19,6,12,8),(11,19,-12,6,8),(9,11,-10,-4,8)]:
  paving(*data,border=0)
 for x in [-7,-2,3,8,13,17]:
  y=4+min(4,max(0,.5*(x-5)))
  for z in [6.5,11.5]:pier(x,-20,z,.86,19.22+y)
 foundations(11,19,-12,6,8);foundations(13,19,6,12,8)
 for z in [6.14,11.86]:
  block('Gold',(-2.5,4.014,z),(15,.025,.087))
  block('Gold',(9,6.014,z),(8,.025,.087),(4,0))
 for x in np.arange(5,13,.5):
  block('Pale',(x,4+(x-5)*.5+.007,9),(.06,.017,5.58),(.03,0))
 rail((-10,4,12.1),(5,4,12.1));rail((5,4,12.1),(13,8,12.1));rail((13,8,12.1),(19,8,12.1))
 rail((19.06,8,12),(19.06,8,-12));rail((11,8,-4),(11,8,6))
 rail((11,8,-10),(11,8,-12));rail((5,4,5.91),(11,7,5.91))
 for i,p in enumerate([(-15,0,-21),(-15,0,-10),(-15,4,3.7),(15,8,-2),(-6,8,-6)]):
  node('Refuge'+str(i),p);aisle(0,0,0,i)
