from capital import *
def cloth(rows,mat='Robe',pleats=17,factor=.069,res=96,trim=0):
 # horizontal sections ordered from hem to summit
 t=np.linspace(0,tau,res+1)
 pts=[]
 for i,(y,rx,rz,cz) in enumerate(rows):
  a=1+factor*(np.cos(pleats*t+i*.31)+.52*np.sin((pleats-5)*t+i*.27)+.33*np.sin((pleats+7)*t-i*.58))
  pts.append(np.stack([rx*np.cos(t)*a,y+.03*rx*np.sin(t*7+i*.12),cz-rz*np.sin(t)*a],1))
 v=P(pts);grid(mat,v)
 if trim>0:
  tube('Mask',v[0],trim,6)
  for j in np.arange(0,res,res//8):tube('Mask',v[:,j],trim*.47,5)
 return v
def face():
 # full-relief death mask in one continuous sculpted surface
 ring=P([[-4.86,.46,1.08,-1.81],[-4.35,1.66,2.7,-1.31],[-3.45,2.35,3.11,-1.07],[-2.8,2.68,3.24,-1],[-2.14,3.08,3.38,-1.02],[-1.41,3.46,3.51,-.87],[-.66,3.74,3.53,-.73],[0,3.84,3.62,-.67],[1.45,3.92,3.75,-.56],[3.1,3.76,3.04,-.44],[4.34,2.62,2.84,-.31],[4.81,.08,.56,0]])
 t,y=np.meshgrid(np.linspace(-pi,pi,111),np.linspace(-4.86,4.81,65))
 rx,rz,z0=[np.interp(y,ring[:,0],q) for q in ring.T[1:]]
 x=np.sin(t)*rx;z=-np.cos(t)*rz+z0
 def bulge(cx,cy,w,h,dep):return dep*np.exp(-((abs(x)-cx)/w)**2-((y-cy)/h)**2)
 z-=np.maximum(np.cos(t),0)*(bulge(0,-.62,.44,1.92,.88)+bulge(0,-1.28,.62,.52,.87)+bulge(1.64,.35+.19*abs(x),1.3,.385,.64)-bulge(1.56,-.24,1.15,.57,.57)+bulge(2.18,-1.24,.88,.62,.36)+bulge(0,-2.38,1.17,.22,.29)+bulge(0,-2.74,.98,.2,.21)+bulge(0,-3.75,1.15,.57,.28))
 grid('Mask',np.stack([x,y,z],2),flip=True)
 for j in [-1,1]:
  with move((1.42*j,-.21,-3.875),Y,-18*j):
   with move(axis=Z,d=11*j):
    orb('Shade',(0,0,0),(1.09,.42,.33),22,10)
    tube('Window',[(-.87,-.1,-.23),(-.6,.05,-.33),(0,.096,-.355),(.59,.05,-.33),(.87,-.1,-.23)],.047,6)
    orb('Glow',(0,.035,-.358),(.093,.085,.061),9,5)
    tube('Gold',[(-1,-.05,-.22),(-.7,-.38,-.25),(.18,-.47,-.32),(1,-.12,-.16)],.09,7)
   tube('Gold',[(.27*j,-.43,-.34),(.51*j,-1.06,-.37),(.51*j,-2.31,-.178),(.32*j,-3.14,.12)],.071,6)
  hoop('Gold',(3.69*j,-1.92,-.81),.69,.137,Z,24,7,1.55)
  for i in range(3):
   rod('Gold',(3.7*j+.31*i,-2.9,-.87),(3.71*j+.31*i,-4.61-.44*i,-.77),.094,7,.032)
 tube('Shade',[(-1.02,-2.67,-4.16),(-.51,-2.55,-4.35),(0,-2.63,-4.39),(.51,-2.55,-4.35),(1.02,-2.67,-4.16)],.068,6)
 # ancient pointed hood, bridge across brow, fall of long brocade at cheeks
 hood=cloth([(-6.2,5.58,4.15,2.28),(-3,5.4,4.21,1.62),(.8,5.06,4.38,.71),(2.9,4.52,5.24,-.19),(4.8,3.24,4.6,-.01),(5.57,2.07,2.77,0),(5.91,.18,.1,0)],res=112)
 for s in [-1,1]:
  v,t=np.meshgrid(np.linspace(0,1,20),np.linspace(0,1,64),indexing='ij')
  x=s*(4.44*np.sin(t*1.68)+v*(1.45+t*.88))
  y=3.67-12.5*t**2.34+v*(1.13-2*t)+.26*np.sin(v*27+t*5)
  z=-5.26+3.15*t+v*7-.28*np.sin(v*10*pi+t*4)*t-.92*np.sin(t*3.14)
  p=np.stack([x,y,z],2)
  for flip in [False,True]:grid('Robe',p,flip=flip)
  for i in [0,1,4]:tube('Gold',p[i],.077 if i!=1 else .118,6)
  for i in range(0,60,5):orb('Mask',p[1,i],.117,8,5)
  for k in range(6):
   b=p[k*2,-1]
   tube('Robe',[b,b+Y*-rnd(1,2),b+Y*-rnd(3,6)+Z*.57],[.51,.36,.012],6)
 star((0,2.27,-5.06),.91,12,'Gold',.064,2)
 for i in range(24):
  with move((0,.61,2.18),Z,i*15):
   rod('Mask',(0,6.86,0),(0,10.72 if i%3==0 else 9.31,0),.158,7,.014)
   hoop('Gold',(0,7.24,0),.63,.065,Z,14,5)
 for r in [6.42,6.66,7.92,8.27]:hoop('Mask',(0,.61,2.18),r,.143,Z,72)
def joint(alpha,side):
 h=28.5-14*alpha;z=7.25+5.55*alpha if side==1 else -5
 angle=math.acos(min(1,hypot(h,z)/30.5))/D
 return angle-atan2(z,h)/D,-2*angle
def titan():
 node('Bearer',(47,12.35,24),(0,61,0))
 cloth([(-9.34,10.14,8.58,2),(-7.8,9.92,8.36,2.5),(-2,8.7,6.76,.75),(6,8.12,5.94,0),(15,10.4,6.87,-.46),(19,12.15,7.15,-.68),(22,12.55,7.26,-.87),(24.13,7.57,6.79,-1.27)],trim=.133)
 for j in [-1,1]:
  for i in range(4):
   pts=[P([j*(7.7-.62*i),24,-3.1]),P([j*(8-.65*i),19,-6.7]),P([j*(6.15-.8*i),13,-6.62]),P([j*(4.55-.57*i),4,-5.74]),P([j*(6.15-.74*i),-2.5,-5.52]),P([j*(8.53-.91*i),-11.2+i*.33,-5.8])]
   tube('Robe',pts,[1.37,1.6,1.25,1,.87,.21],10)
   tube('Mask',P(pts)-Z*.96,.082,6)
  # elbow, sleeve flare, forearm and fingers hooked over yoke
  p=P([9.64*j,19.37,-1.1]);e=P([13.8*j,10.4,-6.86]);w=P([11.42*j,23.3,-9.08])
  tube('Robe',[p,(p+e)*.5+Y,e],[4.7,4.45,3.1],20)
  orb('Robe',e,(3.28,3.64,3.55))
  rod('Mask',e,w,2.37,16,1.58)
  for i in range(6):
   mid=e+(w-e)*(.22+.075*i);hoop('Mask' if i%2==0 else 'Robe',mid,2.8-.12*i,.48,w-e,24,7)
  for k in range(8):
   t=k*pi/4
   v=X*cos(t)+Z*sin(t)
   tube('Robe',[e+v*2.56+Y*4,e+v*3.46-Y*2,e+v*3.67-Y*rnd(7,14)],[.82,.91,.041],8)
  orb('Mask',w+Y*.85,(2.02,2.76,1.52),18)
  for i in range(4):
   a=w+X*((i-1.5)*.91)+Y*1.14
   b=a+P([.12*j,3.42-.23*abs(i-1.3),-.68]);c=b+P([.06*j,.82,1.53])
   tube('Mask',[a,b,c,c+P([-.12*j,-.25,1.14])],[.61,.53,.51,.335],11)
   orb('Mask',b,.546,10,6)
  tube('Mask',[w+X*(-j*1.25),w+P([-2.23*j,1.61,.3]),w+P([-2.58*j,2.12,1.38])],[.83,.66,.391],12)
  chain((8*j,20,-7.38),(2.84*j,9.1,-7.12),1.42,.41,'Mask',10)
 for j in range(4):
  u=np.linspace(-1,1,23)
  tube('Mask',np.stack([u*(6.72+.31*j),9-1.21*j+4.1*u*u,-7.25-1.12*np.cos(u*1.47)],1),.137,6)
 star((0,6.85,-8.48),1.81,12,'Gold',.13,1)
 # chest-supported raft
 for h,w,m in [(24.22,1.3,'Dark'),(25.1,.41,'Mask'),(26.11,1.74,'Wall'),(27.1,.34,'Mask')]:block(m,(0,h,3.3),(34+(.32 if m=='Mask' else 0),w,23))
 for i in range(-8,9):
  x=i*1.95
  for j in [-1,1]:pier(x,24.14,3.3+j*11.6,.32,2.95,0)
  if i<8:arch(x+.974,25.73,-8.39,.784,.91,.15,.32,'Pale',4,0)
 for i in range(22):
  x=rnd(-14.91,14.91);z=rnd(-5,12);w=rnd(.82,2.53)
  needle(x,27.1,z,w,rnd(4,12)+max(0,8-abs(x)),1 if i%4==0 else 0)
 node('Bearer/Head',(0,19.7,-11.12))
 with move(axis=X,d=-11):face()
 point((-2,1,-8.72),3.7,14.2,(1,.71,.44))
 point((4,5,-5.62),1.13,13.6,(.53,.65,.97))
 for s in [-1,1]:
  name='Bearer/'+('Vow' if s>0 else 'Stay')
  a,b=joint(0,s)
  node(name,(s*5,-5,0),(a,0,0))
  cloth([(-15.63,4.33,4.41,0),(-14,4.65,4.34,0),(-7,4.45,4.11,.51),(0,4.16,4.21,0)],trim=.123)
  orb('Robe',(0,-15.25,0),(4.31,4.54,4.68),26)
  node(name+'/Shin',(0,-15.25,0),(b,0,0))
  cloth([(-15.61,3.24,3.33,.32),(-12.21,3.23,3.5,0),(-3.14,3.86,3.95,0),(0,4.06,4.02,0)],trim=.09)
  hoop('Gold',(0,-4.82,0),3.93,.15,Y)
  orb('Dark',(0,-15.18,-1.52),(3.67,2.19,5.29))
def procession():
 # eleven more, scaled to distance, stations in pairs along the march
 for i,(x,z,s) in enumerate([(-69,69,.82),(-105,37,.73),(-101,-17,.83),(-81,-66,.75),(-43,-106,.72),(25,-111,.8),(72,-79,.72),(101,-28,.68),(111,19,.84),(87,82,.74),(48,112,.75)]):
  node('Pall%02d'%(i+2),(x,-34,z),(0,atan2(x,z)/D,0))
  with move(m=np.eye(3)*s):
   turn('Robe',(0,0,0),[(0,10),(25,7),(43,8),(54,13),(59,7)],24,flutes=7,amp=.106)
   with move((0,53,-10),X,-21):
    orb('Robe',(0,0,0),(5.62,6.41,5.8),14,9)
    orb('Mask',(0,-1.53,-3.37),(3.62,4.63,3.11),12,9)
    hoop('Mask',(0,0,1.47),7.89,.39,Z,26,5)
    for j in range(9):
     with move(axis=Z,d=-90+j*22.5):rod('Gold',(0,7.1,1.47),(0,9.63,1.47),.29,5,.02)
   block('Dark',(0,60,2),(32,3,20))
   for j in [-1,1]:tube('Robe',[(9*j,51,-1),(14*j,43,-8),(12*j,61,-9)],[4,3,2.43],10)
   for j in range(7):needle(rnd(-13,13),61,rnd(-5,10),rnd(1.2,2.5),rnd(5,19),0)
if __name__=='__main__':
 mainwalk();tower();machines();basilica();horizon();titan();procession();export()
