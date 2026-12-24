"""The Sword Terrace | authored offline in metres, +Z north. Output is ordinary textured OBJ."""
from math import sin,cos,pi,sqrt,atan2,exp,hypot,tau
from pathlib import Path
import sys,random
out=Path(sys.argv[1]); gray='--study' in sys.argv
random.seed(131)
rng=random.uniform
def add(a,b):return (a[0]+b[0],a[1]+b[1],a[2]+b[2])
def sub(a,b):return (a[0]-b[0],a[1]-b[1],a[2]-b[2])
def mul(a,k):return (a[0]*k,a[1]*k,a[2]*k)
def unit(a):return mul(a,1/max(1e-9,sqrt(dot(a,a))))
def dot(a,b):return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def spin(pt,a):
 x,y,z=pt;return (x*cos(a)+z*sin(a),y,z*cos(a)-x*sin(a))
def pt(x,y,z,a=0,r=0):return (x+r*sin(a),y,z+r*cos(a))
up=(0,1,0);front=(0,0,-1)
class Part:
 def __init__(self,name):
  self.name=name;self.verts={};self.uv={};self.faces=[];self.d=0
 def face(self,V,c,aim=None,shade=None,uv=None):
  if aim:
   normal=unit(cross(sub(V[1],V[0]),sub(V[2],V[0])))
   if dot(normal,aim)<0:
    V=V[::-1];normal=mul(normal,-1)
    if uv:uv=uv[::-1]
  else:normal=unit(cross(sub(V[1],V[0]),sub(V[2],V[0])))
  if dot(normal,normal)<.001:self.d+=1;return
  if uv==None:
   s=shade if shade!=None else max(0,min(7,round(3+3.45*dot(normal,(-.65,.7,.32))+rng(-.66,.66))))
   u=(c%16)*64;v=(c//16)*512+64*s;uv=[((u+x)/1024,1-(v+y)/1024) for x,y in [(10,56),(55,55),(54,10),(9,9)]]
   if len(V)>4:uv=[((u+32+22*sin(i*tau/len(V)))/1024,1-(v+32+22*cos(i*tau/len(V)))/1024) for i in range(len(V))]
  idx=[]
  for P,Q in zip(V,uv):
   n=self.verts.setdefault(P,len(self.verts)+1);t=self.uv.setdefault(Q,len(self.uv)+1);idx.append((n,t))
  for i in range(1,len(idx)-1):
   self.faces.append((idx[0],idx[i],idx[i+1]))
 def save(self):
  P=out/(self.name+'.obj')
  with P.open('w') as f:
   f.write('o '+self.name+'\n')
   for x,y,z in self.verts:f.write('v %.6f %.6f %.6f\n'%(-x,y,z))
   for u,v in self.uv:f.write('vt %.7f %.7f\n'%(u,v))
   f.write('s off\n')
   for F in self.faces:f.write('f '+' '.join('%d/%d'%t for t in F[::-1])+'\n')
  print(self.name,len(self.verts),'positions',len(self.faces),'tris',self.d,'omitted')
def start(name):
 global M;M=Part(name)
def beam(a,b,r,c,end=None,n=6,k=None):
 axis=unit(sub(b,a));basis=unit(cross(axis,(0,0,-1) if abs(axis[2])<.8 else up));side=cross(axis,basis)
 R=[add(mul(basis,cos(tau*i/n+pi/n)),mul(side,sin(tau*i/n+pi/n))) for i in range(n)]
 A=[add(a,mul(h,r)) for h in R];B=[add(b,mul(h,end if end!=None else r)) for h in R]
 for i in range(n):M.face([A[i-1],A[i],B[i],B[i-1]],c,R[i],k)
 M.face(A,c,mul(axis,-1),k);M.face(B,c,axis,k)
def box(x,y,z,w,h,d,c,a=0,k=None,top=1):
 C=(x,y,z)
 def vert(j,i):return add(C,spin(((1 if i in [1,2] else -1)*w/2*(top if j else 1),(j-.5)*h,(1 if i>1 else -1)*d/2*(top if j else 1)),a))
 A,B=[[vert(j,i) for i in range(4)] for j in [0,1]]
 M.face(A,c,(0,-1,0),k);M.face(B,c,up,k)
 for i in range(4):M.face([A[i-1],A[i],B[i],B[i-1]],c,sub(add(A[i],A[i-1]),mul(C,2)),k)
def cylinder(x,y,z,profile,n,c,a=0,k=None):
 rings=[[pt(x,dy+y,z,j*tau/n+a,r) for j in range(n)] for dy,r in profile]
 for j,(A,B) in enumerate(zip(rings,rings[1:])):
  for i in range(n):M.face([A[i-1],A[i],B[i],B[i-1]],c[j] if isinstance(c,list) else c,None,k)
 M.face(rings[-1],c[-1] if isinstance(c,list) else c,up,k)
def drape(a,b,sag,r,c,count=14):
 P=[add(add(mul(a,1-t/count),mul(b,t/count)),(0,-sag*sin(pi*t/count),0)) for t in range(count+1)]
 for j in range(count):beam(P[j],P[j+1],r,c,n=4)
def disc():
 start('DuelStone')
 uv=lambda a,r:(.5+sin(a)*r/16.52,.5+cos(a)*r/16.52)
 for i in range(160):
  a,b=i*tau/160,(i+1)*tau/160
  M.face([(0,0,0),pt(0,0,0,a,8.24),pt(0,0,0,b,8.24)],0,up,uv=[(.5,.5),uv(a,8.24),uv(b,8.24)])
 M.save()
 start('Mists')
 for i in range(128):
  a,b=tau*i/128-pi,tau*(i+1)/128-pi
  M.face([pt(0,-24,0,a,65),pt(0,-24,0,b,65),pt(0,45,0,b,65),pt(0,45,0,a,65)],0,(-sin(a),0,-cos(a)),uv=[(i/128,0),((i+1)/128,0),((i+1)/128,1),(i/128,1)])
 M.face([pt(0,-24,0,i*tau/128,65) for i in range(128)],0,up,uv=[(.5,.01)]*128)
 M.save()
 start("Annulus")
 cylinder(0,0,0,[(-4,7.88),(-.94,7.94),(-.9,8.28),(-.67,8.28),(-.64,8.17),(-.3,8.18),(-.26,8.32),(-.12,8.32),(-.096,8.22),(-.014,8.24)],160,[0,8,1,8,4,1,2,8,0])
 if not gray:
  for j in range(80):
   a=j*tau/80;x,_,z=pt(0,0,0,a,8.222)
   box(x,-.465,z,.58,.29,.095,1,a)
   if j%2==0:beam(pt(0,-.46,0,a,8.26),pt(0,-.46,0,a,8.32),.065,8,n=6)
 for r,y,sz,col in [(8.66,-.73,.68,2),(9.385,-1.04,.8,1),(10.3,-1.22,1,0),(11.6,-1.42,1.7,1),(13.46,-1.52,2.1,0)]:
  n=64
  for j in range(n):
   a=j*tau/n;u=a+.001;v=a+tau/n-.001
   if (j>59 or j<6) and r>=10:continue
   P=[pt(0,y,0,u,r-sz*.5),pt(0,y,0,u,r+sz*.5),pt(0,y,0,v,r+sz*.5),pt(0,y,0,v,r-sz*.5)]
   M.face(P,col,up,int(rng(3,6)))
   for i in range(4):M.face([P[i-1],P[i],add(P[i],(0,-.52,0)),add(P[i-1],(0,-.52,0))],0,sub(add(P[i-1],P[i]),mul(pt(0,y,0,(u+v)*.5,r),2)),1)
  if not gray and r>9:
   for j in range(48):
    a=j*tau/48
    if abs(sin(a))<.6 and cos(a)>0:continue
    x,_,z=pt(0,y,0,a,r)
    if r==10.3:box(x,y+.045,z,.32,.15,1.26,8,a)
    elif r==13.46 and j%3==0:
     box(x,y+.35,z,1.28,.8,1.16,1,a);box(x,y+.76,z,1.38,.16,1.22,2,a)
 M.save()
def study():
 start('Study')
 for x,z,w,h,d in [(4,18,9,5,6),(4,18,3,10,3),(-11,16,1,7,1),(-9,16,10,.5,1),(17,4,6,9,9),(-3,-18,12,5,4),(-19,-6,7,7,6)]:
  box(x,h/2-1+(5 if h==.5 else 0),z,w,h,d,3)
 for j in range(12):box(2,-.72+.095*j,9+j*.42,8,.21,.55,3)
 M.save()
disc()
if gray:study();sys.exit()

def roof(x,y,z,w,d,lift,col=11,band=8):
 if band==14:
  for side in [-1,1]:
   P=lambda i,t:(x+w*.5*i*(1-.21*t),y+lift*(t+.42*abs(i)**4*(1-.9*t)),z+side*d*.5*(1-t))
   for k in range(6):
    i=k/3-1;j=(k+1)/3-1
    A,B=P(i,0),P(j,0)
    M.face([A,B,P(j,1),P(i,1)],col,up,4)
    M.face([A,B,add(B,(0,-.18,0)),add(A,(0,-.18,0))],band,(0,0,side),5)
   A,B,C=P(-1,0),P(1,0),P(1,1)
   M.face([A,B,C,P(-1,1)],0,(0,-1,0))
  return
 # bowed ridge and raking upturns, with copper drip edge
 def sample(i,t,side):
  u=i/10.;return (x+w*.5*u*(1-.2*t),y+lift*(t**1.48+.37*abs(u)**4*(1-.76*t)),z+d*.5*side*(1-t))
 for side in [-1,1]:
  for i in range(-10,10):
   for j in range(4):
    t=j*.25;u=t+.25
    A,B,C,D=sample(i,t,side),sample(i+1,t,side),sample(i+1,u,side),sample(i,u,side)
    M.face([A,B,C,D],col,up,5-j//2)
    if j==0:
     for h,v,c in [(0,-.12,4),(-.12,-.17,band),(-.17,-.29,0)]:
      M.face([add(A,(0,h,0)),add(B,(0,h,0)),add(B,(0,v,0)),add(A,(0,v,0))],c,(0,0,side),4)
    if i in [-10,9]:
     S,T=(A,D) if i<0 else (B,C)
     M.face([S,T,(T[0],y-.27,T[2]),(S[0],y-.27,S[2])],0,(i,0,0))
    if i%2==0 or i==9:beam(A,D,.041,2,n=4,k=4)
  for i in [-1,1]:
   P=sample(i*10,0,side)
   beam(add(P,(-i*.45,-.15,0)),add(P,(i*.38,.33,0)),.12,4,.05,5)
   beam(add(P,(i*.28,.2,0)),add(P,(i*.4,.38,0)),.068,band,.025,5)
 box(x,y+lift,z,w*.84,.19,.23,4);box(x,y+lift+.1,z,w*.84,.04,.23,band)
 box(x,y-.22,z,w*.84,.29,d*.87,4)
 for i in [-1,1]:
  box(x+i*w*.413,y+lift+.17,z,.13,.43,.24,8)
def lantern(x,y,z,scale=1):
 cylinder(x,y,z,[(h*scale,r*scale) for h,r in [(-.46,.08),(-.36,.19),(-.31,.24),(.23,.23),(.27,.31),(.36,.12),(.43,.08)]],8,[8,4,20,4,1,8],k=4)
 for i in range(6):
  a=i*tau/6;box(x+.213*scale*sin(a),y-.04*scale,z+.213*scale*cos(a),.03*scale,.54*scale,.035*scale,4,a,k=3)
def arch(x,y,z,r1,r2,c,n=15):
 for i in range(n):
  a=pi*i/n+.003;b=pi*(i+1)/n-.003
  def P(t,r,d=0):return (x+cos(t)*r,y+sin(t)*r,z+d)
  A,B,C,D=P(a,r1),P(b,r1),P(b,r2),P(a,r2)
  M.face([A,B,C,D],c,front,int(rng(3,7)))
  M.face([A,B,P(b,r1,.48),P(a,r1,.48)],17,(-cos(a),-sin(a),0),6)
  M.face([A,D,P(a,r2,.34),P(a,r1,.34)],4)
  M.face([B,C,P(b,r2,.34),P(b,r1,.34)],4,None,3)
def foundry():
 start('Foundry')
 x=4.68;z=15.6
 # pier and wide stair
 box(3,-2.52,18,16,5.68,8.4,0)
 for j in range(9):
  for h in range(3):
   U=-4.04+j*1.74+.13*h
   box(U,.087-.46*h,13.79,1.677,.428,.35,1,k=3 if h else 4)
 for i in range(14):
  u=(i/13);w=7.15-u*1.15;X=2.75+u*1.31;Z=9.22+.345*i;Y=-1.21+.116*i
  box(X,Y-.22,Z,w,.44,.39,2,k=int(rng(3,5)))
  box(X,Y-.035,Z-.2,w,.064,.04,24 if i%5==3 else 3,k=4)
  for s in [-1,1]:
   box(X+s*(w/2+.2),Y-.26,Z,.52,.81,.39,1)
   if i%4==0:box(X+s*(w/2+.2),Y+.15,Z,.53,.05,.4,8)
 for s in [-1,1]:
  beam((2.75+s*3.76,-1.02,9.05),(4.06+s*3.18,.62,13.88),.098,8,n=6)
 for j in range(3):box(x,(.43+.15*j),17,10-j*.56,.18,6.37-j*.39,1 if j!=1 else 24)
 box(x,2.65,z+2.05,7.9,3.86,3.95,0)
 for s in [-1,1]:
  for i in range(7):
   for j in range(2):
    box(x+s*(2.61+j*.92),1.03+i*.54,z-.07,.9,.515,.55,1 if i!=1 else 17,k=int(rng(2,5)))
  X=x+3.61*s
  box(X,2.71,z-.38,.57,3.78,.76,5)
  for delta in [-.235,.235]:box(X+delta,2.61,z-.78,.064,3.47,.055,24)
  for h in [.99,1.29,3.75,4.19]:box(X,h,z-.4,.81,.12,.87,8)
  for h in [1.4,2.87,3.65]:
   beam((X,h,z-.79),(X,h,z-.91),.108,8,n=8)
  # arch jamb
  box(x+s*1.77,1.45,z-.53,.62,1.32,.7,1,k=4)
  box(x+s*1.49,1.45,z-.88,.11,1.35,.08,8)
  box(x+s*1.38,1.47,z-.85,.13,1.42,.26,17)
  for j in [1.,1.52,2.04]:box(x+s*1.78,j,z-.59,.76,.095,.75,24)
  # tall cheek vents
  for j in range(7):
   box(x+s*2.64,1.67+j*.287,z-.399,.616,.1,.09,18 if j%2 else 19,k=2)
   box(x+s*2.64,1.72+j*.287,z-.412,.74,.088,.1,4)
 arch(x,2.09,z-.91,1.43,2.11,1)
 arch(x,2.09,z-.966,1.424,1.52,8);arch(x,2.09,z-.766,1.289,1.42,17)
 for j in range(15):
  a=pi*(j+.5)/15;u=x+cos(a)*1.88;v=2.09+sin(a)*1.88
  beam((u,v,z-.925),(u,v,z-1.015),.074,8,n=6)
 # keystone and blade mark
 for i,c in enumerate([8,4,9]):
  s=[.52,.435,.26][i];Y=3.97
  M.face([(x-s,Y,z-1.04-i*.02),(x,Y+s,z-1.04-i*.02),(x+s,Y,z-1.04-i*.02),(x,Y-s,z-1.04-i*.02)],c,front,5)
 for k in [-1,1]:
  box(x+k*.885,1.46,z-.67,.058,1.45,.078,17);box(x+k*.885,2.21,z-.67,.114,.1,.12,8)
 for j in range(9):
  u=x+(j-4)*.294
  beam((u,.82,z-.76),(u,1.22+.18*cos(j*2),z-.8),.054,4,.038,5)
 box(x,1,z-.78,2.8,.08,.082,4);box(x,.865,z-.52,3.5,.12,1.1,18)
 box(x,.76,z-.83,4.12,.18,.85,17)
 for j in range(36):
  box(x+rng(-1.29,1.29),rng(.96,1.11),z-rng(.35,.72),rng(.05,.28),rng(.1,.24),.19,random.choice([17,18,19,20,4]),rng(0,pi),4)
 # bellows chambers, flared, braced chimney
 box(x,4.41,z+1.4,8.53,.32,5.3,4);box(x,4.54,z+1.4,8.57,.085,5.36,24)
 roof(x,4.77,z+1.55,9.52,6.4,1.28)
 cylinder(x,5.29,z+1.62,[(0,2.9),(.66,2.55),(1.14,1.72),(3.39,1.46),(3.6,1.85),(4.44,1.77),(4.74,1.96),(4.92,1.96),(5.25,1.63)],12,[4,1,1,8,4,1,8,0],pi/12)
 for y,r in [(6.45,1.8),(7.23,1.74),(8.53,1.59),(9.26,1.8),(10.63,1.8)]:
  cylinder(x,y,z+1.62,[(0,r),(.12,r)],12,24,pi/12)
 for i in range(12):
  a=tau*i/12
  for h,w,d,c in [(9.34,.51,1.77,18),(10.8,.22,1.59,8)]:
   box(*pt(x,h,z+1.62,a,d),w,.44,.09,c,a,4)
  beam(pt(x,6.3,z+1.62,a,1.76),pt(x,8.74,z+1.62,a,1.54),.089,24,n=5)
 for s in [-1,1]:
  X=x+s*5.38
  box(X,1.82,17.51,2.3,3.33,4.94,5)
  for j in range(3):
   box(X+(j-1)*.6,2.07,15,.43,1.47,.1,18,k=3)
   for t in range(6):box(X+(j-1)*.6,1.39+t*.27,14.91,.55,.071,.1,4)
  roof(X,3.53,17.2,4.25,5.31,.84)
  for t in [-1,1]:
   box(X+t*.99,1.73,14.84,.17,3.23,.23,4)
   lantern(X+t*.97,2.48,14.57,.72)
  drape((x+1.5*s,7.82,z+.94),(X,3.84,15.23),1.14,.057,4)
 M.save()
 start('Hearth')
 # crop the bed texture to the arch
 def uv(P):return ((P[0]-x)/2.83+.5,(P[1]-.88)/2.85)
 for j in range(28):
  a=j*pi/28;b=(j+1)*pi/28
  P=[(x+1.41*cos(a),.89,z-.22),(x+1.41*cos(b),.89,z-.22),(x+1.41*cos(b),2.09+1.4*sin(b),z-.22),(x+1.41*cos(a),2.09+1.4*sin(a),z-.22)]
  M.face(P,0,front,uv=[uv(p) for p in P])
 M.save()
 start('Coals')
 for i in range(28):
  u=rng(-1.23,1.23);y=rng(.93,1.14);v=z-rng(.29,.42);width=rng(.065,.19);h=rng(.12,.62)*(1-.5*abs(u))
  A=(x+u-width,y,v);B=(x+u+width,y,v);C=(x+u+.18,y+h*.43,v);D=(x+u+.07,y+h,v);E=(x+u-.02,y+h*.32,v)
  M.face([A,B,C,E],20,front,4);M.face([E,C,D],19,front,4)
  M.face([A,B,(x+u-.04,y+h*.45,v-.04)],21,front,3)
 for j in range(17):
  u=rng(-1.1,1.1);Y=rng(1.3,2.85-.27*abs(u));w=rng(.008,.024);X=x+u;Z=z-.41
  M.face([(X-w,Y,Z),(X+w,Y-.032,Z),(X+w*.55,Y+.064,Z)],21,front,4)
 M.save()
 start('ReflectedHeat')
 def glow(X,Y,Z,w,h,normal=front):
  M.face([(X-w,Y-h,Z),(X+w,Y-h,Z),(X+w,Y+h,Z),(X-w,Y+h,Z)],0,normal,uv=[(0,0),(1,0),(1,1),(0,1)])
 glow(x,1.88,z-1.16,4.58,3.12)
 for a in [-1,1]:
  glow(x+a*5.38,2.17,14.53,1.9,1.9)
  for j in range(4):glow(-3+a*(1.86+j*.54),3.76,-16.11,.78,.77,(0,0,1))
 M.save()
foundry()
def crane():
 start('Crane')
 X=-12;Z=16.5
 box(X,-3.13,Z,8.1,6.38,7.67,0)
 for j in range(6):
  box(X,-.012+j*.14,Z,7.96-j*.49,.21,7.52-j*.39,[1,2,1,1,8,0][j])
 for x in [X-1.17,X+1.17]:
  box(x,3.76,Z,.45,6.43,.62,5)
  for y in [1.13,2.83,5.42,6.41]:
   box(x,y,Z,.58,.18,.73,24);box(x,y+.14,Z,.54,.078,.66,4)
  for j in [-1,1]:
   beam((x,3.63,Z),(x+j*1.34,.74,Z-.58),.19,6,n=5)
  beam((x,5.01,Z),(x+2.22,6.3,Z),.21,5,n=4)
  cylinder(x,0,Z,[(.72,.51),(1.3,.43),(1.46,.52)],8,[1,8])
 box(X+1.24,6.32,Z,9.13,.53,.59,5);box(X+1.24,6.75,Z,9.3,.18,.46,0)
 box(X+1.24,6.64,Z,9.3,.061,.47,8)
 for i in range(11):box(X-3.05+i*.86,6.33,Z,.075,.69,.67,24)
 box(X,3.4,Z,3,.35,.65,5)
 for j in [-1,1]:
  u=X+j*1.52;beam((u,1.83,Z-1),(u,2.21,Z+1),.085,8,n=5)
  for i in [0,1,2]:box(X+j*(1.94+i*.39),1.05,Z-1,.31,1.1,.64,1)
 for u in [X+4.7,X-2.78]:
  beam((u,6.37,Z-.52),(u,6.37,Z+.52),.39,0,n=10)
  beam((u,6.37,Z-.57),(u,6.37,Z+.57),.26,24,n=10)
  beam((u,6.37,Z-.62),(u,6.37,Z+.62),.099,9,n=8)
 drape((X-2.8,6.56,Z-.43),(X+4.7,6.67,Z-.43),.96,.043,8)
 drape((X-2.8,6.46,Z-.49),(X+4.7,6.41,Z-.49),1.3,.035,1)
 for s in [-1,1]:
  beam((X+4.74,6.37,Z+s*.35),(X+4.74,3.83,Z+s*.19),.046,4,n=5)
  beam((X+4.74,3.83,Z+s*.19),(X+4.74+s*.83,2.7,Z),.055,4,n=5)
  beam((X+4.74,3.83,Z+s*.19),(X+4.74,2.7,Z+s*.81),.055,4,n=5)
  for k in range(7):box(X+4.74,3.97+k*.31,Z+s*.25,.125,.09,.11,8,k=3)
 cylinder(X+4.74,2.03,Z,[(0,.46),(.13,.6),(.64,.86),(.71,.93),(.79,.93),(.8,.68)],10,[0,1,4,8,0])
 cylinder(X+4.74,2.45,Z,[(0,.77),(.07,.8)],10,24)
 for j in range(4):
  x=X-2.86+j*.93
  box(x,1.33,Z-1.94,.76,1.24,.77,5)
  for y in [1.02,1.71]:box(x,y,Z-1.94,.79,.12,.8,1)
 drape((X+1.2,5.92,Z),(-2.32,3.65,15.05),2.15,.041,4)
 M.save()
def portal():
 start('Portal')
 x=-3;z=-18
 box(x,-3.21,z,19,6.53,6.12,0)
 for j in range(14):
  box(x,-1.48+j*.122,-10.23-j*.38,6.22-j*.057,.24,.4,1)
 for j in [-1,1]:
  for p in [-.82,.82]:
   u=x+j*2.23
   box(u,2.47,z+p,.46,4.77,.43,10)
   for h in [.31,.77,3.25,4.03,4.64]:
    box(u,h,z+p,.55,.13,.54,24)
   cylinder(u,.12,z+p,[(0,.63),(.12,.64),(.26,.49),(.53,.37)],8,[1,2,0])
   beam((u,3.49,z+p),(u-j*1.04,4.59,z+p),.17,5,n=4)
  box(x+j*2.23,4.71,z,.62,.46,4.86,5)
  roof(x+j*6.16,2.14,z,6.81,2.6,.54)
  box(x+j*6.16,1.08,z,6.77,1.99,1.93,13)
  for k in range(6):box(x+j*(3.42+k*1.06),1.09,z+1,.11,2,.17,5)
  for k in range(4):lantern(x+j*(1.86+k*.54),3.77,z+1.63,.66)
  for p in [-1,1]:
   box(x+j*3.52,2.9,z+p,.135,1.92,.2,5)
  beam((x+j*4.66,0,z+1.74),(x+j*4.66,5.6,z+1.74),.087,5,n=6)
  box(x+j*4.66,5.24,z+1.74,1.49,.093,.12,8)
 box(x,4.56,z,8.3,.38,2.92,5);box(x,4.31,z,8.05,.088,2.99,8)
 roof(x,4.98,z,10.25,5.1,1.36)
 drape((x-2.23,4.12,z+1.71),(x+2.23,4.12,z+1.71),.81,.065,8)
 for j in range(-3,4):
  u=x+.55*j;y=4.12-.79*cos(j*.4)
  box(u,y-.21,z+1.74,.128,.46,.042,8)
  box(u,y-.43,z+1.74,.1,.23,.046,10)
 # long low retaining wall and flight of remote pagodas
 for X,Z,k in [(-15,-30,.94),(26,16,.94),(24,-24,1.21),(-27,7,.58)]:
  box(X,-3,Z,9*k,8,8*k,13)
  for i in range(4):
   u=(1-i*.15)*k;h=i*1.72*k
   box(X,h+.93*k,Z,5.5*u,1.74*k,4*u,13)
   roof(X,h+1.87*k,Z,7.54*u,6.57*u,.77*k,col=13,band=14)
   for s in [-1,1]:
    for j in [-1,0,1]:
     box(X+j*1.42*u,h+1*k,Z+s*2.03*u,.47*u,.72*k,.088,23,k=1)
  beam((X,7.8*k,Z),(X,9.15*k,Z),.2,13,.026,5)
 M.save()
def wild():
 start("Highlands")
 trees=[]
 def crag(x,z,base,top,r,c):
  n=random.randint(5,8)
  slope=rng(-.23,.23);jitter=[rng(.68,1.2) for _ in range(n)]
  ring=[]
  for ratio,radius in [(0,1.27),(.58,1.02),(.89,.69),(1,.46)]:
   a=[]
   for j in range(n):
    u=j*tau/n; a.append(pt(x+slope*ratio*r,base+(top-base)*(ratio+rng(-.035,.035)),z,u,r*radius*jitter[j]))
   ring.append(a)
  for A,B in zip(ring,ring[1:]):
   for j in range(n):
    M.face([A[j-1],A[j],B[j],B[j-1]],c)
  M.face(ring[-1],c,up)
 for a,width,h,distance in [(1.09,.74,5.6,23),(1.88,.68,4.6,21),(-1.09,.57,1.66,23),(-2.24,.48,4,21),(-2.85,.36,.24,24),(.35,.48,1,24)]:
  for i in range(9):
   ang=a+width*rng(-.58,.58);r=rng(distance-2,distance+3);R=min(r-14.8,rng(2.3,4.65));top=h+rng(-3.55,1.23)
   x=r*sin(ang);z=r*cos(ang)
   crag(x,z,-9,top,R,random.choice([0,13,11,1]))
   if i%3==0:trees.append((x,top-.31,z,rng(2.31,4.99)))
 for j in range(38):
  a=j*tau/38+.14;r=rng(29,44);R=rng(4,8)
  top=1.3+3.9*cos(4.68*a)+rng(-2.32,3.12)
  if -.8<a<.1 or a>5.4:top-=3
  crag(r*sin(a),r*cos(a),-17,top,R,random.choice([13,14,14]))
 for j in range(65):
  a=j*tau/65;r=rng(15.9,18.7)
  if abs(sin(a))<.44:continue
  top=rng(-2.2,-.68);crag(r*sin(a),r*cos(a),-7,top,2.04,0)
 # chains across the ledges, kept below camera line
 for i in range(24):
  a=i*tau/24;b=a+tau/24
  if abs(sin(a))<.42 or abs(sin(b))<.42:continue
  x,_,z=pt(0,-1.6,0,a,14.12);cylinder(x,-1.65,z,[(0,.4),(1.45,.28),(1.56,.4),(1.75,.32)],6,[0,24,1])
  drape(pt(0,-.22,0,a,14.12),pt(0,-.22,0,b,14.12),.47,.058,24,8)
  if abs(sin(b+tau/24))<.42:
   u,_,v=pt(0,-1.65,0,b,14.12);cylinder(u,-1.65,v,[(0,.4),(1.45,.28),(1.56,.4),(1.75,.32)],6,[0,24,1])
 M.save()
 start('OldPines')
 for x,y,z,h in trees:
  d=rng(-.28,.28);a=rng(-.4,.4)
  def T(t):return (x+h*(t*d+.084*sin(t*5)),y+h*t,z+h*a*t)
  for j in range(4):beam(T(j*.24),T((j+1)*.24),h*(.062-.012*j),4,h*(.048-.012*j),5)
  for j in range(8):
   angle=j*2.37;u=.32+.084*j;wide=.45-.032*j;C=add(T(u),(wide*h*cos(angle),h*.13,wide*h*sin(angle)))
   beam(T(u-.035),C,.027*h,4,.012*h,4)
   for q in [0,1]:
    v=h*wide*(.68 if q else 1.04)
    X,Y,Z=add(C,(0,q*.064*h,0))
    A=[pt(X,Y+rng(-.039,.037)*h,Z,tau*i/7,rng(.66,1.2)*v) for i in range(7)]
    for i in range(7):
     M.face([A[i-1],A[i],(X,Y+h*.132,Z)],12,up,random.randint(2,4))
     M.face([A[i-1],A[i],(X,Y-h*.066,Z)],11,(0,-1,0),2)
 M.save()
def banners():
 start("ForgeBanners")
 for x,z,h,sign in [(-7.66,-16.26,5.19,1),(1.66,-16.26,5.19,1),(-2.5,15.07,4.23,-1),(11.5,15.05,4.23,-1),(-13.12,16.03,5.81,-1)]:
  if z>0:
   box(x,h/2-.48,z,.12,h+1.46,.14,5)
   box(x,h+.094,z,1.4,.114,.15,8)
  def flag(t,u,offset=0):
   return (x+.64*(u*2-1)+.57*t**2,h-3.25*t+(.72*(.5-abs(.5-u)) if t>=1 else 0),z+sign*(.1+t*.45+.14*sin((u+1.64*t)*5)+offset))
  for j in range(12):
   for i in range(6):
    t=j/12;u=i/6
    A=[flag(t,u),flag(t+1/12,u),flag(t+1/12,u+1/6),flag(t,u+1/6)]
    for a in [A,A[::-1]]:M.face(a,10 if j not in [1,10] else 8,None,int(3.71+sin((u+1.64*t)*5)))
  for s in [-1,1]:
   for w,c,v in [(.36,8,.08),(.28,10,.1),(.11,8,.12)]:
    M.face([flag(.385-w*.42,.5,v*s),flag(.385,.5-w,v*s),flag(.385+w*.42,.5,v*s),flag(.385,.5+w,v*s)],c,(0,0,s),5)
 M.save()
crane();portal();wild();banners()

