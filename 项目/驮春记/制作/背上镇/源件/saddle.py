from manman import *
legs=[];snow=[];spawns={}
def body():
 node(B+'/Belly',(0,-7,-.9))
 egg((0,-8.58,-1),(14.07,8.24,18.9),Night,72,45)
 egg((0,-11,-1),(12.2,5.83,16.78),Lagoon,48)
 for i in range(44):
  a=2*pi*i/44;w=V(cos(a),0,sin(a));p=V(13.83*w[0],-6.55,-1+18.3*w[2])
  for j in range(9):
   q=p+V(R(-.71,.71),R(-4,2.21),R(-.95,.95));lock(q-w*.5,q+w*R(.28,1.14)+V(0,-R(1.84,3.48),-.87),w,R(.57,1.04),pick([Night,Fur,Lagoon]),7)
 stroke([(0,-6,-18),(.46,-8,-20.1),(.15,-10,-20.35),(-.2,-10.68,-20)],[.71,.68,.45,.25],Night,15)
 for j in range(16):lock((0,-10,-20.2),(R(-.72,.62),R(-12.6,-11.65),R(-21,-20)),-Z,.39,Fur)
 for s in (-1,1):
  for t in (1,-1):
   name=('Fore' if t==1 else 'Hind')+('R' if s==1 else 'L')
   z=9.65*t-.7;x=9.3*s
   q=V(x,-8.21,z);upper=node(B+'/'+name,q)
   egg(q,(4.61,5.54,5.32),Fur,38,29)
   for i in range(97):
    a=R(0,2*pi);u=R(-.77,.27);w=V(cos(a)*cos(u),sin(u),sin(a)*cos(u))
    p=q+w*V(4.54,5.45,5.29)
    lock(p,p+w*.56+V(0,-R(1.53,2.65),-R(.18,1.48)),w,R(.39,.79),pick([Fur,Lagoon,Night]),7,i%6==1)
   # fore and hind flex in opposite directions
   paw=V(x,-17,z+.62*t)
   shank=node(A+'/'+name+'Leg',paw)
   def leg(f):
    a=V(x,-14.7,paw[2]);b=V(x,-12.79+f*1.83,z-t*(2.06-1.28*f));c=V(x,-9.2+5.6*f,z)
    stroke([a,b,c],[2.55,2.97,3.18],Fur,28,20,cap=True,ref=X)
    egg(b,(3.06,2.79,3.18),Fur,24)
    for j in range(21):
     r=2*pi*j/21;w=V(cos(r),0,sin(r));p=b+w*2.81
     lock(p,p+w*.34-Y*(1.7+.31*cos(j)),w,.544,Lagoon,7)
   morph(shank,leg)
   foot=node(shank+'/Palm',paw)
   egg(paw+Y*1.57,(3.2,1.8,3.55),Night,32)
   for j in [-1,0,1]:
    c=paw+V(1.77*j,1.01,2.35-.43*j*j)
    egg(c,(1.19,1.08,1.91),Fur,20)
    egg(c+V(.18*j,-.184,1.35),(.925,.81,.85),Bark,20)
    for a in [-.44,-.13,.23]:stroke([c+V(a+.18*j,.43,1.89),c+V(a+.18*j,.12,2.12),c+V(a*.91+.18*j,-.31,2.18)],.023,Honey,5,7)
   for b,r,c in [(2.47,2.81,Jade),(2.75,2.76,Gold),(2.23,2.92,Bronze)]:tor(paw+Y*b,Y,r,.134,c,39,9,1.05)
   legs.append((shank,upper,paw,q))
 # clumps release outwards
 for j in range(24):
  a=j*2*pi/24;w=V(cos(a),0,sin(a))
  if w[2]>.67:continue
  p=V(w[0]*13.56,-4.12,w[2]*17.92-1)
  name=node(B+'/Rime%02d'%j,p)
  for k in range(7):egg(p+V(R(-1.55,1.55),R(-.72,.24),R(-1.58,1.58)),(R(.71,1.84),R(.48,1.11),R(.74,2.01)),pick([Snow,Flake,Ice]),12)
  snow.append((name,p,w))
def stitch(a,b,r,c):
 a=V(a);b=V(b);w,h,t=basis(b-a)
 for j in range(2):
  tube([a+(b-a)*k+r*.39*(w*cos(q+j*pi)+h*sin(q+j*pi)) for k,q in zip(np.linspace(0,1,32),np.linspace(0,9*pi,32))],r*.63,c if j else Straw,6)
def post(p,h=.91,w=.106):
 p=V(p);beam(p,p+h*Y,w*1.69,w*1.69,Timber)
 for f,r,c in [(.09,1.33,End),(.23,1.08,Bronze),(.86,1.23,Red),(.93,1.23,Gold)]:rod(p+Y*(f*h-.04),p+Y*f*h,r*w,c,10)
 egg(p+Y*h,(w*1.22,w*.83,w*1.22),Brass,12)
def saddle():
 node(D+'/Harness')
 # quilted cushion, lower pad and girders
 egg((0,-3.87,-1),(14.47,3.46,18.7),Felt,64)
 for x in range(-12,13,3):
  a=max(0,abs(x)-8)
  beam((x,-.73,-14.84+a),(x,-.73,13.9-a),.53,.72,Walnut)
 for j in range(-14,14,2):
  w=min(13.12,23+j,22-j)
  beam((-w-.32,-.42,j),(w+.32,-.42,j),.45,.46,Timber)
  for s in [-1,1]:
   beam((s*w,-.63,j),(s*(w-3),-3.44,j),.38,.38,End)
   rod((s*(w+.28),-.42,j),(s*(w+.39),-.42,j),.14,Gold)
 for j in range(96):
  a=j*pi/48;w=V(cos(a),0,sin(a));p=V(w[0]*14.12,-4.46,w[2]*18.45-1)
  for i in range(3):lock(p-w*.25,p+w*1.17+V(R(-.86,.86),-R(1.8,3.24),R(-1.32,.57)),w,.68,pick([Fur,Lagoon,Cloud]))
 def hem(a,k):
  return V(14.27*cos(a),-2.35-3.18*k+.32*cos(a*12)*k,18.28*sin(a)-1)
 grid([[hem(a,k) for a in arc(144)] for k in [0,.3,.68,1]],Felt)
 for f,c in [(.08,Gold),(.16,Red),(.87,Turq),(.97,Gold)]:tube([hem(a,f) for a in arc(147)],.092,c,8,ref=Y)
 for a in arc(48)[:-1]:
  p=hem(a,.55);w=unit(V(cos(a),0,sin(a)));u=cr(Y,w)
  for r,c in [(.82,Gold),(.68,Jade),(.4,Turq)]:
   v=p+w*(.1-r*.093)
   panel([v-r*Y,v+r*u,v+r*Y,v-r*u],c)
  egg(p+w*.13,.18,Gold,9)
 node(D+'/Deck')
 for i in range(72):
  z=-15+(i+.5)*29/72
  w=min(13,23+z,22-z)
  for j in range(4):
   x=-w+(j+.5)*w*.5;plank((x,-.12,z),(w*.5-.012,.235,.4),pick([Elm,Cedar,Timber,Cedar,Honey]),.02)
   for s in [-1,1]:rod((x+s*(w*.25-.134),-.012,z),(x+s*(w*.25-.134),.004,z),.024,Bronze,7)
 # octagon boundary
 for j,(x,z) in enumerate(path):
  a,b=path[j-1];u=V(a,0,b);v=V(x,0,z);L=np.linalg.norm(v-u);ang=degrees(atan2(b-z,x-a))
  if j==7:continue
  beam(u-Y*.17,v-Y*.17,.36,.38,End)
  box((u+v)/2+Y*.63,[L,1.3,.18],ang,'Rail')
  pts=np.linspace(u,v,ceil(L/2.16)+1)
  for i,k in enumerate(pts[:-1]):
   post(k);end=pts[i+1];beam(k+Y*.29,end+Y*.29,.1,.1,Walnut);stitch(k+Y*.71,end+Y*.71,.052,Milk)
 node(D+'/Floor')
 box((0,-.26,-.5),(26,.52,19),name='Walk')
 for s,z in [(-1,-10),(1,9)]:
  for j in range(10):box((0,-.26,z+s*(j+.5)*.5),(25.5-j,.52,.5),name='Walk')
 box((0,-.28,16),(6,.56,4),name='Walk')
 box((0,.4,17.99),(6,1,.14),name='Rail')
 node(D+'/Departure',(0,0,15))
 for i in range(13):
  z=14.16+.309*i
  plank((0,-.105,z),(6.18,.206,.306),pick([Cedar,Elm,Honey]),.022)
  for s in [-1,1]:
   rod((2.61*s,-.01,z),(2.61*s,.008,z),.046,Bronze,10)
 for s in [-1,1]:
  beam((s*2.37,-.51,10),(s*2.37,-.51,18.26),.46,.59,Walnut)
  beam((s*2.37,-.73,17.58),(s*2.37,-2.02,13.68),.39,.43,Timber)
  post((s*2.92,0,18))
 for x in [-1.47,0,1.47]:post((x,0,18),.73)
 beam((-2.94,.29,18),(2.94,.29,18),.105,.117,Walnut)
 for i in range(4):stitch((-2.94+i*1.47,.55,18),(-1.47+i*1.47,.55,18),.055,Milk)
 for strip in range(4):
  if strip<2:
   s=2*strip-1
   pts=spline([(0,-5.47),(s*2.37,-3.14),(s*3.44,-1),(s*3.58,1.45),(s*2.65,3.99),(0,7.22)],69)
  else:pts=spline([(0,-9.24),(0,-5.28)] if strip==2 else [(0,7.06),(0,17.45)],44)
  z=pts[:,1];x=pts[:,0];a=np.arctan2(np.gradient(x),np.gradient(z))
  def seam(d,v):return np.stack([x+d*np.cos(a),x*0+v+strip*.001,z-d*np.sin(a)],axis=-1)
  for m0,m1,c in [(-1.094,1.094,Parch),(-1.083,-.99,Red),(.99,1.083,Red),(-.959,-.923,Milk),(.923,.959,Milk)]:
   grid([seam(m0,.023 if c==Parch else .03),seam(m1,.023 if c==Parch else .03)],c,False,False)
  for side in [-1,1]:
   u=seam(.827*side,.034)
   for j in range(1,len(u)-1,3):rod(u[j],u[j+1],.015,Milk,5)
 for z in [-5.28,7.19]:
  rod((0,.031,z),(0,.042,z),1.487,Red,32)
  rod((0,.043,z),(0,.048,z),1.387,Jade,32)
  tor((0,.052,z),Y,1.251,.028,Gold,56)
  for i in range(5):
   a=i*2*pi/5;q=V(.59*cos(a),.054,z+.59*sin(a))
   egg(q,(.495,.017,.333),Milk,14,6,(V(cos(a),0,sin(a)),Y,V(-sin(a),0,cos(a))))
  egg((0,.073,z),(.31,.021,.31),Gold,16,6)
 for x in np.arange(1.6,7,.42):
  for s in [-1,1]:plank((s*x,.005,-4),(.408,.012,1.53),Parch,.01)
 for j in range(16):plank((-3-j*.27,.013,3.25+j*.28),(1.65,.018,.27),Honey,.006)
