"""Unity Y-up. Vertex positions are in Town.World coordinates. Meshes, including lit colors, are baked offline."""
from pathlib import Path
import random,math,json
from math import sin,cos,pi,tau,sqrt
import numpy as np
data=Path('Paint')
key=json.loads((data/'atlas.json').read_text())
random.seed(7712);u=random.uniform;r=random.randrange;choose=random.choice
layers={};lamps=[];pivots={}
def group(name,p=(0,0,0)):
 global G
 G=layers.setdefault(name,[[],[]]);pivots[name]=p
def rgb(c):return (c>>16,(c>>8)&255,c&255) if type(c)==int else c
def shade(c,f):return tuple(i*f for i in rgb(c))
def face(pts,col,t='silk',e=0,uv=None):
 n=key[t];i=(n%8)*128+4.5;j=(n//8)*128+4.5
 if uv is None:uv=((0,1),(1,1),(1,0),(0,0))
 a=len(G[0])
 for v,(s,q) in zip(pts,uv):G[0].append((*v,(i+119*s)/1024,1-(j+119*q)/1024,*rgb(col),e))
 G[1].extend((a,a+1,a+2))
 if len(pts)==4:G[1].extend((a,a+2,a+3))
def flat(x,y,z,w,l,col,t='silk',e=0):
 face([(x-w/2,y,z-l/2),(x+w/2,y,z-l/2),(x+w/2,y,z+l/2),(x-w/2,y,z+l/2)],col,t,e)
def wall(x,y,z,w,h,col,t='silk',e=0,dy=0,dx=0):
 face([(x-w/2,y-h/2,z-dx),(x+w/2,y-h/2,z+dx),(x+w/2,y+h/2,z+dx+dy),(x-w/2,y+h/2,z-dx+dy)],col,t,e)
def block(x,y,z,w,h,l,c,t='beam',e=0):
 a=x-w/2;b=x+w/2;k=z-l/2;m=z+l/2;j=y-h/2;u=y+h/2
 wall(x,y,k,w,h,c,t,e);wall(x,y,m,w,h,c,t,e)
 for i in (a,b):wall(i,y,z,0,h,shade(c,.86),t,e,0,l/2)
 flat(x,u,z,w,l,shade(c,1.15),t,e);flat(x,j,z,w,l,shade(c,.63),t,e)
def beam(a,b,w,c,t='beam',n=5,w2=None,e=0):
 if w2==None:w2=w
 x,y,z=a;X,Y,Z=b;dx=X-x;dy=Y-y;dz=Z-z;ll=sqrt(dx*dx+dy*dy+dz*dz)
 if ll<1e-5:return
 m=math.hypot(dx,dz)
 if m<1e-7:bx,by,bz=1,0,0
 else:bx,by,bz=-dz/m,0,dx/m
 cx=(dy*bz-dz*by)/ll;cy=(dz*bx-dx*bz)/ll;cz=(dx*by-dy*bx)/ll
 P=[];Q=[]
 for j in range(n):
  k=(j+.5)*tau/n;f=cos(k);g=sin(k);vx=bx*f+cx*g;vy=by*f+cy*g;vz=bz*f+cz*g
  P.append((x+w*vx,y+w*vy,z+w*vz));Q.append((X+w2*vx,Y+w2*vy,Z+w2*vz))
 for j in range(n):
  face([P[j-1],P[j],Q[j],Q[j-1]],c,t,e)
  if j>1:face([Q[0],Q[j-1],Q[j]],c,t,e);face([P[0],P[j],P[j-1]],c,t,e)
def hoop(x,y,z,rs,c,t='silk',e=0,n=10,scale=1):
 for j in range(n):
  a=tau*j/n;b=tau*(j+1)/n
  for (h,v),(H,V) in zip(rs,rs[1:]):
   def p(a,b,v):return(x+cos(a)*v,y+b,z+sin(a)*v*scale)
   face([p(a,h,v),p(b,h,v),p(b,H,V),p(a,H,V)],shade(c,.82+.18*abs(sin(a))),t,e)
def cord(a,b,deep,w=.022,c=0x674836,pieces=7):
 def f(k):return tuple(v+(q-v)*k-(deep*4*k*(1-k) if j==1 else 0) for j,(v,q) in enumerate(zip(a,b)))
 for i in range(pieces):beam(f(i/pieces),f((i+1)/pieces),w,c,'silk',4)
 return f
wood=0x925038;dark=0x553334;red=0xc3391c;gold=0xffbe50;roof=0x527585;milk=0xffecd0;stone=0xabacaa;ink=0x322936
def lantern(x,y,z,s=.48,clr=0xff5822,power=.9,lit=True):
 def ring(h,q,v,l,c,t='silk',e=0):hoop(x,y,z,[(h*s,q*s),(v*s,l*s)],c,t,e,8)
 ring(-.54,.23,-.44,.36,dark);ring(.44,.36,.54,.23,dark)
 hoop(x,y,z,[(i*s,j*s) for i,j in [(-.45,.31),(-.28,.48),(.17,.5),(.42,.34),(.45,.31)]],clr,'lamp',power,8)
 for h in [-.47,.45]:ring(h,.36,h+.045,.36,gold,'silk',.24)
 beam((x,y-.54*s,z),(x,y-1.06*s,z),s*.047,red,'silk',5,s*.097,.14)
 if lit:lamps.append((x,y,z,s*4.9,power,*rgb(clr)))
def sign(x,y,z,w,h,letter,col=0xe8c289,base=0x236164):
 wall(x,y,z,w,h,base,'cloth')
 wall(x,y+.02,z-.014,w*.92,w*.92,col,letter,.12)
 for dy in [-1,1]:block(x,y+dy*h/2,z,w+.09,.065,.064,wood)
def eave(x,y,z,w,l,h,colour=roof,walk=False,detail=True):
 # Swallowtail hip with upswept corners and staggered under-fascia.
 def point(a,b,s):
  return (x+(w/2-(0 if walk else min(w*.23,l*.29))*(1-b))*a,y+(1-b)*h+(.025 if walk else .48)*abs(a)**5*(.25+.75*b)-(.0 if walk else .24)*sin(pi*b),z+s*b*l/2)
 nx=max(8,int(w*2));nz=2 if walk else 4
 for side in (-1,1):
  for i in range(nx):
   a=i/nx*2-1;A=a+2/nx
   for j in range(nz):
    b=j/nz;B=(j+1)/nz
    q=[point(a,B,side),point(A,B,side),point(A,b,side),point(a,b,side)]
    face(q,shade(colour,u(.92,1.05)),'tile',0,[(i%8/8,B),((i%8+1)/8,B),((i%8+1)/8,b),(i%8/8,b)])
   p=point(a,1,side);v=point(A,1,side)
   face([(p[0],p[1]-.19,p[2]),(v[0],v[1]-.19,v[2]),v,p],dark,'beam')
   if detail:
    beam(p,v,.061,shade(colour,1.35),'silk',4)
    if side==-1:
     for g in [0,.5]:
      X,Y,Z=point(a+g*2/nx,1,side)
      beam((X,Y,Z+.06),(X,Y,Z-.05),.082,shade(colour,1.28),'silk',6)
  for a in (-1,1):
   for j in range(nz):
    b=j/nz;B=(j+1)/nz
    p=point(a,b,side);q=point(a,B,side)
    face([q,(q[0],y-.15,q[2]),(p[0],y-.15,p[2]),p],shade(colour,.83),'tile')
    if detail:beam(p,q,.092,shade(colour,1.24),'silk',5)
 for a in [-1,1]:
  p=point(a,0,1);beam((x,y+h,z),p,.062 if walk else .153,shade(colour,1.43),'silk',7)
  if not walk:
   beam(p,(p[0]+a*.26,p[1]+.36,z),.185,colour,'silk',6,.065)
   if detail:beam((p[0]+a*.24,p[1]+.29,z),(p[0]+a*.27,p[1]+.48,z),.082,gold,'silk')
def house(x,y,z,w,l,floors,colour,detail=True,walk=False):
 base=z-l/2;H=2.22 if walk else 2.76
 for f in range(floors):
  Y=y+f*H;W=w-.49
  block(x,Y+H*.49,z,W,H,l-.3,0xe0c7a8,'lime')
  block(x,Y+.18,base+.13,W+.16,.35,.21,dark)
  count=round(W/1.38)
  for i in range(count+1):
   X=x-W/2+i*W/count;d=W/count
   block(X,Y+H/2,base+.04,.146,H,.2,colour)
   if i==count:continue
   L=X+d/2
   if f==0 and i==count//2:
    block(L,Y+.94,base+.07,d-.12,1.89,.14,dark,'plank')
    for a in [-.14,.14]:wall(L+d*a,Y+.96,base-.01,.074,.14,gold)
   else:
    wall(L,Y+1.27,base+.026,d-.15,1.26,choose([0xffb45f,0xffcb7b,0xffe0a3,0xd6814b]),'window',choose([.36,.52,.115,.61]))
    if detail:
     for dy in (.61,1.94):block(L,Y+dy,base+.01,d,.09,.12,colour)
     block(L,Y+1.28,base,.072,1.28,.14,colour)
  block(x,Y+H-.18,base,W+.23,.24,.37,dark)
  block(x,Y+H-.27,base-.19,W+.25,.036,.06,0xe8ad63)
  if f<floors-1:eave(x,Y+H-.08,z,w+.92,l+1,.87,roof,False,False)
  if detail:
   for X in (x-W*.45,x+W*.45):
    beam((X,Y+H-.51,base),(X,Y+H-.16,base-.43),.095,colour)
    beam((X,Y+H-.09,base-.42),(X,Y+H-.44,base-.42),.017,dark)
    lantern(X,Y+H-.72,base-.42,.48 if walk else .62,choose([0xff5726,0xff9434]),.75,not f)
 if walk:eave(x,3.62,z,w,3.55,.56,roof,True,True)
 else:eave(x,y+H*floors-.08,z,w+1.1,l+1.12,min(1.85,l*.35),choose([roof,0x506c79,0x455564]),False,detail)
def tree(x,y,z,h,autumn=False,willow=False):
 a=u(-.24,.24);p=(x+h*a*.38,y+h*.48,z)
 bark=0x51403a
 beam((x,y-.34,z),p,.069*h,bark,'beam',7,.038*h)
 for i in range(7):
  t=i*2.4;v=u(.13,.36) if i else .04;X=x+(a+cos(t)*v)*h;Z=z+h*v*sin(t);Y=y+h*(1.02-v*.92+u(-.06,.04))
  m=((X*2+p[0])/3,Y-.19*h,(Z+p[2])*.5)
  beam(p,m,.039*h,bark,'beam',5,.018*h);beam(m,(X,Y,Z),h*.02,bark,'beam',5,.009*h)
  c=choose([0xd94522,0xd47718,0xf3aa22,0xec5521]) if autumn else choose([0x4e9656,0x879b3b,0x376d4d,0x9dad42]) if willow else choose([0x34685a,0x416f59,0x5c9453])
  for j in range(5):
   K=X+h*u(-.125,.125);B=Z+h*u(-.16,.16);M=Y+h*u(-.08,.1)
   wall(K,M,B,h*u(.32,.53),h*u(.18,.31),shade(c,u(.85,1.33)),'leaf'+str(r(3)),0,h*u(.025,.23),h*u(-.11,.11))
   if willow:
    hh=h*u(.23,.61)
    wall(K,Y-hh*.5,B,h*.22,hh,c,'willow',0,.16,h*u(-.09,.09))
def rock(x,y,z,s,shade0=0x737a78):
 n=7;P=[];Q=[]
 for i in range(n):
  a=i*tau/n;f=u(.72,1.14)*s;X=f*cos(a);Z=f*sin(a)*.67;P.append((x+X,y-.12*s,z+Z));Q.append((x+X*.68,y+s*u(.34,.7),z+Z*.65))
 for i in range(n):
  face([P[i-1],P[i],Q[i],Q[i-1]],shade(shade0,u(.88,1.18)),'lime' if s>1 else 'stone')
  face([Q[i-1],Q[i],(x+.15*s,y+s*.64,z)],shade(shade0,1.28),'moss')
def pot(x,y,z,s,c=0x587777):
 hoop(x,y,z,[(i*s,j*s) for i,j in [(0,.31),(.54,.48),(.7,.43),(.88,.22),(.98,.3),(1,.2),(.94,0)]],c,'lime',0,9)
def basket(x,y,z,s):
 hoop(x,y,z,[(0,s*.54),(.51*s,.66*s),(.56*s,.66*s),(.6*s,.55*s),(.49*s,0)],0xdd9b4a,'reed')
 for i in range(13):
  a=i*2.4;v=s*.37*u(.24,1)
  X=x+v*cos(a);Z=z+v*sin(a)
  hoop(X,y+s*.62,Z,[(-.095*s,.04*s),(0,.132*s),(.11*s,.06*s)],choose([0xfa621b,0xeeac31,0x95ae3f]),'silk',0,5)
def stall(x,y,z,tint,glyph):
 for a in [-1,1]:
  block(x+a*1.16,y+1.14,z,.096,2.28,.1,wood)
  beam((x+a*1.16,y+2.22,z),(x+a*1.16,y+1.92,z-.89),.062,dark)
 block(x,y+.45,z-.11,2.34,.87,.84,wood,'plank')
 block(x,y+.91,z-.2,2.57,.095,1,0xde9951)
 for i in range(7):
  x0=x-1.4+i*.4;co=shade(tint,1 if i%2 else .89)
  face([(x0,y+1.94,z-.96),(x0+.4,y+1.94,z-.96),(x0+.4,y+2.4,z+.34),(x0,y+2.4,z+.34)],co,'cloth')
  wall(x0+.2,y+1.82,z-.96,.4,.24,co,'cloth')
 sign(x-1.06,y+1.41,z-1,.54,.71,glyph,milk,tint)
 basket(x-.5,y+.96,z-.27,.6);pot(x+.18,y+.96,z-.26,.52);pot(x+.67,y+.96,z-.22,.34,0xd99962)


def ground(x,z):return .75-.62*max(0,min(1,(-x-8)/2.5))+.65*max(0,min(1,(z-2)/2))
def grid(x1,x2,z1,z2,y,c,t='plank',sx=4,sz=4):
 xs=np.linspace(x1,x2,math.ceil((x2-x1)/.51)+1);zs=np.linspace(z1,z2,math.ceil((z2-z1)/.51)+1)
 nx=len(xs)-1;nz=len(zs)-1
 for i,(x,X) in enumerate(zip(xs,xs[1:])):
  for j,(z,Z) in enumerate(zip(zs,zs[1:])):
   a=i%sx/sx;b=j%sz/sz
   pts=[(v,y(v,w) if callable(y) else y,w) for v,w in [(x,z),(X,z),(X,Z),(x,Z)]]
   face(pts,c,t,0,[(a,1-b),(a+1/sx,1-b),(a+1/sx,1-b-1/sz),(a,1-b-1/sz)])
def pole(x,y,z,h=2.6,s=1,clr=0xff641c):
 beam((x,y-.1,z),(x,y+h+.18,z),.106,dark,'beam',8)
 beam((x-s*.22,y+h,z),(x+s*.91,y+h,z),.088,wood)
 beam((x,y+h-.49,z),(x+s*.46,y+h,z),.068,wood)
 for d in (.14,.28,h-.07,h+.11):beam((x,y+d,z),(x,y+d+.07,z),.118,gold,'silk',8)
 beam((x+s*.67,y+h,z),(x+s*.67,y+h-.31,z),.021,dark)
 lantern(x+s*.67,y+h-.58,z,.59,clr)
def skiff(x,z,arch=True):
 y=.39
 def sect(i,v):return (x+2.31*i,y+.46*i**4-.64*(1-abs(v)),z+v*(.83-.69*abs(i)**2.4))
 for i in range(-6,6):
  a=i/6;b=(i+1)/6
  for sign in (-1,1):
   for m in range(3):
    j=(1-m/3)*sign;J=(1-(m+1)/3)*sign
    face([sect(a,j),sect(b,j),sect(b,J),sect(a,J)],shade(wood,1-m*.18),'plank')
   beam(sect(a,sign),sect(b,sign),.067,0xc98853,'beam',5)
  P,Q=sect(a,-1),sect(b,-1)
  face([P,Q,sect(b,1),sect(a,1)],0xb18c61,'plank')
 for j in [-1,1]:beam(sect(j,-1),sect(j,1),.078,wood)
 for i in [-1.54,-.5,.5,1.52]:block(x+i,y+.044+.054*i*i,z,.23,.094,1.46-.28*i*i,wood)
 if arch:
  def mat(k,d):return(x+d,y+.12+.99*sin(pi*k),z+.755*cos(pi*k))
  for i in range(12):
   a=i/12;b=(i+1)/12
   for j in [-1.23,-.87,-.51]:
    face([mat(a,j),mat(b,j),mat(b,j+.36),mat(a,j+.36)],0xe0a857,'reed')
   for j in [-1.23,-.87,-.51,-.15]:beam(mat(a,j),mat(b,j),.042,dark,'silk',4)
 beam((x-.73,y+.16,z-.68),(x+2.79,y+.58,z-1.04),.042,wood)
 beam((x-1.71,y,z),(x-1.71,y+.91,z),.053,dark)
 lantern(x-1.71,y+.98,z,.4,0xff9020,.91,False)
