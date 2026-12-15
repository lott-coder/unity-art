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
def town():
 group('Street')
 X=[-23,-10.5,-8,-5.1,-1,5.2,8,10,20,23];Z=[-7,-4.5,-3.5,1,2,4,4.5,7,10,14]
 for a,b in zip(X,X[1:]):
  for z,Z1 in zip(Z,Z[1:]):
   if a==10 and z>=-4.5 and Z1<=4.5:continue
   t,c=('sand',0xdfc99e) if a<-10 else ('slate',0x9fa69d) if a==-1 or z==-3.5 or z>=2 else ('stone',0x92948a)
   grid(a,b,z,Z1,ground,c,t,9,10)
 for x in (-1,5.2):
  for n in range(14):flat(x,.762,n*.65-6.63,.233,.627,0x7d867d,'slate')
 for x in range(-8,23):
  if not 1<=x<=4:
   block(x+.5,.28,-7.026,.993,.87,.37,0x8a8273,'brick')
   block(x+.5,.683,-7.057,.996,.163,.46,0xc0bdaa,'lime')
 for i in range(28):
  X=-8-i*.55;rock(X,-.135,-7.1+u(-.45,.14),u(.26,.61))
 # road drains and broken copper trim
 for X in (-1.24,5.45):
  for i in range(4):
   Z=-5.5+i*2.18
   flat(X,.764,Z,.28,.72,dark)
   for j in range(6):flat(X,.776,Z-.3+.12*j,.29,.055,0xad8964)
 group('WestBank')
 for i in range(68):
  x=u(-22,-9);z=u(-6.9,2)
  if -19.98<x<-10.14 and -5.84<z<1.89:continue
  rock(x,ground(x,z)-.08,z,u(.08,.34))
 for j in range(13):
  x=-22.1+u(-1,.68);z=-6+j*1.36
  rock(x,ground(x,z)-.16,z,u(.52,1.66))
  wall(x,ground(x,z)+.63,z,1.52,1.72,0x9d9f46,'marsh',0,.51)
 for x,z in [(-20.47,2.6),(-18.92,2.18),(-11.84,2.26),(-20.73,-4.14)]:
  y=ground(x,z);basket(x,y,z,.89);pot(x-.51,y,z+.14,.52)
 for x,z,h in [(-22,2.72,5.9),(-12.62,4.64,5.68),(-24,-6.2,6.03)]:tree(x,ground(x,z),z,h,False,True)
 for x in [-19.81,-15.07]:
  beam((x,.28,3.8),(x,3.34,3.8),.09,wood)
 q=cord((-19.81,3.03,3.8),(-15.07,2.98,3.8),.52)
 for j in range(14):
  x,y,z=q((j+.6)/15)
  beam((x,y,z),(x,y-.22,z),.021,dark)
  l=u(.32,.6);beam((x,y-.63,z),(x+.063,y-.2,z),.095,0xdcc599,'silk',5,.025)
  face([(x-.055,y-.32,z),(x-.123,y-.15,z),(x+.14,y-.16,z)],0xca9957)
 group('RoofRow')
 for x,w,c in [(-6.705,6.59,0x953e25),(0,6.82,0x7d3021),(6.705,6.59,0x714637)]:
  house(x,1.4,7.15,w,3.08,1,c,True,True)
  block(x,1.49,5.47,w,.17,.49,stone,'stone')
  for a in [-1,1]:
   for j in [-1,1]:
    beam((x+a*(w/2-.15),3.64,7.15+j*1.65),(x+a*w/2,3.97,7.15+j*1.79),.094,roof,'silk',6,.062)
  sign(x-.85,2.75,5.43,.68,1.12,'wine' if x<0 else 'tea',milk,0xaf4222 if x<=0 else 0x24626c)
 for x in [-3.36,3.36]:block(x,3.58,7.15,.19,.12,3.53,dark)
 group('NorthWard')
 for i,(x,l,n) in enumerate([(-27,7,2),(-20,6,2),(-13.4,5,1),(-6.3,7,3),(1,5.2,1),(7.8,6.1,2),(15.1,6.1,1),(22.66,7.2,2),(30,6,2)]):
  house(x,1.2,14.47+u(-.5,.9),l,5,n,choose([wood,dark,red]),False)
 for x in (-16.65,16.64):
  house(x,ground(x,9),9.31,7.3,4.3,2,wood if x<0 else 0x913b27)
  sign(x+1,ground(x,9)+3.26,6.37,.98,1.62,'wine' if x<0 else 'tea',gold,0x992f20)
 for x,z in [(-24,5.3),(24,1.86),(26,9.54)]:house(x,.34,z,5,5.3,2,dark)
 group('Hillside')
 for i in range(26):
  x=i*3.39-43
  rock(x,-2,u(28,33),u(8,12),0x395e66)
  tree(x,1,u(15.5,21.7),u(5,10),i%5==2)
 for x,z,h in [(10.92,6.77,5.55),(-10.95,9.65,5.79),(21.63,6.8,6.62),(-20.84,5.1,5.7),(-3.21,10.81,4.85),(4.56,11.75,4.2),(22.39,-4,4.2)]:
  tree(x,ground(x,z),z,h,x>0 or x==-3.21,False)
 group('Market')
 stall(-7.42,1.4,5.1,0x146761,'tea');stall(8.09,1.4,5.12,0xc24725,'wine')
 stall(-7.24,.75,-.37,0xbd472c,'tea');stall(-14.34,.78,5.65,0x366369,'wine')
 stall(9,1.39,4.19,0x246876,'tea')
 for x,z in [(-5.8,-.13),(-8.43,.25),(-5.87,4.9),(5.21,4.95),(6.22,4.66),(-9.56,4.37)]:
  y=ground(x,z);pot(x,y,z,.87,0x593c32);pot(x-.34,y,z-.32,.5);basket(x+.53,y,z+.07,.57)
 group('NightMarket')
 for a,b in [(-10,-3.55),(-3.55,3.55),(3.55,10)]:
  f=cord((a,3.57,4.54),(b,3.57,4.54),.29)
  for j in range(5):
   x,y,z=f((j+.5)/5)
   lantern(x,y-.26,z,.397,0xff5023 if j%2 else 0xffba45,.91,False)
  for x in (a,b):
   if x==b and b!=10:continue
   beam((x,1.31,4.54),(x,3.67,4.54),.058,wood)
 for x,z in [(-7.24,-1.38),(8.92,3.13),(-14.3,4.57)]:
  for a in [-.61,0,.62]:lantern(x+a,ground(x,z+.65)+1.49,z,.32,0xff6025,.84,False)
 group('DayMarket')
 for x,z in [(-8.83,-.65),(-5.67,.63),(6,4.15),(10.21,4.61)]:basket(x,ground(x,z),z,.83)
 group('Reunion')
 for x in [-4,-3,-2]:
  beam((x,1.3,3.92),(x,3.6,3.92),.042,0xab5b2b)
  lantern(x,3.29,3.92,.51,0xff4219,.76,False)
  wall(x,2.57,3.92,.25,.59,milk,'cloth')
 group('Arena')
 grid(10,20,-4.5,4.5,1.4,0xca8553,'plank',11,9)
 for sign0 in [-1,1]:
  block(15,1.04,sign0*4.45,10,.677,.096,wood,'plank')
  block(15+4.94*sign0,1.04,0,.112,.679,9,wood,'plank')
  flat(15,1.415,sign0*4.23,10,.49,0xba3220,'cloth')
  flat(15+4.77*sign0,1.413,0,.44,8.07,0xc2371e,'cloth')
  for z in (-4.55,4.55):
   x=15+5.09*sign0
   beam((x,.61,z),(x,1.61,z),.164,wood)
   beam((x,1.61,z),(x,1.71,z),.172,gold)
   if z>0:
    pole(x,1.46,z,3.61,-sign0)
    sign(x+.48*sign0,3.4,z-.02,.95,2.74,'martial',gold,0xb0331f)
   else:cord((x,1.54,z),(x,1.54,z+2),.3)
 for i in range(15):block(10.22+i*.684,1.075,-4.56,.155,.605,.15,dark)
 flat(15,1.42,0,7.6,7.6,0xffce87,'round');flat(15,1.418,0,3.16,3.16,0xa74b2b,'martial')
 for x in (11.46,18.61):
  block(x,1.82,5.27,1.36,.78,.86,wood)
  beam((x,2.69,5.76),(x,2.69,4.82),.711,red,'cloth',14)
  beam((x,2.69,4.81),(x,2.69,4.78),.634,milk,'silk',14)
  wall(x,2.68,4.74,1.29,1.29,dark,'round')
 group('Quay')
 for x in [-6.5,7.45,20.66,-20.68]:
  if x> -10:pole(x,ground(x,-7),-7.13,2.08,1 if x<0 else -1)
  else:rock(x,.03,-7.22,.69)
 grid(1.19,4.81,-14.55,-7,.73,0xbc8052,'plank',8,9)
 for sign0 in [-1,1]:
  x=3+sign0*1.87
  block(x,.484,-10.75,.22,.48,7.65,dark)
  for j in range(5):
   z=-7.31-j*1.76
   beam((x,-.4,z),(x,1.21,z),.14,wood,'beam',8)
   for h in [.83,.91,1.13]:beam((x,h,z),(x,h+.052,z),.151,0xe3b676,'silk',8)
   if j<4:cord((x,1.05,z),(x,1.05,z-1.76),.19,.03,0xba8b4e)
   if j==3 or (j==1 and sign0==1):pole(x,.82,z,1.86,sign0,0xffad45)
  block(3,.469,-14.55,3.74,.51,.128,wood)
 # Ink memorial on the quay, left of direct approach
 polex=2.425
 beam((polex,.75,-4.3),(polex,4.28,-4.3),.1,dark,'beam',8)
 beam((.87,3.993,-4.3),(2.946,3.993,-4.3),.092,wood,'beam',6)
 beam((polex,3.31,-4.3),(1.79,4,-4.3),.066,wood)
 for h in (.8,1.23,3.89,4.19):beam((polex,h,-4.3),(polex,h+.103,-4.3),.122,gold,'silk',8)
 sign(2.873,3.2,-4.3,.65,1.27,'crossing',milk,0x395666)
 group('NameLamp',(1.4,3.26,-4.3))
 x,y,z=1.4,3.26,-4.3
 for a in [-1,1]:
  block(x,y+a*.518,z,.787,.096,.652,dark)
  block(x,y+a*.456,z,.705,.03,.619,gold,'silk',.56)
  beam((x+a*.303,y-.46,z-.285),(x+a*.303,y+.46,z-.285),.023,wood)
 block(x,y,z,.62,.908,.55,0xffc253,'lamp',.92)
 wall(x,y,z-.287,.602,.887,0xffe5a2,'name',1)
 for a in [-1,1]:
  beam((x+a*.29,y+.554,z),(x,y+.728,z),.015,gold)
  wall(x+a*.21,y-.82,z,.068,.57,0xe1ad69,'cloth',.28)
 beam((x,y-.55,z),(x,y-1.09,z),.041,0xb43c29,'silk',6,.076)
 lamps.append((x,y,z,5,1,255,168,56))
 for j,X in enumerate([-7,0,7]):
  Y=5.25
  for state,c in [('Gold',0xffd757),('Jade',0x4acfc2)]:
   group('Guide'+str(j+1)+state,(X,Y,7))
   lantern(X,Y,7,.72,c,1,False)
   for a in [-1,1]:
    beam((X,Y,7),(X+a*.58,Y+.45,7),.097,c,'silk',5,.014,1)
    beam((X,Y,7),(X+a*.51,Y-.06,7),.067,c,'silk',5,.019,.85)
    wall(X+a*.228,Y-.51,7,.047,.637,c,'silk',.83)
 group('Ferry',(0,0,0));skiff(0,0,False)
 group('KeptSkiffs')
 for x,z in [(-10,-8.87),(15,-8.9),(-.63,-13.37)]:skiff(x,z)
 group('Reeds')
 for x,z in [(-15,-10.7),(20,-12.54),(-24,-2.9)]:skiff(x,z)
 for i in range(85):
  x=u(-27,27);z=-7.92-u(0,1)**2*5.4
  if -2<x<6 or abs(x-15)<2.8 or abs(x+10)<2.6:continue
  if i%3==0:rock(x,-.13,z,u(.31,.96))
  wall(x,.26,z,u(.54,1.48),u(.63,1.38),choose([0x91a345,0x52815c,0x679557]),'marsh',0,.4,.12)
  for j in range(5):
   X=x+u(-.87,.87);Z=z+u(-1.3,.81);s=u(.098,.26)
   hoop(X,.029,Z,[(0,s),(.01,0)],choose([0x527244,0x649153,0x95ae5f]),'silk',0,7,.78)
   if j==3:hoop(X,.057,Z,[(0,.041),(.09,.106),(.146,.046)],0xffb0a6,'silk',.22,7)
 group('RiverLight',(9.65,.53,-16.4))
 x,z=9.65,-16.4
 hoop(x,0,z,[(0,.22),(.16,.49),(.18,.49),(.19,0)],0xb24d22,'silk',.2,8)
 lantern(x,.53,z,.68,0xf79638,.84)
 for j in range(8):
  a=tau*j/8;X=x+cos(a)*.35;Z=z+sin(a)*.35
  face([(X-sin(a)*.17,.17,Z+cos(a)*.17),(X+sin(a)*.17,.17,Z-cos(a)*.17),(X+cos(a)*.16,.431,Z+sin(a)*.16)],0xff5d29,'silk',.83)


def junk():
 group('Hull')
 # Swept Chinese junk hull, fractured stern, sagged planking. Stern is open to flood.
 sections=[(-12.8,.33,2.06),(-11.3,3.4,1.66),(-8.51,5.46,1.12),(-5.25,6,1),(11.22,6,1),(13.1,5.74,.8),(15,5.03,.29),(17.38,4.85,-.45)]
 def pt(i,s,t):
  x,w,y=sections[i]
  return (x-(t*t)*min(0,(x+8)*.36),y-t*2.4,-28+s*w*(1-.28*t*t))
 for i in range(1,len(sections)):
  for s in [-1,1]:
   a,b,c,d=pt(i-1,s,0),pt(i,s,0),pt(i,s,1),pt(i-1,s,1)
   for j in range(7):
    k=j/7;v=(j+1)/7
    face([pt(i-1,s,v),pt(i,s,v),pt(i,s,k),pt(i-1,s,k)],(0x8e4b2d,0x864933,0x613a31,0x3b3032,0x302a2c,ink,ink)[j],'char')
   beam(a,b,.14,0x854931)
   for t in [.18,.34]:beam(pt(i-1,s,t),pt(i,s,t),.073,0x5b4332)
  if i==4:continue
  face([pt(i-1,-1,0),pt(i,-1,0),pt(i,1,0),pt(i-1,1,0)],0x98624c if i<4 else 0x62463e,'char')
 grid(-5.25,11.22,-34,-22,1,0xbb8155,'plank',12,9)
 for x in [-5.04,-4.82,10.91,11.13]:flat(x,1.022,-28,.119,12,0x614338,'beam')
 for z in [-33.88,-33.63,-22.37,-22.12]:flat(3,1.016,z,16.42,.173,0x693f2c,'beam')
 for i in range(24):
  x=u(-4.83,10.94);z=choose([-33.37,-22.71])+u(-.24,.24)
  flat(x,1.025,z,u(.67,2.67),u(.45,1.63),0x513334,'ash')
 for i in range(9):
  x=11.5+i*.52
  beam((x,-.69,-33.58+i*.1),(x+.28,u(.54,1.64)-i*.082,-33.87+i*.155),.108,0x513b32,'char')
 for x in [-12.74,17.33]:beam((x,.06,-28),(x-.53,2.62 if x<0 else .16,-28),.17,dark)
 for x,z,y in [(-11,-28.4,1.59),(-6.2,-30.63,1.07),(11.72,-32,.72),(13,-25,.71)]:
  pot(x,y,z,.98,0x5f4644);pot(x+.54,y,z+.34,.67,0x413638)
 for s in (-1,1):
  for i in range(13):
   x=-5.43+i*1.407;z=-28+5.9*s;h=u(.25,.56) if s<0 else u(.8,1.26)
   beam((x,.48,z),(x,1+h,z),.105,0x653832,'char',6)
   if i%4!=2:beam((x,1+h*.85,z),(x+1.4,1+h*.77,z),.061,0x83513c)
   if i%4==0:beam((x,.98+h,z),(x,1.025+h,z),.12,0xba7d34,'silk')
 group('BurntCabin')
 # Port passenger gallery. Lintel falls toward the drowned aft end.
 for j in range(2):
  Z=-26.5+j*3.39
  for k in range(4):
   x=11.73+k*1.39;y=.87-.29*k
   beam((x,y-.28,Z),(x+.39,y+2.94,Z),.128,0x593836,'char',6)
   if k==3:continue
   face([(x,y,Z),(x+1.39,y-.29,Z),(x+1.74,y+2.54,Z),(x+.35,y+2.83,Z)],0x78574b,'char')
   face([(x+.28,y+1.02,Z-.029),(x+1.38,y+.79,Z-.029),(x+1.56,y+1.96,Z-.029),(x+.44,y+2.19,Z-.029)],0xe8833b if k==0 else 0x613b2d,'window',.39 if k==0 else .04)
  for y in [1.34,3.39]:beam((11.6,y,Z),(16.67,y-1.05,Z),.112,dark)
 for i in range(7):
  x=11.16+i*.83;y=3.55-i*.185
  if i==5:continue
  for s in (-1,1):
   l=2.48*u(.65,1.1) if i>=3 else 2.43
   face([(x,y,-24.83+s*l),(x+.83,y-.18,-24.83+s*l),(x+.83,y+.62,-24.83),(x,y+.8,-24.83)],0x614f4d,'tile')
   beam((x,y+.82,-24.83),(x,y-.047,-24.83+s*l),.11,dark,'char')
 for j,x in enumerate([-2.52,-1.31,-.1,1.11,2.32,3.53,4.74,5.95,7.16,8.37]):
  y=u(1,2.54) if j<4 else 3.72-.13*(j-4)
  beam((x,.32,-22),(x+.39,y,-21.75),.109,0x473132,'char',5)
  if j>3:
   wall(x+.735,1.78-(j-4)*.1,-21.97,1.18,2.12,0x5f4543,'char')
   wall(x+.735,2.32-(j-4)*.1,-22.04,.91,.96,0xf28a3b if j%3 else 0x6e392e,'window',.47 if j%3 else .06)
   beam((x,y,-21.75),(x+1.5,y-.17,-21.75),.148,0x774031,'char')
   face([(x,y,-22.61),(x+1.34,y-.15,-22.61),(x+1.34,y+.63,-21.12),(x,y+.78,-21.12)],0x5b5052,'tile')
   if j!=6:wall(x+.82,y-.42,-22.48,1.13,.92,0xab4528,'torn')
 for x,z in [(-5.56,-23.61),(11.84,-30.58),(10.7,-21.88)]:pole(x,1,z,2.34,-1 if x<0 else 1,0xff6a1b)
 group('BrokenMast')
 foot=(-5.72,.61,-25.2);top=(-10.15,10.34,-24)
 beam(foot,top,.32,0x663c29,'char',9,.183)
 for t in [.12,.18,.24,.77,.82,.92,.95]:
  def p(a):return tuple(q+(v-q)*a for q,v in zip(foot,top))
  beam(p(t),p(t+.017),.375-t*.124,0xdd9853 if t<.8 else 0x9f7450,'reed',9)
 beam((-12.61,8.34,-24.08),(-3.96,7.48,-23.3),.139,0x653b2b,'char',7,.08)
 for a,b in [(top,(-12.86,2.36,-28)),(top,(7.11,3.53,-21.4)),((-9.53,8.3,-24.04),(-6.96,1,-33.36)),((-3.96,7.48,-23.3),(-1.71,1.12,-22.11))]:
  cord(a,b,.64,.039,0x96704c,13)
 for j in range(7):
  x=-11.78+j*1.08;y=8.27-.108*j;z=-24+.1*j
  L=3.21+1.69*sin(j*.85) if j!=4 else .71
  face([(x+.62,y-L,z-.54),(x+1.7,y-L-.2,z-.54),(x+1.08,y-.11,z+.1),(x,y,z)],0xaa422b if j%2 else 0x99361e,'torn')
  beam((x,y,z),(x+.58,y-L*.74,z-.42),.031,dark)
 cord((-10.15,10.24,-24),(-13.85,9.37,-24.67),.12,.034)
 wall(-11.87,9.76,-24.45,3.58,.71,0xa43a24,'torn',0,.06,.24)
 for x,z in [(-8.63,-28.21),(-6.52,-30.28),(11.44,-28.43)]:
  beam((x,1,z),(x+.36,1.97,z),.175,dark,'char',7,.116)
  cord((x,1.34,z),(x+1.61,.02,z-3.82),.39,.052)
 group('Shoals')
 for i in range(44):
  x=u(-29,27);z=u(-40,-15)
  if -14<x<19 and -35<z<-20 or (0<x<6 and z>-24):continue
  beam((x,.055,z),(x+u(-2.27,1.33),u(.08,.19),z+u(-.75,.73)),u(.061,.16),0x533130,'char')
 for i in range(13):
  x=choose([-1,1])*u(21,28);z=u(-40,-18)
  rock(x,-.5,z,u(1.02,4.97),0x4f5756)
def trim():
 random.seed(362)
 group('Street')
 for j in range(13):
  x,z=choose([(-5.5,-2.4),(-1.5,-4.9),(5.9,-3.9),(7.82,1.08),(-8.04,2.3),(21,1.02),(-18,-5.6),(3.6,1.58)])
  for i in range(r(13,34)):
   X=x+u(-1.5,1.5);Z=z+u(-1.13,1.13)
   if Z<-7 or (X>10 and X<20 and abs(Z)<4.5):continue
   y=ground(X,Z)+u(.016,.035);a=u(0,6.28);v=cos(a)*.071;w=sin(a)*.071
   face([(X-v,y,Z-w),(X-w*.52,y+.018,Z+v*.52),(X+v,y,Z+w),(X+w*.5,y,Z-v*.5)],choose([0xdf9a42,0xe46023,0xe9b526,0x967843]),'silk',.066)
 for j in range(46):
  x=-8.02+u(-.89,.16);z=u(-6.8,2.1)
  wall(x,ground(x,z)+.14,z,.29,.44,choose([0x819049,0x57734b]),'marsh',0,.17)
 for x,z in [(-6.13,-.51),(-4.87,4.94),(4.35,5.11),(-7.7,-6.71),(-18,2.41),(5.73,-6.74),(20.9,-4.65),(19.64,5.4)]:
  for i in range(6):
   X=x+u(-.53,.53);Z=z+u(-.24,.24)
   wall(X,ground(X,Z)+.19,Z,.69,.61,0x779b4e,'bamboo',0,.145)
 group('RoofRow')
 for x in [-9.44,-8.58,-4.1,-.62,3.67,4.18,8.82,9.57]:
  wall(x,3.35,5.231,1.24,u(.65,1.02),choose([0x5a9651,0x83a750,0xb89137]),'vine'+str(r(3)))
 for x in (-9.85,-3.4,3.4,9.85):
  for i in range(4):beam((x,3.68+i*.079,5.46+i*.14),(x,3.8+i*.08,5.64+i*.14),.056,0xd6a448,'silk',5)
 group('NorthWard')
 # Narrow lantern gallery exposed above the accessible roof row
 for x,z,y in [(-6.3,11.64,6.71),(7.8,11.61,4.08),(-16.65,6.46,3.69),(16.65,6.42,4.18)]:
  for h in (0,.46):block(x,y+h,z,5.92,.069,.081,red)
  for j in range(17):
   X=x-2.95+j*.366;block(X,y+.25,z,.072,.58,.09,0xa1462e)
   if j%8==0:
    beam((X,y,z),(X,y-.39,z),.029,dark)
    lantern(X,y-.66,z,.49,0xff9538,.69,False)
  for a in [-1,1]:wall(x+a*2.69,y-.48,z-.14,1.28,1.1,0xa1aa5a,'vine1')
 for j in range(25):
  x=u(-29,29);z=u(16,19);tree(x,1.4,z,u(5,9),j%3==1)
 group('Market')
 # Straw shade parasol in the market
 for x,z,s,co in [(-5.32,4.56,1.41,0xb24226),(6.27,4.71,1.33,0xf9a23d),(-19.21,4.9,1.79,0xc06b30)]:
  y=ground(x,z);beam((x,y,z),(x,y+2.52,z),.053,wood)
  for i in range(16):
   def rim(a):return(x+cos(a)*s,y+1.925,z+sin(a)*s)
   a=i*pi/8;b=(i+1)*pi/8;p=(x,y+2.49,z)
   face([rim(a),rim(b),p],shade(co,1 if i%2 else .85),'cloth')
   beam(p,rim(a),.019,0xffca74,'silk',4)
  hoop(x,y+2.48,z,[(0,.135),(.23,.061)],wood,'silk')
 group('Arena')
 for x in (10.15,19.85):
  for z in (-4.41,4.41):
   for j in range(3):block(x,1.45-.105*j,z,.235,.051,.24,gold)
 for j in range(4):
  x=9.1+j*.24
  block(x,.778+j*.161,-1.28,.257,.194,2.25,wood,'plank')
 group('Hull')
 for x0,z0 in [(-3.34,-30.85),(8.77,-24.45),(6.82,-31.97),(-2.48,-25.04)]:
  for i in range(17):
   x=x0+u(-1.72,1.72);z=z0+u(-.8,.8)
   flat(x,1.006,z,u(.23,1.63),u(.016,.057),choose([0x814e34,0xd09c61,0x784533]),'beam')
 for x in [-4.15,9.67]:
  for z in [-32.02,-23.96]:
   flat(x,1.02,z,1.45,1.31,0x654638,'plank')
   for i in range(9):flat(x-.61+i*.151,1.034,z,.08,1.14,0x312733)
   for a in [-1,1]:flat(x,1.041,z+a*.4,1.44,.079,0xcd9151)
 for x in [-12,-10.4,11,13,15]:
  for j in range(6):
   z=u(-30,-25)
   flat(x+u(-.62,.65),.018,z,u(.83,1.31),.46,0x58767a,'fleck')
def run():
 town();junk();trim()
 group('Water')
 flat(0,0,-16,160,160,0xffffff)
if __name__=='__main__':
 run();print(len(layers),len(lamps),sum(len(v[1])//3 for v in layers.values()))
