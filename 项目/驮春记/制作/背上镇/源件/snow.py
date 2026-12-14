from town import *
def drifts():
 node(D+'/Frost')
 for j in range(34):
  s=(-1)**j;z=R(-13.56,12.36);w=min(12.04,21.5+z,20.28-z)
  if s==-1 and z< 1 and z> -6.9 or s==1 and -6<z<.1:continue
  x=s*R(6,w)
  if s<0 and z<-7.1 and x>-8.71:continue
  r=min(R(1.55,3.84),w-abs(x)+.48,abs(x)-4.7)
  a=arc(32);offset=j*.48
  rough=1+np.sin(3*a+offset)*.23+np.sin(7*a+offset)*.146
  def level(t,h):
   return np.stack([x+t*r*rough*np.cos(a),h+.026*np.cos(4*a),z+.85*t*rough*r*np.sin(a)],axis=-1)
  grid([level(1,-.05),level(.97,.037),level(.84,.096),level(.57,.121),level(.01,.159)],Snow,True)
 for j in range(12):
  x,z=path[j-1];u,v=path[j]
  for a in np.arange(.17,.93,.21):
   p=V(x+(u-x)*a,.349,z+(v-z)*a)
   if j==7:continue
   egg(p,(.128+abs(u-x)*.034,.112,.133+abs(v-z)*.034),Snow,10)
   stroke([p,p-Y*.145,p-Y*R(.218,.47)],[.069,.052,.004],Ice,7,6)
 for q in [(4,2),(7,6),(6,10),(-5.55,5.8),(-7,-7.5),(-4,0)]:
  x,z=q;egg((x,.017,z),(.53,.077,.68),Ice,11)
 # mantle across the two ear crowns
 for i in [-1,1]:
  name=node(H+('/EarL' if i==-1 else '/EarR')+'/Mantle',(7.6*i,5.46,16.02))
  for j in range(17):
   a=R(-1.86,1.83);p=V(7.69*i+a,5.71-a*a*.22,16.04)
   egg(p,(.67,R(.26,.61),.71),Snow,12)
  snow.append((name,V(nodes[name]['pos'])-V(nodes[name.rsplit('/',1)[0]]['pos']),X*i))
def peak(p,w,h,col,icecap=True):
 s=R(-.32,.32);a=arc(17);r=1+np.sin(3*a+2*s)*.133+.131*np.cos(7*a+s)
 def row(t):
  b=w*(1-t)**.69*(1+.092*sin(t*15+s))
  return V(p)+np.column_stack([s*w*t+b*r*np.cos(a),h*t+h*r*.075*np.sin(4*a+.85*t)*(1-t)**.5,b*r*np.sin(a)])
 grid([row(t) for t in [0,.21,.53,.77,.918,.998]],col,True)
 if icecap:grid([row(t)+Y*.41 for t in [.72,.86,.95,.999]],Glacier,True)
def pine(p,h,c):
 for i in range(3):
  a=p+Y*h*(.12+i*.185);r=h*(.29-.047*i);rod(a,a+Y*h*.54,[r,.021],c,7)
  if c!=Pine:rod(a+Y*.081*h,a+Y*.546*h,[r*.91,.013],Snow,7)
def horizon():
 node(F+'/Range')
 for layer in range(2):
  for j in range(34):
   a=2*pi*(j+.3*layer)/34;d=R(98,121)+layer*36
   peak((sin(a)*d,-22,cos(a)*d),R(16,32),R(31,61)+layer*12,Far if layer else pick([Hill,Rock,Hill]),True)
 egg((0,-21.1,0),(185,4.14,185),Ice,64,25)
 for k,(x,z,y) in enumerate([(-37,64,-4.59),(1,79,-3.47),(42,73,1.86)],1):
  p=V(x,y,z);n=node(F+'/Valley'+str(k),p)
  peak(p-Y*(24+y),17,y+24,Hill,False)
  for i in range(9):
   a=i*2.42;peak(p+V(17*cos(a),-24-y,12*sin(a)+8),R(6,13),R(15,22)+y,Rock)
  egg(p-Y*2,(19,3.1,15),Glacier,25)
  for i in range(24):
   a=R(-pi,pi);q=p+V(14*cos(a),-.49,11*sin(a));pine(q,R(2.7,6.1),Indigo)
  if k==1:
   stroke([p+V(-3,.4,7),p+V(1,1.27,1),p+V(-2,.85,-7),p+V(0,-2,-14),p+V(-.4,-18,-15)],1.88,Stream,12,30,ratio=.32,ref=X)
   for i in [-1,1]:stroke([p+V(-10,0,2*i),p+V(0,4,2*i),p+V(10,0,2*i)],.46,Red,9,21)
   for i in range(17):beam(p+V(i-8,3-(i-8)**2*.046,-2),p+V(i-8,3-(i-8)**2*.046,2),1,.36,Timber,0)
  elif k==2:
   for i in [-1,0,1]:
    q=p+V(6*i,0,6*i*i);rod(q,q+Y*10,[.48,.22],Red,9)
    kite(q+V(0,11,0),3.97,Turq if i==0 else Poppy)
  else:
   for axis in [Z,X+Y,Y+Z]:tor(p+Y*6,axis,6,.38,Gold,36)
   for j in range(5):egg(p+Y*6+V(cos(j*1.26),sin(j*1.26),0)*3.5,.64,Glow)
  node(n+'/Spring',p)
  egg(p-Y*1.09,(19.05,2.83,15.03),Field,26)
  for j in range(22):
   a=j*2.4;q=p+V(14.44*cos(a),-.22,10.8*sin(a))
   rod(q,q+Y*3.85,.25,Walnut,8)
   for i in range(3):egg(q+V(R(-1.53,1.53),3.8+R(-.67,.92),R(-1.4,1.4)),(2.79,1.87,2.13),pick([Pink,Petal,Coral,Grass,Leaf]),10)
 for j in range(87):
  a=R(0,2*pi);d=R(42,68)
  if cos(a)>.07:continue
  p=V(sin(a)*d,-18,cos(a)*d);h=R(4,16);peak(p,10,h,Hill,False);pine(p+Y*(h-1),R(5,13),Pine)
 node(F+'/Meadow',(0,-17,0))
 egg((0,-20.36,0),(89,3.5,101),Grass,72,39)
 for j in range(168):
  a=R(-pi,pi);r=R(22,48);p=V(r*sin(a),-17.19,r*cos(a))
  if abs(p[0])<17 and p[2]>0:continue
  for i in range(4):
   egg(p+V(R(-1.8,1.8),.12,R(-1.8,1.8)),(.74,.65,.91),pick([Leaf,Field,Coral,Pink]),8)
 node(F+'/Drifts')
 for j in range(15):
  a=j*pi/7.5;d=R(82,103);p=V(d*sin(a),R(24,42),d*cos(a))
  for i in range(6):
   egg(p+V(R(-9,9),R(-1.4,1.4),R(-7,7)),(R(5,12),R(1.36,3.97),6.1),Glacier,13)
