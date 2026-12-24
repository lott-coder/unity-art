from math import *
import random, numpy as np, os, sys, json, pickle
from functools import lru_cache
from pathlib import Path
from collections import defaultdict
random.seed(49)
R=random.uniform; pick=random.choice
gray='gray' in sys.argv
G=defaultdict(list); C=[]
def group(s):
 global name
 name=s
def basis(x=0,z=0,ang=0):
 global X,Z,a,b
 X,Z=x,z;a,b=round(cos(radians(ang)),9),round(sin(radians(ang)),9)
basis()
def P(x,y,z):return X+x*a-z*b,y,Z+x*b+z*a
def coll(x,y,z,w,h,l,r=0):
 C.append([name,*[round(i,5) for i in P(x,y,z)],w,h,l,-degrees(atan2(b,a)),r])
nav='263451';ink='192942';steel='396073';jade='287980';red='df5039';tile='ddc5a5';mist='e5e2d4';gold='ffb546';ivory='fff2d2';wood='904943';cream='fff6dd';pink='fc9182';hot='fff1a1';teal='46bcbd';dusk='6a657e'
@lru_cache(None)
def rgb(c):return tuple(bytes.fromhex(c))
@lru_cache(None)
def tone(c,k):return ''.join('%02x'%min(255,int(v*k)) for v in rgb(c))
solid=[(.966,.05)]*4; signs={}
def face(v,c,u=None,light=0):
 if isinstance(u,str):u=signs[u]
 if u is None:u=solid
 G[name].append((tuple(P(*p) for p in v),c,u[:len(v)],light))
def box(x,y,z,w,h,l,c,hit=False,light=0):
 if hit:coll(x,y,z,w,h,l)
 i,j=x-w*.5,x+w*.5;k,m=y-h*.5,y+h*.5; n,o=z-l*.5,z+l*.5
 q=[(i,k,n),(i,m,n),(j,m,n),(j,k,n),(i,k,o),(i,m,o),(j,m,o),(j,k,o)]
 for inds in ((0,1,2,3),(7,6,5,4),(4,5,1,0),(3,2,6,7),(1,5,6,2),(4,0,3,7)):
  face([q[t] for t in inds],c,light=light)
def front(x,y,z,w,h,c=cream,u=None,light=0):
 face([(x-w/2,y-h/2,z),(x-w/2,y+h/2,z),(x+w/2,y+h/2,z),(x+w/2,y-h/2,z)],c,u,light)
def floor(x,z,w,l,c,y=.008,u=None,light=0):
 face([(x-w/2,y,z-l/2),(x-w/2,y,z+l/2),(x+w/2,y,z+l/2),(x+w/2,y,z-l/2)],c,u,light)
def rod(p,q,r,c,n=7,t=None,light=0):
 x,y,z=p;i,j,k=q;v=i-x,j-y,k-z; le=hypot(*v)
 if le<1e-6:return
 u,w,f=[m/le for m in v];l=hypot(u,f)
 A,B,H=(f/l,0,-u/l) if l else (1,0,0)
 D,E,F=w*H-f*B,f*A-u*H,u*B-w*A
 def rim(x,y,z,r):
  return [(x+r*(A*cos(i*tau/n)+D*sin(i*tau/n)),y+r*(B*cos(i*tau/n)+E*sin(i*tau/n)),z+r*(H*cos(i*tau/n)+F*sin(i*tau/n))) for i in range(n)]
 lo=rim(*p,r);hi=rim(*q,r if t is None else t)
 for h in range(n):
  face([lo[h-1],lo[h],hi[h],hi[h-1]],c,light=light)
 for h in range(2,n):
  face([hi[0],hi[h-1],hi[h]],c,light=light);face([lo[0],lo[h],lo[h-1]],c,light=light)
def beam(p,q,w,h,c,light=0):
 x,y,z=p;i,j,k=q;d=hypot(i-x,k-z);m=(k-z)/d*w/2;l=(x-i)/d*w/2
 v=[(r+s*m,t+u*h/2,f+s*l) for r,t,f in (p,q) for s,u in ((-1,-1),(-1,1),(1,1),(1,-1))]
 for inds in ((0,1,2,3),(7,6,5,4),(4,5,1,0),(3,2,6,7),(1,5,6,2),(4,0,3,7)):
  face([v[t] for t in inds],c,light=light)
def walk():
 group('01_Paving')
 coll(2.5,-.22,21,71,.44,62)
 for z,l,c in [(1,22,'d4bc9e'),(18,12,'676379'),(38,28,'d4b09b')]:floor(2.5,z,100,l,c,0)
 for i in range(10):floor(0,12.64+1.19*i,6,.64,mist)
 group('02_Viaduct')
 box(0,7.35,-14,190,1.4,9,dusk)
 box(1,2.8,-11,25,5.6,2,steel,True)
 for x in range(-32,40,12):box(x,3.3,-12,1.25,6.6,1.6,nav,True)
 group('03_Tower')
 box(-6,3.95,4,1.9,7.9,1.9,steel,True)
 box(-6,9,4,2.45,2.45,2.45,red)
 box(0,.21,6,5.2,.42,.86,red,True)
 group('04_Market')
 for x in (-5.1,5.1):box(x,2.6,27,.48,5.2,.48,steel,True)
 box(0,5.1,27,10.5,1.2,.45,red)
 for i,(x,z,i,k,h) in enumerate(lots):box((x+i)*.5,h*.5,(z+k)*.5,i-x,h,k-z,'baa18b',True)
lots=[(-30,26,-20,49,8),(-13,28,-5.7,41,10),(5.7,32.8,27.75,42,9),(-20,49,22.5,57.8,8),(-28,-10,-19,9,6.97),(18,-10,28,4,8)]
rooms=[('Soda',-9.35,28,0,7.3,4.3,2),('Bakery',-5.7,34.5,90,4.4,7.3,4),('Books',-5.7,38.85,90,4.30,7.3,3),
 ('Ramen',5.7,35.1,-90,4.6,5.55,5),('Flower',5.7,39.7,-90,4.6,5.55,6),('Portrait',14,32.8,0,5.5,9.2,7),('Market',19.5,32.8,0,5.5,9.2,8),('Roast',25,32.8,0,5.5,9.2,12),
 ('Garage',-16,49,0,7,8.8,13),('Inn',-9,49,0,7,8.8,10),('Cinema',-2,49,0,7,8.8,9),('Vinyl',5,49,0,7,8.8,15),('Juice',12,49,0,7,8.8,2),('Film',19,49,0,7,8.8,7),
 ('Cafe',-19,4.3,90,9.4,9,12),('Local',-19,-5.14,90,9.48,9,8),('Hotel',18,-2.98,-90,13.96,10,10)]
def bridge():
 group('05_Footbridge')
 box(20,3.84,18,4,.48,24,jade,True)
 box(16.6,3.84,18,2.8,.48,6,jade,True)
 for z in [8,28]:
  beam((4.4,-.24,z),(18,3.84,z),4,.48,jade)
  coll(11.2+.24*.3/sqrt(1.09),1.8+(1-1/sqrt(1.09))*.24,z,13.6*sqrt(1.09),.48,4,degrees(atan(.3)))
  box(20,1.8,z,1.22,3.60,1.35,steel,True)
  if gray:
   for s in [-1,1]:beam((4.4,1.2,z+s*1.94),(18,5.28,z+s*1.94),.1,.12,red)
 if gray:
  for x in [18,22]:box(x,5.28,18,.1,.12,16,red)
def save():
 # store indexed polygons as a local exchange for Blender
 out={}
 for k,faces in G.items():
  n=np.array([len(f[0]) for f in faces],np.int32)
  pos=np.array([v for f in faces for v in f[0]],'f')
  uv=np.array([v for f in faces for v in f[2]],'f')
  color=np.array([(*rgb(c),round(255*light)) for _,c,_,light in faces],np.uint8)
  out[k]=(n,pos,uv,color)
 print(len(out),'meshes',sum((a[0]-2).sum() for a in out.values()),'tris',len(C),'colliders')
 pickle.dump(out,open('核验/data.bin','wb'),protocol=4)
 json.dump(C,open('核验/collision.json','w'),indent=1)
if gray:walk();bridge();save();quit()
signs=json.load(open('源件/uv.json'))
def panel(x,y,z,w,h,key,light=.46,col='ffffff'):
 front(x,y,z,w,h,col,key,light)
def disc(x,y,z,r,c,n=24):
 for i in range(n):
  f=i*tau/n;g=(i+1)*tau/n
  face([(x,y,z),(x+r*cos(g),y+r*sin(g),z),(x+r*cos(f),y+r*sin(f),z)],c)
def tileuv(w,l):
 return [(5,5),(5,5+l/5),(5+w/5,5+l/5),(5+w/5,5)]
def pave():
 group('01_Promenade');coll(0,-.29,15,68,.58,88)
 for z,l,c in [(1,22,'dabba9'),(41,34,'e2ab8e')]:
  floor(0,z,68,l,c,0,tileuv(68,l))
 floor(0,18,195,12,'635f72',0)
 floor(0,19,245,216,'655979',-.077)
 for z in (12,24):
  floor(0,z,128,.3,cream,.008)
  floor(0,z-(.25 if z<18 else -.25),128,.12,nav,.009)
  for x in range(-26,28,4):floor(x,z+(.35 if z<18 else -.35),1.3,.37,steel,.012,'grate')
  for s in [-1,1]:
   floor(s*14,z+(-1 if z<18 else 1),22,.29,gold,.012)
 for x in (-3.55,3.55):
  for z,l in [(2,20),(36.5,25)]:
   floor(x,z,.22,l,'bd7762',.009);floor(x+.16,z,.054,l,ivory,.01)
 for x in [-17.9,-14.6]:
  floor(x,37,.095,25,mist,.011)
 for j in range(10):
  z=12.68+j*1.182
  floor(0,z,5.9,.655,'fff7db',.015)
  floor(-16.4,z,3.4,.48,'f6ebdd',.015)
 for i in range(-14,15):
  if abs(i)>0 and i!=-3:floor(i*5.5,18,3.6,.135,'ffe2a5',.018)
 for x in [-4,4,-19,-13.65]:
  floor(x,21 if x in [-4,-19] else 15,.36,5.52,mist,.017)
 for s in [-1,1]:
  floor(0,18+s*3,158,.055,'998386',.01)
 for x,z in [(-5,14),(10,20),(-16,39),(2,44),(14,-3),(-11,-5),(2,9)]:
  for i in range(30):
   l,g=i*tau/30,(i+1)*tau/30
   face([(x,.023,z),(x+.36*cos(g),.023,z+.36*sin(g)),(x+.36*cos(l),.023,z+.36*sin(l))],nav)
  floor(x,z,.46,.46,steel,.024,'grate')
 for i in range(162):
  x=R(-21,21);z=R(-8,47);h=R(.04,.14)
  if 12<z<24:continue
  face([(x,.02,z),(x+h*.5,.021,z+h*.27),(x+h,.02,z-h*.14),(x+h*.4,.021,z-h*.31)],pick(['b26a45','d07d3e','eda550',gold]))
def railing(x,z,i,k,y,h,thick=True,hit=True):
 le=hypot(i-x,k-z);n=max(1,round(le/1.8));dh=h-y
 def pt(s,b):return x+(i-x)*s,y+dh*s+b,z+(k-z)*s
 for off,w,col in [(1.34,.109,red),(1.24,.056,ivory),(.13,.2,steel),(.59,.037,jade),(.87,.037,jade)]:
  beam(pt(0,off),pt(1,off),w,.15 if off<.2 else w,col)
 for m in range(n*5+1):
  if m%5 and not thick:continue
  ww=.103 if m%5==0 else .036
  box(*pt(m/(n*5),.67),ww,1.34,ww,steel if m%5 else jade)
 if hit:
  if abs(x-i)<.001:coll(x,y+.68,(z+k)/2,.16,1.38,le)
  else:coll((x+i)/2,(y+h)/2+.68,z,hypot(le,dh),1.36,.16,degrees(atan2(dh,i-x)) if dh else 0)
def overpass():
 bridge();group('05_Footbridge')
 for z in [8,28]:
  for s in [-1,1]:
   q=z+s*1.92
   railing(4.4,q,18,q,0,4.08)
   beam((4.4,-.164,q),(18,3.916,q),.23,.22,cream)
   beam((4.4,-.32,q),(18,3.76,q),.19,.09,red)
   beam((4.4,.018,z+s*1.45),(18,4.098,z+s*1.45),.092,.016,gold)
   beam((4.4,.016,z+s*1.31),(18,4.096,z+s*1.31),.038,.014,cream)
  # solid plinth below the inclined deck and slatted flank
  for q in [z-1.82,z+1.82]:
   beam((4.48,-1.94,q),(17.96,2.104,q),.13,3.84,steel)
   for j in range(19):
    x=8.1+j*.52;h=(x-4.4)*.30-.28
    box(x,h/2,q,.17,h,.21,'73969b')
  box(17.91,1.8,z,.19,3.6,3.68,steel)
  for j in range(16):
   x=4.4+13.6*(j+.5)/16;h=max(.05,(x-4.4)*.3-.195)
   coll(x,h/2-.03,z,.85,h,3.66)
  for i in range(21):
   x=4.47+i*.65; y=(x-4.4)*.3
   box(x,y+.009,z,.029,.011,3.7,ivory if i in [0,1,2,18,19,20] else '71a4a0')
  box(20,3.37,z,2.84,.51,2.12,mist)
  box(20,.25,z,1.6,.5,1.58,steel,True)
  for edge in (-.38,.38):box(20+edge,1.88,z,.13,2.91,1.39,ivory)
  for x in (18.46,21.56):box(x,3.46,z,.3,.39,3.76,nav)
  railing(18,6.08 if z==8 else 29.92,21.92,6.08 if z==8 else 29.92,4.08,4.08)
 for xx,p,q in [(21.92,6.08,29.92),(18.08,9.92,15.07),(18.08,20.93,26.08),(15.28,15.07,20.93)]:
  railing(xx,p,xx,q,4.08,4.08)
  box(xx,3.901,(p+q)*.5,.23,.18,q-p,ivory)
 for z in [15.07,20.93]:
  railing(15.28,z,18.08,z,4.08,4.08)
  beam((18.87,3.3,z),(15.34,3.73,z),.2,.24,nav)
 for x in (18.6,21.4):
  box(x,3.34,18,.34,.54,16,steel)
  box(x,3.14,18,.57,.094,16,nav)
  floor(x,18,.102,23.8,gold,4.096)
 for z in np.arange(6.5,30,.83):
  floor(20,z,3.91,.025,'478d90',4.091)
 # inset bow truss on the street side
 for j in range(18):
  z=9+j;h=4.19+1.01*sin(j*pi/18);H=4.19+1.01*sin((j+1)*pi/18)
  beam((21.88,h,z),(21.88,H,z+1),.158,.14,red)
  if h>4.52:box(21.88,(h+4.28)/2,z,.054,h-4.28,.054,ivory)
 for z in [7,13,23,29]:
  rod((21.78,4,z),(21.78,7.8,z),.078,nav)
  beam((21.78,7.7,z),(20.78,7.91,z),.2,.115,nav)
  box(20.9,7.77,z,.49,.09,.22,hot,light=.9)
def clock():
 group('02_SunsetClock')
 basis(-6,4);box(0,3.98,0,1.9,7.96,1.9,jade,True)
 for y,w,h,c in [(.24,2.48,.48,nav),(.5,2.31,.14,tile),(.69,2.09,.22,red),(7.42,2.18,.24,red),(7.6,2.49,.15,gold),(7.72,2.64,.11,nav),(9,2.46,2.5,red),(10.24,2.77,.16,nav),(10.35,2.98,.11,gold),(10.47,2.82,.15,steel)]:
  box(0,y,0,w,h,w,c)
 coll(0,.31,0,2.48,.62,2.48)
 for angle in [0,90,180,270]:
  basis(-6,4,angle)
  for x in [-.78,0,.78]:
   box(x,4,-.963,.125,6.51,.105,ivory)
   box(x,1.05,-1,.205,.66,.145,gold)
  for x in [-.384,.384]:
   box(x,4.5,-.964,.26,5.34,.07,nav)
   box(x,5.4,-1.002,.09,3.37,.035,hot,light=.58)
  box(0,9,-1.24,2.28,2.28,.13,nav)
  panel(0,9,-1.312,2.19,2.19,'clock',.8)
  face([(-1.4,10.54,-1.4),(-.15,11.64,-.15),(.15,11.64,-.15),(1.4,10.54,-1.4)],jade)
  rod((-1.4,10.54,-1.4),(-.12,11.64,-.12),.052,nav)
  for i in range(4):
   a=1.4-i*.26
   box(0,10.54+i*.227,-a,a*1.96,.044,.075,steel)
 rod((0,11.58,0),(0,12.6,0),.12,gold,t=.025)
 rod((0,11.58,0),(0,11.94,0),.24,red,8,.15)
 basis()
 group('03_BlossomShortcut')
 box(0,.19,6,5.2,.38,.86,'b45035')
 coll(0,.21,6,5.2,.42,.86)
 for j in range(16):box(-2.438+j*.325,.2,6,.31,.25,.895,'d8744a')
 for z in [5.611,6.389]:box(0,.382,z,5.25,.076,.14,ivory)
 for x in [-2.52,2.52]:box(x,.382,6,.21,.076,.68,ivory)
 for i in range(115):
  x=R(-2.37,2.37);z=R(5.76,6.24)
  bush(x,.394,z,R(.08,.15),.091,pick(['69933f','85aa34','44805c']))
  if i%2:flower(x,.52,z,.067)
def gate():
 group('04_SeaBreeze')
 for x in [-5.1,5.1]:
  box(x,2.65,27,.52,5.3,.52,jade,True)
  for y,w,h,c in [(.4,.76,.8,steel),(.88,.64,.1,gold),(4.6,.68,.22,red),(5,.86,.48,ivory),(5.52,.7,.51,red)]:
   box(x,y,27,w,h,w,c)
  box(x,2.66,26.726,.27,3.2,.044,cream)
  panel(x,2.78,26.691,.32,1.4,'v11')
  for i in [-1,1]:rod((x,5.8,27+i*.18),(x,6.35,27+i*.18),.045,steel)
 for i in range(24):
  x=-5.1+i*.425;h=5.5+2.26*sin(pi*i/24);H=5.5+2.26*sin(pi*(i+1)/24)
  beam((x,h,27),(x+.425,H,27),.34,.31,red)
  beam((x,h+.22,27),(x+.425,H+.22,27),.14,.095,gold)
  if 4<i<20:
   rod((x,5.93,27),(x,h,27),.031,steel)
  box(x,h,26.809,.081,.081,.047,hot,light=.97)
 box(0,5.35,27,9.9,.23,.24,nav)
 box(0,5.51,27,6.39,1.85,.49,nav)
 box(0,5.51,27,6.25,1.72,.52,gold)
 for ang in (0,180):
  basis(0,27,ang);panel(0,5.51,-.271,6.08,1.58,'0',.61)
  for x in [-4.15,4.15]:
   rod((x,4.75,0),(x,5.74,0),.285,red,10)
   for y in [4.71,5.75]:rod((x,y-.04,0),(x,y+.04,0),.26,nav,10)
   for y in [4.84,5.59]:rod((x,y,0),(x,y+.068,0),.29,gold,10,light=.62)
 basis()
def bush(x,y,z,w,h,c,n=7):
 points=[]
 for j in range(n):
  t=tau*j/n;r=w*R(.79,1.12)
  points.append((x+r*cos(t),y+h*R(-.33,.28),z+r*sin(t)))
 for j,p in enumerate(points):
  q=points[j-1]
  face([q,(x,y+h,z),p],tone(c,round(R(.85,1.29),1)))
  face([p,(x,y-h*.84,z),q],tone(c,.77))
def flower(x,y,z,r):
 c=pick(['e84b4f','ff8492','ffbd31','ffefae','fff6f5'])
 for j in range(5):
  u=j*tau/5;v=(j+1)*tau/5
  face([(x,y,z),(x+r*cos(u),y+r*.38,z+r*sin(u)),(x+r*1.25*cos(u+.5),y+r*.58,z+r*1.25*sin(u+.5)),(x+r*cos(v),y+r*.41,z+r*sin(v))],c,light=.42)
 bush(x,y+.023,z,.024,.023,gold,4)
def pot(x,z,r=.34):
 rod((x,0,z),(x,r*1.38,z),r*.66,pick([red,tile,wood,steel]),9,r)
 rod((x,r*1.24,z),(x,r*1.44,z),r*1.04,tile,9)
 for i in range(6):
  a=x+R(-.69,.69)*r;b=z+R(-.69,.69)*r;y=R(1.42,2.02)*r
  bush(a,y,b,r*.6,r*.81,pick(['448551','829d40','206953']),5)
  if i%2:flower(a,y+r*.7,b,r*.34)
 coll(x,r*.79,z,r*1.8,r*1.58,r*1.8)
def tree(x,z,size=1,orange=False):
 group('14_Ginkgo')
 box(x,.18,z,2.12,.36,2.12,'b67855',True)
 box(x,.36,z,2.22,.105,2.22,tile);box(x,.42,z,1.92,.025,1.92,'684738')
 coll(x,1.93,z,.52,3.85,.52)
 rod((x,.4,z),(x+.16,4.8*size,z),.31,wood,8,.092)
 for j in range(9):
  a=j*2.4;w=R(.86,1.83)*size if j else .06
  X=x+w*cos(a);Z=z+w*sin(a);y=(R(4.2,5.7) if j else 6.65)*size
  rod((x+.09,size*R(2.3,3.8),z),(X,y,Z),.13,'5c3b41',6,.038)
  col=pick(['e88e13','fdac21','e2771d','b8681d','eda125'] if orange else ['688a34','488449','93a82f','316655','b2b735'])
  bush(X,y,Z,1.38*size,1.27*size,col,8)
  for k in range(20):
   t=k*2.4;r=R(.67,1.51)*size;Y=y+R(-.89,.82)*size
   X1=X+cos(t)*r;Z1=Z+sin(t)*r;f=R(.23,.61)*size
   hue=tone(col,pick([.7,.96,1.17,1.31]))
   bush(X1,Y,Z1,f,f*.78,hue,5)
   for l in range(5):
    u=X1+R(-f,f);v=Z1+R(-f,f);b=Y+R(-f,f)
    r1=R(-.25,.25);r2=R(-.26,.26);r3=R(-.18,.17)
    face([(u-r1,b,v-r2),(u-r2*.4,b+r3+.09,v+r1*.4),(u+r1,b+r3,v+r2),(u+r2*.4,b-.065,v-r1*.4)],tone(hue,1.32),light=.24)
def sofa(x,z,angle):
 group('15_Furniture');basis(x,z,angle)
 coll(0,.46,0,2.28,.92,.66)
 for x in [-.92,.92]:
  box(x,.22,0,.115,.44,.54,nav)
  box(x,.65,.256,.072,.76,.079,nav)
 for j in range(4):box(0,.456,-.229+j*.148,2.32,.073,.13,'be6744')
 for j in range(3):box(0,.65+j*.146,.19,2.32,.128,.064,'dc8052')
 basis()
def vending(x,z):
 box(x,.96,z,1.14,1.92,.81,pick([ivory,red,teal]),True)
 box(x,1.21,z-.419,1.02,1.22,.057,nav)
 panel(x,1.36,z-.46,.96,.79,'w6',.85)
 front(x-.14,.34,z-.408,.63,.25,nav)
 for i in range(9):box(x-.44+i*.107,.902,z-.463,.075,.04,.03,hot,light=.9)
 box(x+.29,.71,z-.47,.21,.12,.04,steel)
def shop(x,z,a,w,idx):
 group('Store_'+str(idx)+'_'+str(x)+'_'+str(z))
 basis(x,z,a)
 col=[red,nav,tile,teal,red,nav,jade,steel,teal,red,nav,jade,'b96d4a',nav,red,red][idx]
 entry(w,col,idx)
 top=3.72
 box(0,top,-.3,w-.08,1.02,.46,col)
 panel(0,top,-.541,w-.23,.92,str(idx),.69)
 # tailored valance, striped canopy
 n=13 if w<6 else 17
 for i in range(n):
  l=-w*.5+i*w/n;r=l+w/n;c=col if i%2==0 or idx in [8,9,3,11] else ivory
  face([(l,2.71,-1.24),(l,3.19,-.08),(r,3.19,-.08),(r,2.71,-1.24)],c)
  front((l+r)*.5,2.605,-1.24,w/n,.218,c)
  if idx%2==0:
   face([(l,2.51,-1.24),(r,2.51,-1.24),((l+r)/2,2.41,-1.24)],c)
 for i in [-1,1]:
  rod((i*w*.45,2.23,-.21),(i*w*.45,2.71,-1.24),.029,nav)
 box(0,2.72,-1.21,w,.068,.087,cream)
 coll(0,2.92,-.74,w-.08,.57,.95)
 if idx in [2,4,6,8,12,15]:
  pot(-w*.4,-.67,.385);pot(-w*.34,-.92,.215)
  if idx==6:pot(w*.39,-.45,.27)
 if idx%2:
  x=w*.395
  box(x,.55,-1.05,.61,1.11,.22,wood,True)
  panel(x,.61,-1.174,.51,.8,'post'+str(idx%4))
 if idx in [3,4,5,7,12]:
  box(w*.34,5.56,-.46,.57,2.63,.63,nav)
  panel(w*.34,5.56,-.79,.5,2.55,'v'+str({3:1,4:2,5:3,7:5,8:10,12:9}[idx]),.54)
 basis()
def facade(x,z,ang,w,h,id,back=False):
 basis(x,z,ang)
 n=max(2,int(w/2.34))
 for j in range(int((h-4)/2.75)):
  y=5.68+j*2.78
  box(0,y-1.21,-.115,w,.17,.28,ivory if j%2 else steel)
  for i in range(n):
   x=-w/2+w/n*(i+.5);u=w/n*.77
   box(x,y,-.083,u+.17,1.83,.197,nav)
   panel(x,y,-.191,u,1.68,pick(['w0','w1','w0','w2','w3']),.44)
   box(x,y-.92,-.22,u+.26,.11,.5,tile)
   if (i+j+id)%4==1:
    box(x+.23,y-.55,-.42,.87,.68,.52,mist)
    panel(x+.075,y-.55,-.687,.53,.54,'duct')
    panel(x+.48,y-.55,-.69,.18,.41,'grate')
  if (id+j)%3==0:
   box(0,y-.77,-.515,w*.94,.54,.12,steel)
   for q in range(n*4):
    box((q/(n*4)-.5)*w*.94,y-.31,-.52,.037,.49,.069,nav)
   box(0,y-.08,-.52,w*.95,.059,.09,nav)
 x=w/2-.14
 rod((x,.08,-.135),(x,h,-.135),.086,dusk)
 for j in range(int(h/2)):rod((x,j*2+.23,-.135),(x,j*2+.32,-.135),.11,nav)
 if back:
  box(0,1.98,-.044,w,3.96,.098,'957471')
  for i in range(n):
   k=(i+.5)*w/n-w/2
   if i%2:
    panel(k,1.41,-.12,w/n*.92,2.84,'shutter',.06)
    box(k,2.89,-.25,w/n,.19,.5,nav)
    box(k,2.811,-.42,.83,.05,.11,hot,light=.96)
   else:
    panel(k,2.34,-.107,1.45,.91,'grate')
    for j in range(2):
     panel(k-.28+j*.53,1.16,-.119,.47,.79,'post'+str((id+i+j)%4))
    box(k,3.78,-.34,1.3,.88,.65,tile)
    panel(k-.14,3.78,-.675,.78,.77,'duct')
    panel(k+.43,3.78,-.675,.22,.63,'grate')
  for y in [.47,.61,3.2]:box(0,y,-.16,w,.069,.086,nav)
 basis()
def city():
 for j,(x,z,r,k,h) in enumerate(lots):
  group('Block_'+str(j));w=r-x;l=k-z;X=(x+r)/2;Z=(z+k)/2
  base=0 if j==0 else 3.94
  box(X,(h+base)/2,Z,w,h-base,l,['be8366','f6d1a7','eca369','f0bc8b','d6896f','dba899'][j],True)
  box(X,h,Z,w+.38,.29,l+.38,steel)
  box(X,h+.21,Z,w+.12,.16,l+.12,mist)
  box(X+.45,h+1.33,Z,w*.37,2.21,l*.48,'ae7b71')
  for i in range(2):
   xx=X-w*.25+i*2
   rod((xx,h+.12,Z-1.05),(xx,h+2.31,Z-1.05),.8,mist,12)
   for y in [.75,1.59,2.21]:rod((xx,h+y,Z-1.05),(xx,h+y+.069,Z-1.05),.825,steel,12)
  # all visible returns
  if j in [0,1,2,3]:facade(X,z,0,w,h,j,j==0)
  if j in [1,2,4,5]:facade(X,k,180,w,h,j+2,j in [1,2])
  if j in [0,1,4]:facade(r,Z,90,l,h,j+1,j==0)
  if j in [1,2,5]:facade(x,Z,-90,l,h,j+3,False)
 for key,x,z,angle,w,d,idx in rooms:
  shop(x,z,angle,w-.055,idx)
 group('10_Yard')
 for x,z,a in [(-19.32,32,90),(-19.32,33.32,90),(-10.33,41.65,180),(8.37,42.65,180),(9.65,42.65,180)]:
  basis(x,z,a);vending(0,0)
 basis()
 for x,z in [(-19,37),(-19,38),(-18.6,38.7),(-13.9,30),(-13.8,31.45),(5,42.76),(-4.8,48)]:pot(x,z,.42)
 for z in [34,31.5]:
  basis(-13.64,z,-90)
  for i in range(2):
   box(0,.43+i*.71,0,1,.7,.84,steel,True)
   panel(0,.43+i*.71,-.44,.91,.56,'grate')
   box(0,.79+i*.71,0,1.035,.081,.874,nav)
 basis()
def skyline():
 group('Sky');n=96
 for i in range(n):
  for j in range(-12,12):
   def v(i,j):
    a=i*tau/n;b=j*pi/24
    return 235*cos(a)*cos(b),235*sin(b),20+235*sin(a)*cos(b)
   ps=[(i,j),(i,j+1),(i+1,j+1),(i+1,j)]
   if j==-12:ps.pop()
   if j==11:ps.pop(2)
   face([v(*p) for p in ps],ivory,[(u/n,.5+t/24) for u,t in ps],1)
 for i in range(92):
  ang=i*2.4;d=R(51,111);x=cos(ang)*d;z=sin(ang)*d+19
  if abs(z-18)<16 or z>35 and abs(x)<40 or z<0 and x<-12:continue
  group('Distant_'+str(i%4))
  w=R(5,16);h=R(8,24)+(d-51)*.27
  if abs(z-18)<5:h*=.58
  c=pick(['a88190','7d82a6','5f789a','a19aaf','77759b','ebbc9a'])
  box(x,h/2,z,w,h,w,c)
  box(x,h+.36,z,w*.68,.93,w*.68,steel)
  if i%2:rod((x,h,z),(x,h+R(2,9),z),.09,nav,4)
  for a in ([0] if z>19 else [180])+([90] if x<0 else [-90]):
   basis(x,z,a)
   for j in range(int(h/3)):
    front(0,1.5+j*3,-w/2-.067,w*.94,1.71,pick([nav,steel,dusk,'e3a688']))
    if i%3:
     front((-.3 if j%2 else .2)*w,1.5+j*3,-w/2-.09,w*.22,1.47,pick([ivory,gold,'a3a9bc']),light=.51)
   for j in range(int(w/2)):
    front(j*2-w*.45,h/2,-w*.5-.113,.28,h,c)
  basis()
def grove():
 for x,z,s,y in [(-13.6,6.6,1.04,True),(-14,-3,.88,False),(13,.45,1.17,True),(9,4,.69,False),(-11.34,25,.77,False),(-3.35,44.6,1,True),(14,45,.79,False),(-26,11,1.2,True),(29.75,8.21,1.16,False)]:
  tree(x,z,s,y)
 for q in [(-13.6,4.90,0),(10,.42,-90),(-13.34,-1,180),(-1.4,44.6,90),(12.2,45,-90)]:sofa(*q)

def station():
 group('06_Railway')
 # girder and paired box stringers
 for z in [-10.4,-15.2]:
  box(0,6.33,z,188,.97,.81,steel)
  for y in [5.87,6.77]:box(0,y,z,188,.13,1.28,nav)
  box(0,7.04,z,188,.45,5.15,tile)
  for j in range(-40,41,2):box(j,6.33,z+.48,.09,.94,.16,'7ca2a5')
 for x in [-51,-39,-27,-15,-5.8,6,21,33,45,57]:
  for z in [-11.32,-15.77]:
   box(x,2.61,z,1.56,5.24,1.65,'aea1a3',True)
   box(x,4.85,z,2.23,.93,2.3,tile)
   box(x,5.52,z,3.79,.63,3.35,steel)
   box(x,1,z,1.73,2,1.85,'837a7f')
   for k in [-1,1]:beam((x,3.54,z),(x+k*2.08,5.54,z),1.46,.85,'c5917d')
  box(x,5.73,-13.30,1,1.03,7.68,nav)
 for x in range(-60,64,8):
  box(x,8.95,-9.56,.142,4.02,.145,steel)
  box(x,11.24,-13,.156,.19,8.89,steel)
  beam((x,10.24,-9.56),(x,11.26,-10.96),.113,.137,steel)
  for z in [-10.47,-13.52,-15.69]:
   rod((x,11.24,z),(x,10.92,z),.065,nav)
 for z in [-10.47,-13.52,-15.69]:
  rod((-89,10.92,z),(89,10.92,z),.026,ink,4)
 for x in range(-31,34,2):
  box(x,7.74,-8.79,.076,1.19,.087,steel)
 for h in [7.37,7.73,8.23]:box(0,h,-8.76,181,.07,.084,steel)
 for z in [-11,-12.6]:box(0,7.31,z,182,.16,.13,nav)
 # train at platform
 group('07_Local')
 for X in [-33,-17.78,-2.56,12.66]:
  box(X,8.94,-11.95,14.85,2.66,3.04,ivory)
  box(X,7.6,-11.95,14.3,.39,2.55,nav)
  box(X,10.27,-11.95,14.82,.212,2.9,steel)
  box(X,10.58,-12,6,.47,2.1,'819395')
  for y,h,col in [(7.87,.46,jade),(8.38,.16,red),(9.99,.095,jade)]:
   box(X,y,-10.39,14.84,h,.09,col)
  basis(X,-10.4,180)
  for j in range(-5,6):
   xx=j*1.311
   if j in [-3,0,3]:
    box(xx,8.84,0,1.29,2.45,.16,steel)
    for s in [-.303,.303]:
     front(xx+s,8.84,-.085,.58,2.37,mist)
     panel(xx+s,9.2,-.098,.44,.89,'w2',.57)
   else:
    box(xx,9.21,0,1.19,1.28,.121,nav)
    panel(xx,9.21,-.072,1.09,1.12,'w2' if j%2 else 'w0',.62)
  basis()
 box(20.131,9.2,-11.93,.085,1.23,2.69,nav)
 for z in [-13,-10.89]:box(20.21,8.24,z,.077,.26,.48,hot,light=.96)
 group('08_NorthExit');basis(0,-9.75,180)
 box(0,4.99,.54,15.94,1.34,1.08,'875c55')
 box(0,4.92,-.23,16.13,1.29,.71,tile)
 box(0,4.03,-.83,17.88,.236,2.88,steel)
 box(0,3.87,-2.24,18.03,.34,.156,jade)
 box(0,3.99,-2.33,18.055,.072,.036,ivory)
 box(0,4.95,-.691,7.61,1.64,.25,nav)
 panel(0,4.95,-.824,7.46,1.51,'1',.84)
 for x in [-6,-2,2,6]:
  box(x,1.92,-.33,.46,3.85,.94,'b85940',True)
  box(x,.43,-.362,.61,.86,1.01,steel)
  box(x,3.83,-1.87,2.39,.057,.245,hot,light=.98)
 for j in range(-4,4):
  if j in [-3,2,-1,0]:continue
  x=(j+.5)*2
  panel(x,1.84,-.012,1.91,3.63,'w1',.37)
  for i in [-.903,0,.903]:box(x+i,1.64,-.091,.054,3.27,.104,steel)
  box(x,1.23,-.085,1.94,.29,.053,jade)
  box(x,1.13,-.111,1.97,.05,.054,ivory)
 for s in [-1,1]:
  box(s*4,1.74,-.17,3.49,3.38,.4,steel,True)
  panel(s*4,2.36,-.385,3.17,1.98,'map')
  for j in [-1,0,1]:
   x=s*4+j*1
   box(x,.76,-.52,.92,1.48,.87,nav,True)
   front(x,1.13,-.965,.73,.45,teal,light=.68)
   box(x,.68,-.97,.46,.091,.032,ivory)
  box(s*7,2.91,-.17,1.35,.49,.41,nav)
  panel(s*7,2.91,-.39,1.32,.44,'11')
 for u in [-7,7]:coll(u,1.87,0,2,3.74,.19)
 for x in [-9.2,9.36,10.56]:vending(x,-.97)
 basis()
 for j in range(15):floor(0,-9+j*.425,3.94 if j<5 else .39,.34,'db9927',.016)
 for x in [-7.87,7.87]:
  for j in range(4):floor(x,-8+j*1.7,.58,1.36,steel,.016,'grate')
def limits():
 group('09_Works')
 for x in [-13.65,13.15]:
  railing(x-5.5,-9.81,x+5.5,-9.81,0,0,True,False)
  box(x,.53,-9.85,10.72,1.06,.28,steel)
  coll(x,.83,-9.84,11.4,1.66,.31)
  for j in range(11):
   u=x-5+j*.96
   bush(u,1.01,-9.89,.78,.58,pick(['657233','405f55','999025']))
def street():
 group('11_Catenary')
 # aerial service lines over the side alleys
 for x,z0,z1,h in [(-18.46,10.9,46.8,8.13),(3.56,30.5,47,8.71),(-4.34,29,45,8.6)]:
  for u in [z0,(z0+z1)*.5,z1]:
   rod((x,0,u),(x,h+.52,u),.138,dusk,8,.098)
   coll(x,h/2,u,.27,h,.27)
   for y in [h,h-.74]:
    box(x,y,u,1.94,.105,.16,nav)
    for j in [-.78,0,.78]:rod((x+j,y,u),(x+j,y+.27,u),.063,steel,6)
   rod((x,.51,u),(x,1.53,u),.147,nav)
   for y in [.58,.87,1.16]:rod((x,y,u),(x,y+.145,u),.151,gold)
  for offset in [-.78,0,.78,.36]:
   H=h+(.22 if offset!=.36 else -.59)
   for j in range(24):
    l=(z1-z0)/24
    rod((x+offset,H-.71*abs(sin(j*pi/12)),z0+j*l),(x+offset,H-.71*abs(sin((j+1)*pi/12)),z0+(j+1)*l),.021,ink,4)
 for s in [-1,1]:
  for x,z in [(-5.07,11),(-13.99,25.42)] if s==-1 else [(6.08,25),(11.6,11)]:
   rod((x,0,z),(x,5.66,z),.114,nav,9,.08);coll(x,2.86,z,.27,5.72,.27)
   rod((x,.03,z),(x,.59,z),.213,steel,8,.145)
   if x==6.08:s=-1
   beam((x,5.28,z),(x-s*1.54,5.59,z),.16,.124,steel)
   box(x-s*1.49,5.55,z,.74,.16,.39,nav)
   box(x-s*1.49,5.46,z,.59,.095,.264,hot,light=.88)
 for z in [11.38,24.62]:
  for x in [-11.7,-10.1,-8.5,-6.9,7,8.6,10.2]:
   rod((x,.01,z),(x,.82,z),.088,steel,8)
   rod((x,.66,z),(x,.76,z),.094,gold,8,light=.46)
   coll(x,.41,z,.18,.82,.18)
 group('12_Bunting')
 for z in [31.5,38.4,41]:
  for j in range(20):
   x=-5.7+j*.57;y=5.26-.87*sin(j*pi/20);h=5.26-.87*sin((j+1)*pi/20)
   rod((x,y,z),(x+.57,h,z),.019,ink,4)
   face([(x,y,z),(x+.49,h,z),(x+.27,h-.57,z+.11)],pick([red,teal,gold,ivory]),light=.23)
 # corner cinema roof trim and vertical blade
 basis(-2,49)
 for j in range(3):box(0,3.85+j*.17,-1.42,7.11,.128,.41,[red,hot,red][j],light=.76)
 box(2.77,6.65,-.64,1.45,5.53,1.03,red)
 panel(2.77,6.65,-1.165,1.28,5.36,'v8',.71)
 for j in range(3):
  box(-2.53+j*1.74,6.06,-.51,1.68,2.63,.45,nav)
  panel(-2.53+j*1.74,6.06,-.743,1.54,2.42,'post'+str(3-j),.56)
 basis()
 group('13_Hotel')
 for x,z,w in [(-9,31,5.7),(11,35,7.81)]:
  for u in [x-w*.4,x+w*.4]:box(u,11.77,z,.15,4.2,.14,nav)
  box(x,13.11,z,w,2.31,.46,nav)
  panel(x,13.11,z-.25,w-.24,2.05,'10' if x<0 else '7')
 # behind shop lane
 for x in [7,13,18]:
  box(x,2.01,42.52,1.58,.52,.32,jade)
  basis(x,42.693,180);panel(0,2.01,0,1.51,.43,'11');basis()
 basis()
def bicycle(x,z,angle,c):
 group('16_Parking');basis(x,z,angle);coll(0,.5,0,1.89,1,.51)
 for x in [-.617,.617]:
  for i in range(24):
   p=(x+.326*cos(i*pi/12),.356+.326*sin(i*pi/12),0)
   q=(x+.326*cos((i+1)*pi/12),.356+.326*sin((i+1)*pi/12),0)
   rod(p,q,.031,ink,5)
   if i%2==0:rod(p,(x,.356,0),.007,mist,3)
  rod((x,.356,-.06),(x,.356,.061),.044,steel,6)
 for p,q in [((-.617,.35,0),(-.23,.83,0)),((-.617,.35,0),(0,.28,0)),((0,.28,0),(-.23,.92,0)),((0,.28,0),(.421,.83,0)),((-.22,.8,0),(.421,.83,0)),((.617,.35,0),(.36,1.01,0))]:
  rod(p,q,.025,c,6)
 rod((.35,1,-.287),(.35,1,.287),.024,ink,7)
 box(-.225,.93,0,.3,.095,.166,wood)
 box(.68,.93,0,.321,.304,.35,steel)
 panel(.68,.93,-.179,.307,.27,'grate')
 disc(0,.29,-.042,.112,nav)
 rod((0,.29,-.06),(.09,.19,-.08),.017,mist)
 basis()
def enrich():
 for i,(x,z) in enumerate([(-19.28,28.12),(-19.28,30.18),(-12.17,41.81),(13,42.8),(-11.9,-8.46)]):
  bicycle(x,z,90 if i<2 else 0,[red,teal,cream,red,teal][i])
 group('17_Shortcut')
 # Western light string appears between roofs just above the second crossing
 for z in (27.55,36.64):
  for i in range(14):
   x=-20+i*.5;h=4.58-.79*sin(i*pi/14);H=4.58-.79*sin((i+1)*pi/14)
   rod((x,h,z),(x+.5,H,z),.018,ink,4)
   if i%2==1:
    rod((x,h-.58,z),(x,h,z),.035,nav)
    rod((x,h-.51,z),(x,h-.19,z),.186,red if i%4==1 else gold,9,.195,.81)
    for u in [.13,.53]:rod((x,h-u-.039,z),(x,h-u+.02,z),.137,steel)
 for x in [-19.91,-13.12]:
  box(x,2.44,27.55,.17,4.88,.15,steel,True)
  box(x,3.09,27.55,.48,1.58,.33,nav)
  panel(x,3.09,27.375,.45,1.48,'v11',.7)
 # sightline to distant elevated uptown tracks
 group('18_Afterglow')
 for s in [-1,1]:
  for x in [42,67,91]:
   for z in [10,26]:
    box(s*x,3,z,1.24,6,1.28,'916471')
    box(s*x,5.64,z,2.86,.83,3.32,steel)
   box(s*x,6.48,18,4.15,1.09,76,'835464')
   for j in range(-12,33,4):
    box(s*x,7.47,j,.17,.93,.14,steel)
   box(s*x,7.91,12,.12,.11,56,nav)
  for i in range(18):
   z=R(-15,55);w=R(4,10);x=R(111,124)
   box(x*s,5,z,w,R(14,27),w,pick([nav,steel,dusk]))
  for j in range(7):
   x=s*(27+6*j);rod((x,0,12.53),(x,6.3,12.53),.085,steel,5)
   box(x,6.27,13.27,.22,.19,1.7,nav)
   box(x,6.14,13.72,.16,.13,.59,hot,light=.84)
 for j in range(18):
  x=R(-120,120);z=R(-124,-81)
  box(x,4,z,11,R(14,43),10,dusk)
 # Warm ticket-office light, door rail and individual station lane separators
 group('19_TicketRails')
 for x in [-1.87,1.87]:
  for z in [-8.61,-7.09]:
   rod((x,0,z),(x,.94,z),.073,steel)
   rod((x,.86,z),(x,.96,z),.081,gold)
  rod((x,.83,-8.61),(x,.83,-7.09),.052,steel)
  coll(x,.47,-7.85,.15,.94,1.62)
 for i in range(3):
  box(11.75,8.21-i*.2,32.756,10,.085,.097,cream if i else jade)
 for x,z in [(-17.40,6.62),(-17.5,7.5),(12.6,-6.5)]:
  pot(x,z,.51)
signs.update(json.load(open('源件/inside.json')))
def reverse(x,y,z,w,h,key,light=.62):
 u=signs[key]
 front(x,y,z,w,h,'ffffff',[u[3],u[2],u[1],u[0]],light)
def entry(w,col,idx,back=False):
 # clear, open centre bay and deeply recessed shop windows
 gap=min(3.1,w*.49);span=(w-gap)*.5
 for s in [-1,1]:
  X=s*(w+gap)*.25
  box(X,.226,0,span,.452,.24,col)
  box(X,.475,0,span+.04,.081,.39,tile)
  coll(X,1.64,0,span,3.28,.178)
  for t in [gap/2,w/2-.063]:
   box(s*t,1.62,0,.133,3.24,.22,nav)
  box(s*gap*.5,1.5,-.134,.061,3,.049,'ffd398',light=.86)
  for y in [2.5,2.88]:box(X,y,0,span,.067,.163,col)
  if span>1.8:box(X,1.51,0,.061,2.08,.122,steel)
  if s<0 and span>.82:
   panel(X,2,-.088,.46,.685,'post'+str(idx%4))
   reverse(X,2,.088,.46,.685,'post'+str(idx%4))
  if not back:box(X,2.84,-.17,span,.088,.23,hot,light=.96)
 box(0,3.396,0,w,1.142,.21,col,True)
 box(0,2.83,-.026,gap+.24,.115,.28,ivory)
 panel(0,2.967,-.153,1.57,.393,'dir0' if not back else 'dir5',.91)
 reverse(0,3.004,.132,1.66,.44,'dir1',.87)
 for q in [.07,.42]:floor(0,q,gap,.088,gold,.042)
 floor(0,.651,gap,.465,nav,.044)
 for k in range(10):floor(0,.452+k*.046,gap-.14,.017,steel,.05)
def windowwall(x,z,ang,w,h=3.92,sill=.61):
 basis(x,z,ang)
 box(0,sill/2,0,w,sill,.19,jade)
 box(0,sill,0,w,.11,.34,tile)
 coll(0,h/2,0,w,h,.16)
 box(0,h-.315,0,w,.63,.185,steel)
 for i in range(int(w/1.9)+2):
  X=(i/(int(w/1.9)+1)-.5)*w
  box(X,h/2,0,.112,h,.24,nav)
 box(0,2.66,0,w,.065,.15,nav)
 box(0,3.19,-.054,w,.098,.29,'ffc876',light=.73)
 basis()
def insideLamp(x,y,z,r,c='ffdb98',power=1.6):
 lights.append([*P(x,y,z),r,power,c])
def roomShell(key,x,z,angle,w,d,idx):
 group('Inside_'+key)
 basis(x,z,angle)
 side=w/2;h=3.924
 accent=[nav,dusk,jade,wood,'bb6037','a13020','3d7053',steel,teal,'a13341','3d616d',jade,'8d4b39',steel,red,'723c57'][idx]
 lightwall=pick(['f1d4a4','f9e7cd','efc8a9','d7eae1'])
 # solid ceiling and lower skirting, floor finishes
 box(0,3.91,d/2,w,.16,d,mist,True)
 floor(0,d/2,w-.01,d-.02,'ebd4b8' if idx in [7,8,10,13] else 'dcac83',.032,tileuv(w,d))
 t=1 if key in ['Cafe','Ramen'] else -1
 for s in [-1,1]:
  if key in ['Cafe','Ramen','Hotel'] and s==t:
   continue
  box(s*(side-.059),h*.5,d/2,.118,h,d-.012,lightwall,True)
  box(s*(side-.133),.62,d/2,.046,1.24,d-.022,accent)
  for y in [.17,1.27,3.57]:box(s*(side-.16),y,d/2,.06,.077,d-.039,wood if y<1.4 else accent)
 for s in [-1,1]:
  x0=s*min(side*.56,2.01)
  box(x0,3.76,d/2,.15,.12,d-.25,accent)
  for j in range(max(1,round(d/2.8))):
   v=(j+.5)*d/max(1,round(d/2.8))
   box(x0,3.657,v,.208,.087,1.23,nav)
   box(x0,3.605,v,.155,.046,1.15,'fff5cf',light=.96)
 if key!='Books':
  box(0,h/2,d-.046,w-.05,h,.13,accent,True)
  box(0,2.32,d-.123,w-.24,2.33,.07,lightwall)
  box(0,1.3,d-.153,w-.23,.106,.087,gold)
  box(0,3.456,d-.171,w-.2,.091,.129,hot,light=.93)
  box(0,2.591,d-.185,min(4,w-.49),1.05,.12,nav)
  panel(0,2.591,d-.253,min(3.88,w-.56),.96,str(idx),.72)
 else:
  basis(-13,38.85,-90);entry(w-.04,wood,3,True)
  panel(0,3.541,-.145,3.84,.654,'3',.79)
  basis(x,z,angle)
 if key=='Cafe':windowwall(-23.5,9,180,9)
 if key=='Hotel':windowwall(23,4,180,10)
 if key=='Ramen':windowwall(8.47,32.8,0,5.58)
 basis(x,z,angle)
 insideLamp(0,3.17,d*.49,6.35)
 if d>6:insideLamp(0,2.79,d*.81,4.81,'ffaf73')
 if key not in ['Books','Cinema']:
  for u in np.arange(1.6,d-.25,1.5):
   floor(0,u,w-.31,.018,wood,.038)
 if key in ['Books','Inn','Hotel','Cinema','Vinyl','Cafe']:
  floor(0,d*.56,min(2.27,w*.42),d*.63,'55797b' if idx%2 else '9e4141',.041)
  for s in [-1,1]:floor(s*(min(2.27,w*.42)/2-.07),d*.56,.036,d*.61,gold,.045)
 basis()
def premises():
 for room in rooms:roomShell(*room)
 group('20_Corners')
 # link corners not covered by return facades
 for x,z,a,w in [(-5.7,30.15,90,4.3),(-13,32.35,-90,8.7),(-19.75,53.4,-90,8.8)]:
  basis(x,z,a)
  box(0,1.974,0,w,3.95,.18,'bb8567',True)
  for i in range(round(w/1.95)):
   u=(i+.5)*w/round(w/1.95)-w*.5
   panel(u,1.96,-.108,1.19,1.88,'post'+str(i%4))
  box(0,3.23,-.173,w,.186,.38,steel)
  box(0,.25,-.129,w,.5,.24,nav)
 basis()
 # shops along back streets retain a service elevation. Seal only the non-shop edges.
 for x,z,w,l in [(-23.56,-9.97,9.28,.2),(23,-9.98,10,.17),(-28,0,.29,19),(27.77,37.4,.2,9.25),(22.5,53.42,.18,8.84),(-20,53.7,.26,8.8)]:
  box(x,1.92,z,w,3.84,l,steel,True)
 # aperture-side protection, upper store band
 for x,z,w,l in [(-23.5,9.02,9,.25),(23,4.01,10,.22),(8.4,32.82,5.57,.16)]:
  box(x,3.79,z,w,.43,l,steel)
 # outside block borders
 for x,z,w,l in [(-31,25.87,7,.32),(30.87,32.8,6.6,.25),(-31.0,9,6.5,.27),(30.9,4,6.52,.27),(-31.2,-9.85,6.7,.25),(31.1,-9.83,6.78,.24),(-19.86,54.12,.42,7.61),(24.95,49.07,5,.27),(27.62,45.55,.31,7.46)]:
  box(x,1.11,z,w,2.22,l,jade,True)
  box(x,2.25,z,w+.043,.084,l+.05,tile)
 for s in [-1,1]:
  for z,l in [(1,22),(29,10)]:
   box(33.78*s,1.425,z,.41,2.85,l,steel,True)
   for q in range(round(l/2)):
    basis(33.55*s,z-l/2+q*2+1,90 if s<0 else -90);panel(0,1.48,-.011,1.23,1.87,'post'+str(q%4))
    basis()
 basis()

def concourse():
 # station footprint: contact slab below rail and the sheltered hall
 group('Inside_Lobby')
 floor(0,-15.055,28.1,10.62,'dbdcdb',.026,tileuv(28,10.6))
 floor(0,-23.43,28.1,6.23,'e0cdb0',.026,tileuv(28,6))
 box(0,4.92,-15,28.68,.28,10.48,nav,True)
 for x in range(-13,13,3):box(x,4.756,-15,.14,.128,10.4,'619498')
 for x in [-14.13,14.13]:
  box(x,2.42,-15.12,.29,4.84,10.68,tile,True)
  for z in [-19.8,-13.3]:box(x,2.26,z,.4,4.53,.43,jade,True)
 for s in [-1,1]:
  box(s*11.03,2.51,-9.951,6.13,5,.34,steel,True)
  for y in [.3,3.23]:box(s*11.03,y,-10.154,6,.19,.1,gold)
  box(s*7,1.77,-9.851,2.05,3.54,.195,steel)
  box(s*5.91,2.04,-9.85,.56,4.06,.66,steel)
  box(s*1.953,1.94,-9.815,.27,3.88,.21,jade)
 box(0,3.99,-9.82,15.96,1.52,.28,jade,True)
 panel(0,3.61,-9.983,3.24,.74,'dir6',.86)
 reverse(0,3.53,-9.656,3.18,.67,'dir2',.87)
 for x in [-10,-6,0,6,10]:
  for z in [-18.85,-14.1,-11]:
   box(x,4.704,z,3.1,.151,.37,steel)
   box(x,4.61,z,2.93,.065,.283,hot,light=.93)
 for x in [-9,0,9]:
  insideLamp(x,3.61,-14.2,7.32)
 for x in [-5.8,6]:
  for z in [-11.32,-15.77]:
   for y,col in [(.28,nav),(1.35,jade),(1.57,teal),(3.05,gold)]:
    box(x,y,z,1.63,.24,1.71,col)
   panel(x,2.34,z-.861,.93,1.14,'map')
   reverse(x,2.34,z+.86,1.13,1.42,'post1')
 # south hall wall and wayfinding, clear passage at x=-12
 box(2.12,2.47,-20.12,24.04,4.94,.245,'c8bfaf',True)
 for y,col in [(.53,steel),(1.02,teal),(3.79,nav)]:
  box(2.12,y,-19.971,23.88,.162,.086,col)
 reverse(0,2.466,-19.927,5.8,2.51,'depart',.77)
 reverse(-6.49,2.42,-19.932,5.87,2.52,'sea',.54)
 reverse(8.46,2.48,-19.928,7,2.49,'map',.71)
 box(-8.96,3.755,-16.91,.146,.711,3.42,nav)
 sideart(-8.866,3.755,-16.91,3.24,.642,'dir2',-1,.853)
 sideart(-9.051,3.755,-16.91,3.24,.642,'dir6',1,.853)
 for v in [-18.36,-15.56]:box(-8.96,4.412,v,.077,.793,.077,steel)
 # tactile path
 floor(0,-13.24,.39,7.01,'edac33',.056);floor(-6,-17,12.43,.39,'edac33',.056)
 floor(-12,-20.52,.39,7.3,'edac33',.056)
 for z in [-13.93]:
  box(2.06,3.79,z,4,.94,.165,nav)
  for u in [.53,3.59]:box(u,4.41,z,.037,.82,.047,steel)
  reverse(2.06,3.79,z+.091,3.9,.86,'dir3',.89)
  panel(2.06,3.79,z-.09,3.9,.86,'dir6',.88)
 # suspended signs at both ends of the platform passage
 box(-12,3.69,-19.76,3.78,.93,.156,steel)
 reverse(-12,3.69,-19.67,3.64,.83,'dir2',.95)
 panel(-12,3.69,-19.85,3.64,.83,'dir1',.91)
 for x in [-13.28,-10.8]:box(x,4.38,-19.76,.057,.87,.06,steel)
 # stepped-look continuous run, no trigger volumes
 group('Inside_Incline')
 H=7.8;W=5.45;ang=atan(H/20);z=-23.24
 beam((-10,-.24,z),(10,H-.24,z),W,.48,'cba47a')
 coll(.24*sin(ang),H/2-.24*cos(ang),z,20/cos(ang),.48,W,degrees(ang))
 box(12.12,H-.24,-23.24,4.24,.48,5.45,tile,True)
 for i in range(44):
  x=-9.9+i*.456;y=(x+10)*.39
  box(x,y+.007,z,.033,.009,5.32,ivory if i%4 else gold)
 for q in [-25.77,-21.71,-20.67,-24.8]:
  beam((-10,.026,q),(10,H+.026,q),.087,.018,'ffb835')
 for q in [-25.84,-20.66]:
  railing(-10,q,10,q,0,H)
  beam((-10,-3.88,q),(10,H-3.88,q),.194,7.74,steel)
 for x in [-14.13,14.13]:
  box(x,6.48,-23,.26,12.96,6.19,jade,True)
 for z in [-26.13]:
  box(0,6.4,z,28.46,12.8,.23,steel,True)
  for i in range(7):
   x=i*4-12;y=2+max(0,min(7.8,(x+10)*.39))
   reverse(x,y,z+.142,3.39,1.72,'sea' if i in [0,3,6] else 'map')
   box(x,y+1.06,z+.23,3.51,.064,.13,hot,light=.96)
   insideLamp(x,y+.74,z+2.46,5.14,'ffcb93')
 box(0,12.79,-23.24,28.55,.39,6.21,nav,True)
 box(0,6.29,-20.37,20,.379+12.32,.19,jade,True)
 for i in range(6):
  x=-8.4+3.3*i;y=2+(x+10)*.39
  panel(x,y,-20.479,2.25,1.56,'post'+str(i%4),.61)
  box(x,y+1.08,-20.57,2.68,.089,.15,hot,light=.98)
 box(-12,8.74,-20.31,4.02,8.15,.24,jade,True)
 box(12,3.78,-20.37,4.1,7.56,.17,steel,True)
 # Illuminated landing blades connect the turn with the platform exit.
 for x,y,rot,key in [(13.979,7.8,-90,'dir2'),(-13.979,0,90,'dir6')]:
  basis(x,-23.28,rot)
  box(0,y+2.17,-.03,4.79,1.36,.15,nav)
  panel(.567,y+2.17,-.119,3.51,1.17,key,.918)
  sign=-1 if x>0 else 1
  u=-1.774
  front(u,y+2.17,-.13,1.068,1.161,jade,light=.64)
  front(u,y+2.17,-.145,.742,.162,cream,light=.89)
  for i in [-1,1]:
   rod((u+sign*.377,y+2.17,-.163),(u+sign*.01,y+2.17+i*.337,-.164),.082,ivory,9,light=.919)
  for i in [-1,1]:box(0,y+2.17+i*.824,-.071,4.92,.085,.142,hot,light=.961)
 basis()
 floor(11.05,-23.3,2.5,.286,gold,7.822)
 floor(12,-21.69,.271,3.52,gold,7.823)
 for zt in [-22.88,-22.52,-22.16]:
  floor(12,zt,.405,.098,ivory,7.838)
 floor(-10.933,-23.98,2.23,.34,gold,.062)
 # cap between deck and landing
 box(12,7.52,-20.28,4,.56,.63,tile,True)
 # platform behind the existing train
 group('Inside_Platform')
 box(0,7.524,-16.94,28.42,.552,6.33,tile,True)
 floor(0,-16.89,28.2,6.24,'ddd6be',7.811,tileuv(28,6.24))
 for z in [-14.38,-14.84]:floor(0,z,28.2,.164,gold,7.83)
 for x in range(-13,14):
  for i in range(3):floor(x+i*.34-.44,-14.607,.17,.15,'ffc945',7.842)
 for x in [-14.12,14.12]:
  box(x,8.61,-16.94,.154,1.62,6.34,nav,True)
  for z in [-19.3,-16.7,-14.1]:
   box(x,10,-0+z,.22,4.6,.22,steel,True)
 for z in [-13.9]:
  box(0,7.96,z,28.3,.3,.14,jade)
  coll(0,8.635,z,28.3,1.67,.16)
  for j in range(15):box((j-7)*2,8.589,z,.095,1.581,.104,steel)
  box(0,9.375,z,28.31,.082,.15,steel)
  for x in [-11,-6,-1,4,9]:
   box(x,8.51,z-.06,2.51,.74,.117,nav)
   panel(x,8.51,z-.133,2.4,.66,'dir10',.74)
 # north-facing platform signs
 box(-2,9.86,-20.031,23.83,4.2,.15,tile,True)
 for x in (-11,-4,3,8):
  reverse(x,9.96,-19.927,3.8,1.08,'dir8' if x in [-11,3] else 'dir9')
  box(x,9.34,-19.902,3.86,.085,.083,jade)
  insideLamp(x,10.93,-16.63,6.8)
 for x in (-12.8,-5.6,2.05,9.18):
  box(x,9.98,-19.39,.26,4.36,.33,steel,True)
  box(x,11.89,-16.76,.33,.36,7.45,jade)
  box(x,11.61,-16.94,.19,.086,4.87,hot,light=.94)
 box(0,12.14,-16.92,28.81,.28,7.24,nav,True)
 for x in [-8.7,6.65]:
  box(x,10.78,-16.63,3.31,.99,.19,steel)
  for t in [-1,1]:box(x+t,11.702,-16.63,.055,.97,.074,steel)
  panel(x,10.78,-16.739,3.24,.92,'dir8',.82)
  reverse(x,10.78,-16.525,3.24,.92,'dir2',.84)
 group('07_Local')
 for x in [-17.78,-2.56,12.66]:
  for j in range(-5,6):
   xx=x+j*1.311
   if not -18<xx<19:continue
   if j in [-3,0,3]:
    box(xx,8.86,-13.51,1.29,2.41,.16,steel)
    for s in [-.306,.306]:
     front(xx+s,8.83,-13.598,.592,2.306,ivory)
     panel(xx+s,9.25,-13.606,.464,.91,'w2',.68)
    box(xx,8.184,-13.629,1.24,.145,.056,jade)
   else:
    box(xx,9.25,-13.491,1.19,1.31,.122,nav)
    panel(xx,9.25,-13.564,1.072,1.205,'w2' if j%2 else 'w0',.62)
  box(x,8.16,-13.489,14.85,.297,.047,jade)
  box(x,8.443,-13.5,14.85,.099,.046,red)
 basis()
def seats(x,y,z,n,art=jade):
 for j in range(n):
  xx=x+(j-(n-1)/2)*.7
  box(xx,y+.46,z,.66,.15,.6,art)
  box(xx,y+.77,z+.256,.664,.59,.108,art)
  box(xx,y+1.039,z+.242,.66,.052,.157,cream)
  for s in [-1,1]:
   box(xx+s*.28,y+.256,z,.056,.46,.47,steel)
   box(xx+s*.321,y+.677,z,.043,.045,.384,steel)
 coll(x,y+.514,z,n*.7,1.034,.63)
def terminal():
 group('Inside_Wait')
 for x in [-10,2,9]:
  seats(x,0,-19.15,4)
 for x in [-9,9.57]:
  seats(x,0,-12.82,5,'c96345')
  for i in range(2):
   z=-11.43;u=x+(i-.5)*1.45
   box(u,1,z,1.38,2,.91,'537385',True)
   for a in range(4):
    for b in range(3):
     front(u+(b-1)*.438,.36+a*.462,z-.468,.401,.419,mist)
     front(u+(b-1)*.438+.12,.36+a*.462,z-.486,.092,.105,nav)
 for x in [-13.27,12.69]:pot(x,-18.83,.68)
 for x in [-10.43,-2.03,5.75]:
  seats(x,7.8,-18.94,5,'e36d37')
 box(-.2,10.24,-19.899,3.66,1.57,.15,nav)
 reverse(-.2,10.24,-19.807,3.54,1.44,'depart')
 box(12,11.01,-20.33,3.66,.77,.22,nav)
 reverse(12,11.01,-20.201,3.55,.685,'dir6',.9)
 for x in [10.44,13.56]:box(x,11.69,-20.33,.047,.86,.046,steel)
 for x in [-13,13]:
  box(x,8.464,-18.93,.71,1.274,.76,steel,True)
  front(x,8.87,-19.321,.55,.21,nav)
 # Gear room and sheltered through-bay under the dial
 group('Inside_Clock')
 box(-7.99,3.847,4,6.21,.33,6.21,jade,True)
 for y,col in [(3.57,gold),(4.03,nav)]:box(-7.99,y,4,6.29,.104,6.3,col)
 floor(-8.16,4,5.96,6,'c49765',.038,tileuv(5.96,6))
 for z in [1.12,6.88]:
  for x in [-10.86,-5.14]:
   box(x,1.88,z,.331,3.76,.331,jade,True)
   box(x,.391,z,.57,.782,.57,nav,True)
   box(x,3.261,z,.43,.29,.43,gold)
  box(-8,3.48,z,4.01,.719,.626,nav)
  if z<4:panel(-8,3.49,z-.329,3.95,.64,'dir7',.8)
  else:reverse(-8,3.49,z+.329,3.95,.64,'dir7',.8)
 for z in [2,6]:box(-8.3,3.461,z,2.44,.114,.215,hot,light=.96)
 windowwall(-11,4,-90,5.78,3.561,.68)
 basis(-10.54,4,90)
 seats(0,0,.04,5,'ae5943')
 basis(-7.03,4,-90)
 box(0,1.964,-.033,1.933,2.984,.161,nav)
 for x,y,r in [(.11,2.24,.564),(-.53,1.56,.285),(.535,1.47,.288)]:
  rod((x,y,-.11),(x,y,-.204),r,'9c5931',26)
  for j in range(16):
   u=tau*j/16;box(x+r*cos(u),y+r*sin(u),-.197,.182*r,.182*r,.133,gold)
  disc(x,y,-.225,r*.849,gold);disc(x,y,-.239,r*.597,nav)
  for j in range(6):rod((x,y,-.246),(x+r*.7*cos(j*pi/3),y+r*.7*sin(j*pi/3),-.246),r*.049,ivory,5)
  disc(x,y,-.279,r*.19,red)
 basis();insideLamp(-8.4,3.12,4,4.8)
def signals():
 # Signal lens alpha is a channel selector. All illumination is bound by traffic.
 for key,x,z in [('MainSouth',-4.4,11.1),('MainNorth',4.4,24.9),('WestSouth',-19.15,11.1),('WestNorth',-13.56,24.9)]:
  group('21_Masts');s=1 if z<18 else -1
  rod((x,0,z),(x,5.46,z),.105,steel,10);coll(x,2.78,z,.258,5.56,.258)
  rod((x,0,z),(x,.46,z),.173,nav,9,.129)
  box(x,2.81,z,.827,1.627,.401,nav)
  for side in [-1,1]:
   box(x,2.865,z+side*.258,.82,.067,.365,steel)
   box(x,3.617,z+side*.258,.879,.065,.41,steel)
   for y in [2.49,3.235]:box(x,y,z+side*.215,.733,.672,.06,ink)
  lane=15 if s==1 else 21
  box(x,5.286,(z+lane)/2,.116,.14,abs(z-lane)+.61,steel)
  beam((x,4.42,z),(x,5.24,z+s*1.91),.105,.096,nav)
  box(x,4.941,lane,.52,.83,2.34,nav)
  box(x,5.335,lane,.729,.07,2.385,steel)
  for i in range(3):
   rod((x+.21*s,4.925,lane+(i-1)*.733),(x+.309*s,4.925,lane+(i-1)*.733),.339,ink,16)
  group('PedSignal_'+key)
  for side in [-1,1]:
   basis(x,z+side*.26,180 if side>0 else 0)
   for i in range(2):
    y=[3.18,2.46][i];c=['ff3829','27ffae'][i];a=i*.5
    rod((0,y+.211,0),(0,y+.211,-.03),.083,c,10,light=a)
    box(0,y+.023,-.015,.121,.222,.051,c,light=a)
    for t in [-1,1]:
     x0=.052*t
     # glyphs use rods on the lens only
     rod((x0,y+.094,-.015),(.178*t,y-.044+t*.105*i,-.017),.034,c,6,light=a)
     rod((0,y-.046,-.021),(t*(.059+.123*i),y-.254,-.023),.042,c,6,light=a)
  basis()
  group('CarSignal_'+key)
  for j,channel in enumerate([0,1,.5]):
   dz=lane+(j-1)*.733
   rod((x+s*.313,4.925,dz),(x+s*.346,4.925,dz),.268,[red,gold,teal][j],20,light=channel)
 group('22_Portals')
 for s in [-1,1]:
  # tunnel mouth, continuation in shadow, no stoppage in traffic lanes
  for z in [11.88,24.12]:
   box(s*65,2.56,z,62,5.12,.51,steel)
   box(s*34.32,2.56,z,1.035,5.12,1.17,tile,True)
   for j in range(12):
    x=s*(35+j*4.8)
    box(x,3.48,z+.304*(1 if z<18 else -1),1.73,.079,.125,hot,light=.77)
    box(x,2.24,z,.43,4.48,.727,nav)
  box(65*s,5.58,18,62,1.78,13.44,nav)
  box(34*s,5.82,18,1.42,2.43,15,steel)
  for y in [4.66,6.99]:box(34*s,y,18,1.56,.148,15.15,tile)
  basis(33.22*s,18,-s*90)
  panel(0,5.83,-.026,7.8,1.82,'dir12' if s>0 else 'dir13')
  basis()
  for z in [14.8,21.2]:
   for j in range(9):box(s*(35+j*5),4.53,z,2.5,.106,.201,hot,light=.84)
  for y in [.64,1.22]:
   for z in [12.15,23.85]:box(s*61,y,z,52,.115,.156,gold)
  for j in range(5):
   for z in [10.44,25.6]:
    box(s*(27+j*1.32),.78,z,.15,1.56,.13,nav,True)
    box(s*(27+j*1.32),1.36,z,.174,.204,.181,gold,light=.51)
  group('TunnelMouth')
  for j in range(6):
   box(s*(51+4.25*j),2.32,18,.014,4.73,12,'0a1127')
  group('22_Portals')
  # buttresses fill gaps on either side
  for z in [6,30]:box(s*34,3.41,z,1.6,6.82,10.47,'767580',True)
 basis()
def build():
 pave();clock();gate();overpass();city();grove();skyline();station();limits();street();enrich()
 premises();concourse();terminal();signals()
 if 'block' not in sys.argv:
  for room in rooms:fit(*room);finish(*room)
 json.dump(lights,open('核验/lamps.json','w'))
 json.dump(rooms,open('核验/rooms.json','w'))
 save()
lights=[]
walnut='643940';copper='ce7951';linen='f6debb'
merch=[teal,red,nav,'467eb5',ivory,gold,pink,'759641','e77f3d']
def worktop(x,z,w,l,c=wood,h=.98):
 box(x,h*.49,z,w-.052,h*.98,l-.051,c,True)
 box(x,.115,z,w+.011,.159,l,nav)
 box(x,h,z,w+.078,.095,l+.085,linen)
 box(x,h-.105,z,w,.071,l,walnut)
 for i in range(max(2,round(w/.485))):
  xx=x-w*.5+(i+.5)*w/round(w/.485) if w>.49 else x
  box(xx,h*.51,z-l*.5,.045,h*.634,.053,tone(c,1.25))
def sideart(x,y,z,w,h,key,sgn,light=.58):
 pts=[(x,y-h*.5,z-sgn*w*.5),(x,y+h*.5,z-sgn*w*.5),(x,y+h*.5,z+sgn*w*.5),(x,y-h*.5,z+sgn*w*.5)]
 face(pts,'ffffff',key,light)
def lamp(x,z,y,col):
 rod((x,y+.27,z),(x,3.82,z),.018,nav,5)
 rod((x,y,z),(x,y+.28,z),.298,col,12,.082)
 rod((x,y-.044,z),(x,y+.008,z),.26,hot,12,light=.97)
def till(x,z):
 box(x,1.12,z,.429,.162,.297,nav)
 box(x,1.31,z+.069,.404,.263,.098,steel)
 front(x,1.32,z+.009,.365,.197,'7be1ce',light=.82)
 for i in range(4):box(x-.132+i*.08,1.212,z-.076,.053,.026,.058,ivory)
def mug(x,y,z,r=.096,c=cream):
 rod((x,y,z),(x,y+1.5*r,z),r*.77,c,9,r)
 rod((x,y+1.5*r,z),(x,y+1.53*r,z),r*.8,walnut,9)
 box(x+r,y+r*.72,z,.093,r*.66,.041,c)
def bottle(x,y,z,c,r=.066):
 rod((x,y,z),(x,y+r*3,z),r,c,7)
 rod((x,y+r*3,z),(x,y+r*3.67,z),r,c,7,r*.47)
 rod((x,y+r*3.67,z),(x,y+r*4.42,z),r*.47,c,6)
 rod((x,y+r*4.35,z),(x,y+r*4.63,z),r*.54,gold,6)
 rod((x,y+r*.73,z),(x,y+r*2,z),r*1.064,ivory,7)
def stool(x,z,c=red):
 rod((x,0,z),(x,.093,z),.267,nav,10)
 rod((x,.07,z),(x,.566,z),.071,steel,8)
 rod((x,.536,z),(x,.675,z),.294,c,12)
 coll(x,.326,z,.56,.67,.56)
def table(x,z,c):
 rod((x,.018,z),(x,.166,z),.39,nav,12)
 rod((x,.1,z),(x,.733,z),.102,steel)
 rod((x,.706,z),(x,.785,z),.59,c,13)
 coll(x,.395,z,1.1,.788,1.1)
 mug(x-.21,.788,z);mug(x+.12,.788,z+.164,.092,red)
 rod((x+.226,.788,z-.2),(x+.226,.82,z-.2),.176,ivory,9)
 bush(x+.226,.867,z-.2,.124,.068,'f3a041',7)
 for j in [-1,1]:stool(x,z+j*.88,c)
def stacks(x,z,n,kind,sign):
 length=1.436
 for j in range(n):
  u=z+j*(length+.07)
  box(x,1.168,u,.417,2.336,length,walnut if kind=='Books' else nav,True)
  for v in [-1,1]:box(x-sign*.035,1.166,u+v*length*.484,.578,2.333,.07,wood)
  for k in range(6):
   y=.153+k*.415
   box(x-sign*.055,y,u,.548,.068,length,copper if kind=='Books' else mist)
   if k==5:
    if kind!='Books':box(x-sign*.298,y-.07,u,.062,.045,1.274,hot,light=.94)
    continue
   if kind=='Books':
    for l in range(11):
     zz=u-.58+l*.115;height=R(.218,.353);col=pick(merch)
     box(x-sign*.19,y+.031+height/2,zz,.238,height,.105,col)
     box(x-sign*.313,y+.058+height*.6,zz,.013,.041,.082,pick([ivory,gold]))
   elif kind=='Vinyl':
    for l in range(4):
     zz=u-.463+l*.31;box(x-sign*.183,y+.201,zz,.28,.309,.299,pick(merch))
     sideart(x-sign*.328,y+.2,zz,.274,.274,'post'+str((j+l+k)%4),-sign)
   else:
    for l in range(7):
     zz=u-.527+l*.176;col=pick(merch)
     if k%3:
      box(x-sign*.166,y+.179,zz,.209,.284,.151,col)
      box(x-sign*.275,y+.196,zz,.023,.056,.119,cream)
     else:bottle(x-sign*.185,y+.032,zz,col)
def appliance(x,z):
 box(x,1.06,z,.95,2.1,.747,steel,True)
 box(x,1.04,z-.391,.89,1.95,.05,nav)
 panel(x,1.129,z-.421,.78,1.57,'w7',.74)
 box(x-.344,1.15,z-.474,.081,.514,.057,mist)
 box(x,1.998,z-.433,.867,.077,.044,hot,light=.915)
def roll(x,y,z,r,h,w,c):
 def v(i,j):
  t=tau*i/10;u=pi*(j/5-.5)
  return (x+r*cos(t)*cos(u),y+sin(u)*h,z+w*sin(t)*cos(u))
 for j in range(5):
  for i in range(10):
   p=[v(i,j),v(i,j+1),v(i+1,j+1),v(i+1,j)]
   if j==0:p.pop()
   if j==4:p.pop(2)
   face(p,tone(c,.68+.112*j))
def fit(key,x,z,angle,w,d,idx):
 group('Inside_'+key);basis(x,z,angle);s=w*.5
 menu=[3,1,0,2,4,5,6,7,11,8,10,9,3,5,7,6,8][[r[0] for r in rooms].index(key)]
 accent=[jade,red,wood,'ad3422','3c8967',steel,teal,copper,steel,jade,'942438',nav,'d98921','4784ac',wood,teal,nav][[r[0] for r in rooms].index(key)]
 # framed menu collection, doorway mat and ceiling pendants
 sign=-1 if key not in ['Hotel','Bakery','Film'] else 1
 xx=sign*(s-.21);zz=min(1.59,d*.31)
 box(xx,2.17,zz,.068,1.074,1.648,walnut)
 sideart(xx-sign*.044,2.17,zz,1.569,.968,'menu'+str(menu),-sign,.67)
 for i in (-1,1):
  lamp(i*min(2.232,w*.351),d-1.08,3.021,accent)
 if key=='Books':
  for t in [-1,1]:
   stacks(t*(s-.45),3.17,3,'Books',t)
   sideart(t*(s-.27),2.885,d*.51,2.57,.607,'3',-t)
  worktop(s-.61,1.394,.76,1.26,wood,.836)
  for i in range(6):box(s-.62,.919+i*.063,1.46,.404,.061,.544,pick(merch))
  pot(-s+.65,6.384,.383)
  basis();return
 a=d-.81
 if key in ['Soda','Juice','Cafe','Roast','Ramen','Bakery']:
  worktop(0,a,min(w-1.19,4.53),.804,accent)
  till(min(s-1.12,1.735),a)
  for u in np.arange(-min(1.4,s-.68),min(1.17,s-1),.451):
   rod((u,1.03,a),(u,1.066,a),.17,cream,11)
   if key in ['Soda','Juice']:bottle(u,1.067,a,pick([red,gold,teal]),.083)
   elif key in ['Cafe','Roast']:mug(u,1.069,a,.107,pick([red,ivory,nav]))
   elif key=='Ramen':
    rod((u,1.063,a),(u,1.23,a),.085,red,12,.198)
    rod((u,1.229,a),(u,1.247,a),.177,'f7be4b',12)
    for k in [0,.058]:rod((u-.161,1.249,a+k),(u+.195,1.297,a+.06+k),.011,wood,5)
   else:bush(u,1.127,a,.142,.108,'e88527',11)
  if key in ['Soda','Juice']:
   for i in range(3):
    u=-1.04+.42*i
    rod((u,1.04,a+.224),(u,1.71,a+.224),.174,nav,10)
    rod((u,1.306,a+.223),(u,1.66,a+.223),.185,[pink,gold,teal][i],12)
    box(u,1.354,a,.089,.076,.181,mist)
   for t in [-1,1]:
    appliance(t*(s-.765),d-.72)
    if key=='Soda':stool(t*1.49,2.26,teal)
   if key=='Juice':
    table(-1.998,3.56,'e0894b');table(1.988,4.984,'ff985b')
    for t in [-1,1]:pot(2.473*t,1.03,.341)
  if key in ['Cafe','Roast']:
   box(-1.03,1.371,a,.93,.68,.49,nav)
   front(-1.03,1.482,a-.254,.87,.219,mist)
   for t in [-1,1]:
    disc(-1.034+t*.213,1.497,a-.271,.063,ink)
    rod((-1.034+t*.211,1.222,a-.324),(-1.034+t*.211,1.436,a-.324),.028,steel)
    mug(-1.03+t*.205,1.042,a-.314)
   for t in [-1,1]:
    table(t*(s-.99),2.442,accent);table(t*(s-.99),5.639,'b9654b')
    if key=='Cafe':table(t*1.714,4.014,'9c5144')
   pot(-s+.61,d-.646,.44)
   for u in [-.291,.291]:rod((u,1.047,a),(u,1.498,a),.115,'60352e',9,.091)
  if key=='Ramen':
   worktop(-1.613,2.58,.791,2.731,'ae4f28')
   for k in range(4):
    u=1.45+k*.631
    mug(-1.596,1.034,u,.108,nav)
    box(-1.697,2.937,u,.82,.519,.504,red)
    sideart(-1.254,2.951,u,.424,.451,'v3',1,.78)
   for u in [1.54,2.33,3.12]:stool(-1.022,u)
   for i in range(3):
    v=1.226+i*1.017
    rod((1.751,.04,v),(1.751,.81,v),.095,nav)
    box(1.76,.84,v,.65,.106,.96,wood,True)
    bottle(1.74,.903,v,gold);stool(1.173,v)
  if key=='Bakery':
   for t in [-1,1]:
    xx=t*1.638
    box(xx,.415,3.865,.776,.823,3.85,wood,True)
    for yy in [.88,1.307,1.741]:
     box(xx,yy,3.865,.82,.052,3.83,copper)
     for k in range(8):
      v=2.26+k*.448
      roll(xx,yy+.133,v,.212,.129,.173,pick(['eda345','f69c30','ffd47a','ba6637']))
      for i in [-1,0,1]:box(xx+.074*i,yy+.254-.016*abs(i),v,.019,.019,.073,cream)
     for v in [2.01,5.711]:box(xx,yy,v,.633,.85,.064,wood)
   for k in range(5):rod((-.6,1.13,a),(-.85+k*.166,1.692,a),.063,'e39e4d',8)
 if key in ['Local','Market','Vinyl']:
  for t in [-1,1]:
   stacks(t*(s-.41),3.14,3 if d<9 else 4,key,t)
  worktop(0,a,w*.55,.76,accent);till(.69,a)
  for k in range(6):box(-1.01+.169*k,1.11,a,.134,.146,.219,pick(merch))
  if key!='Vinyl':
   appliance(-s+1.05,d-1.017)
   if key=='Local':
    for t in [-1,1]:stacks(t*1.676,3.38,2,key,t)
   else:appliance(s-.814,d-.965)
  else:
   for t in [-1,1]:
    X=t*1.96
    box(X,1.165,a,.74,2.31,.67,nav,True)
    for y,r in [(.76,.281),(1.68,.211)]:
     disc(X,y,a-.343,r,'657b92');disc(X,y,a-.35,r*.77,ink);disc(X,y,a-.358,r*.31,gold)
   for t in [-1,1]:
    worktop(t*1.61,3.81,1.06,1.25,wood,.812)
    box(t*1.61,.944,3.81,.92,.169,.964,nav)
    rod((t*1.61,1.028,3.81),(t*1.61,1.072,3.81),.406,ink,24)
    rod((t*1.61,1.072,3.81),(t*1.61,1.092,3.81),.122,red,18)
    rod((t*1.61+.387,1.106,3.53),(t*1.61+.17,1.106,3.865),.027,ivory,6)
 if key=='Flower':
  worktop(.38,a,2.54,.79,jade);till(1.11,a)
  for t in [-1,1]:
   for i in range(5):
    xx=(s-.532-((i+1)%2)*.253)*t;v=1.117+i*.757;r=R(.295,.407)
    pot(xx,v,r)
    for j in range(11):
     U=xx+R(-.27,.27);H=R(.87,1.594);V=v+R(-.23,.23)
     rod((xx,.46,v),(U,H,V),.012,'508438',4)
     flower(U,H,V,.109)
  for t in [-1,1]:
   for j in range(3):
    xx=t*1.462;v=1.427+j*1.204
    rod((xx,2.71,v),(xx,3.76,v),.026,nav,4)
    rod((xx,2.408,v),(xx,2.672,v),.183,wood,8,.367)
    bush(xx,2.716,v,.541,.341,'5d964e',9)
 if key in ['Film','Portrait']:
  backdrop='sea' if key=='Portrait' else 'post2'
  box(0,1.44,d-.662,w-.94,2.84,.12,nav,True)
  panel(0,1.44,d-.736,w-1.152,2.67,backdrop,.54)
  for t in [-1,1]:
   u=t*(s-.83);v=5.71
   for j in [-1,0,1]:rod((u,.91,v),(u+.41*j,.036,v+(.371 if j else -.407)),.044,nav)
   rod((u,.04,v),(u,2.37,v),.04,nav)
   coll(u,1.06,v,.64,2.126,.6)
   box(u,2.166,v,.881,.899,.38,nav);front(u,2.166,v-.206,.8,.81,hot,light=.94)
   for j in range(3):
    sideart(t*(s-.224),1.842,3.28+j*1.312,.87,1.24,'post'+str((j+idx)%4),-t)
  X=-1.041;v=3.96
  for j in [-1,0,1]:rod((X,1.31,v),(X+.374*j,.035,v+(.329 if j else -.437)),.03,nav)
  coll(X,.84,v,.75,1.671,.79)
  box(X,1.521,v,.622,.476,.372,ink)
  rod((X,1.524,v),(X,1.524,v+.49),.186,steel,16)
  box(X,1.533,v-.182,.461,.284,.095,mist);panel(X,1.533,v-.235,.4,.245,'sea')
  stool(.648,d-2.14,'b74938')
 if key in ['Hotel','Inn']:
  worktop(0,d-1.674,min(7,w*.638),.939,wood,1.081)
  till(.86,d-1.647)
  for j in range(7):
   for i in range(2):
    u=(j-3)*.48;v=1.409+i*.337
    front(u,v,d-.23,.464,.313,wood);front(u,v,d-.24,.39,.26,nav)
    front(u,v,d-.26,.147,.13,gold)
  rod((-.646,1.132,d-1.757),(-.646,1.309,d-1.757),.143,gold,12,.061)
  seats(-s+1.63,0,5.16,3,accent)
  seats(s-1.63,0,5.16,3,accent)
  for t in [-1,1]:
   pot(t*(s-.681),1.079,.528)
   if key=='Hotel':
    table(t*3.74,2.804,'bb6d4c')
    for j in range(3):
     u=t*(s-1.59)+.52*(j-1)
     box(u,.461,d-1.532,.445,.848,.594,pick(merch),True)
     box(u,.962,d-1.526,.215,.152,.125,nav)
 if key=='Cinema':
  box(0,1.96,d-.307,w-.57,3.687,.32,nav,True)
  panel(0,2.04,d-.488,w-.836,2.89,'sea',.78)
  for t in [-1,1]:
   for i in range(6):
    box(t*(s-.29-i*.102),1.86,d-.602,.116,3.69,.42+.053*(i%2),pick(['96253f','b52e47']))
   for j in range(3):
    zz=2.56+j*1.595
    for k in range(3):
     u=t*(1.186+k*.822)
     box(u,.327,zz,.696,.63,.716,'ae263f',True)
     box(u,.824,zz-.334,.687,1.003,.19,'cf3649',True)
     box(u,.609,zz,.758,.149,.672,'dd675b')
    floor(t*.661,zz,.082,.635,hot,.048,light=.93)
 if key=='Garage':
  worktop(0,d-.759,5.4,.836,steel)
  for j in range(8):
   xx=(j-3.5)*.423
   box(xx,1.68,d-.271,.063,.67,.084,steel)
   disc(xx,1.988,d-.328,.097,nav,8)
  for t in [-1,1]:
   u=t*2.612
   for j in range(4):
    rod((u,j*.269+.022,4),(u,j*.269+.274,4),.517,ink,14)
    rod((u,j*.269+.206,4),(u,j*.269+.242,4),.524,steel,14)
   coll(u,.562,4,1.01,1.12,1.01)
   box(u,1.26,2.591,.637,2.51,.72,red,True)
   box(u,1.71,2.591,.656,.253,.751,cream)
   for j in range(4):box(u,.851+j*.197,5.97,.944,.179,.94,red)
   coll(u,.774,5.97,.94,1.57,.94)
   box(u,.384,5.97,.962,.761,.877,nav)
 basis()
def generate():
 build()

def finish(key,x,z,ang,w,d,idx):
 group('Inside_'+key);basis(x,z,ang);s=w*.5
 if key in ['Garage','Inn','Hotel','Juice','Roast','Cafe','Cinema','Local','Market']:
  for sg in [-1,1]:
   for j in range(2 if d<6 else 3):
    u=(j+1)*((d-2.44)/(3 if d<6 else 4))+2.27
    if u>d-.52:continue
    xx=sg*(s-.214);y=2.23 if key not in ['Local','Market'] else 2.92
    a=min(1.01,(d-2.44)*.253)
    box(xx,y,u,.071,1.47,a+.082,nav)
    groupId={'Garage':12,'Inn':8,'Hotel':8,'Roast':4,'Cafe':4,'Market':16,'Local':16,'Soda':0,'Juice':0}
    print_key=('ad'+str(groupId[key]+((j+idx+(1 if sg>0 else 0))%4))) if key in groupId else 'post'+str((j+idx+(1 if sg>0 else 0))%4)
    sideart(xx-sg*.041,y,u,a,1.36,print_key,-sg,.44)
    box(xx-sg*.06,y+.81,u,.192,.065,a+.17,walnut)
    box(xx-sg*.117,y+.765,u,.063,.076,a*.834,hot,light=.88)
 if key in ['Inn','Hotel']:
  for sg in [-1,1]:
   xx=sg*(s-1.12)
   for j in range(3):
    t=(xx-.51+j*.514)
    box(t,1.618,d-.229,.342,2.772,.146,wood)
    box(t,1.915,d-.324,.068,1.938,.048,gold)
   for j in range(2):
    h=1.33
    u=sg*(s-1.78);zz=2.611+j*.94
    box(u,.436,zz,.806,.85,.706,pick([copper,steel,nav]),True)
    for k in [-.26,.26]:box(u+k,.442,zz,.072,.901,.722,linen)
    box(u,.924,zz,.36,.124,.138,wood)
   if key=='Hotel':
    pot(sg*2.37,6.64,.467)
    for u in range(5):
     box(sg*(3.25+.53*u),2.152,d-.242,.404,2.973,.101,teal)
     box(sg*(3.25+.53*u),2.192,d-.313,.047,2.89,.065,gold)
 if key=='Cafe':
  # Copper coffee urns and a low pastry cabinet
  for t in [-1,1]:
   u=t*2.91
   worktop(u,d-.821,1.023,.812,nav)
   rod((u,1.045,d-.827),(u,1.73,d-.827),.241,copper,12)
   rod((u,1.703,d-.827),(u,1.89,d-.827),.245,gold,12,.036)
   box(u,1.315,d-1.11,.063,.17,.165,nav)
 if key=='Cinema':
  for t in [-1,1]:
   for j in range(12):
    zz=.57+j*.654
    box(t*(s-.179),1.64,zz,.074,2.941,.21,'6f273d')
    box(t*(s-.24),.152,zz,.103,.064,.402,hot,light=.94)
  for j in range(4):
   zz=3+j
   floor(0,zz,1.384,.056,gold,.049)
 if key in ['Books','Vinyl']:
  for t in [-1,1]:
   for j in range(4):
    u=t*(s-.832);v=2.91+j*1.126
    box(u,2.575,v,.152,.122,.427,wood)
    box(u,2.488,v,.069,.052,.331,hot,light=.92)
 if key in ['Portrait','Film']:
  box(0,3.06,d-.74,w-.49,.08,.084,steel)
  for t in [-1,1]:
   box(t*(s-.305),1.586,d-.781,.369,3.074,.16,'8b4145')
   if key=='Film':
    for j in range(3):box(t*(s-.391),2.863,3.35+1.28*j,.56,.05,.416,'ffb457')
 if key=='Garage':
  for j in range(11):
   xx=(j-5)*.43
   box(xx,2.95,d-.304,.318,.177,.19,steel)
   box(xx,2.962,d-.414,.18,.078,.065,gold)
  for t in [-1,1]:
   for j in range(4):
    xx=t*1.63;v=2.5+j*1.112
    floor(xx,v,.133,.824,gold,.047)
   for j in range(8):
    box(t*2.611,.298+.23*j,2.197,.538,.116,.063,gold if j%2 else nav)
 if key=='Soda':
  for j in range(9):
   u=(j-4)*.491
   rod((u,2.99,d-.314),(u,3.47,d-.314),.016,steel,5)
   bush(u,3.03,d-.319,.124,.132,pick([gold,pink,teal]),7)
 if key=='Flower':
  for z1 in [.77,2.68,4.33]:
   for t in [-1,1]:
    for j in range(5):bush(t*(s-.36),2.57+R(-.27,.21),z1+.19*j,.177,.226,'418355',6)
 # interior door lintel and jamb shadows
 for t in [-1,1]:
  v=t*(min(3.1,(w-.055)*.49)/2+.079)
  box(v,1.46,.148,.109,2.91,.106,walnut)
  box(v,1.31,.229,.076,.483,.123,gold)
 box(0,3.594,.179,w-.305,.09,.181,wood)
 basis()
if __name__=='__main__':generate()
