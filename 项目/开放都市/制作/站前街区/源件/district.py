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
lots=[(-30,26,-20,51,8),(-13,28,-5.7,41,10),(5.7,32,25,42,9),(-25,49,25,57,8),(-31,-10,-19,9,5),(18,-10,32,4,7)]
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
 group('01_Promenade');coll(0,-.29,20,44,.58,60)
 for z,l,c in [(1,22,'dabba9'),(38,28,'e2ab8e')]:
  floor(0,z,60,l,c,0,tileuv(60,l))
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
  floor(x,15 if x in [-4,-19] else 21,.36,5.52,mist,.017)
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
 box(0,1.97,0,w,3.94,.19,nav)
 coll(0,1.91,-.1,w,3.82,.3)
 for s in [-1,1]:
  u=w*.24*s
  panel(u,1.47,-.115,w*.46,2.33,'w'+str((4 if s<0 or idx in (3,8,15) else 0)+idx%4),.35)
  box(u,2.56,-.19,w*.44,.064,.11,hot,light=.96)
  box(u,.19,-.16,w*.48,.38,.22,col)
  for j in [-.41,.41]:box(u+j*w*.5,1.44,-.206,.074,2.35,.12,wood if idx%2 else steel)
  if s<0:
   panel(u,.98,-.285,.65,.96,'post'+str(idx%4))
   box(u+.54,1.31,-.274,.052,.72,.063,ivory)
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
  pot(-w*.4,-.67,.385);pot(-w*.3,-.92,.245)
  if idx==6:
   for j in range(6):pot(w*.32-.43*j,-1.32,.23)
 if idx%2:
  x=w*.35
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
  box(X,h/2,Z,w,h,l,['be8366','f6d1a7','eca369','f0bc8b','d6896f','dba899'][j],True)
  box(X,h,Z,w+.38,.29,l+.38,steel)
  box(X,h+.21,Z,w+.12,.16,l+.12,mist)
  box(X+.45,h+1.33,Z,w*.37,2.21,l*.48,'ae7b71')
  for i in range(2):
   xx=X-w*.25+i*2
   rod((xx,h+.12,Z-1.05),(xx,h+2.31,Z-1.05),.8,mist,12)
   for y in [.75,1.59,2.21]:rod((xx,h+y,Z-1.05),(xx,h+y+.069,Z-1.05),.825,steel,12)
  # all visible returns
  if j in [0,1,2,3]:facade(X,z,0,w,h,j,j==0)
  if j in [1,2,4,5]:facade(X,k,180,w,h,j+2,True)
  if j in [0,1,4]:facade(r,Z,90,l,h,j+1,j==0)
  if j in [1,2,5]:facade(x,Z,-90,l,h,j+3,j==1)
 for q in [(-9.35,28,0,7.24,2),(-5.7,31.25,90,6.43,4),(-5.7,37.75,90,6.43,3),(5.7,34.5,-90,4.94,5),(5.7,39.5,-90,4.94,6),
 (8.84,32,0,6.11,7),(15.23,32,0,6.5,8),(21.7,32,0,6.25,12),
 (-16,49,0,7,13),(-9,49,0,6.9,10),(-2,49,0,6.99,9),(5,49,0,6.99,15),(12,49,0,6.99,2),(19,49,0,6.99,7),
 (-19,4.3,90,9.25,12),(-19,-5.14,90,9.55,8),(18,-2.98,-90,13.87,10)]:
  shop(*q)
 group('10_Yard')
 for x,z,a in [(-19.32,32,90),(-19.32,33.32,90),(-10.33,41.65,180),(8.37,42.65,180),(9.65,42.65,180)]:
  basis(x,z,a);vending(0,0)
 basis()
 for x,z in [(-19,37),(-19,38),(-18.6,38.7),(-13.9,30),(-13.8,31.45),(5,42.76),(-4,48)]:pot(x,z,.42)
 for z in [34,39.7]:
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
  if z<0 and x<-12 or abs(x)<13 and z>41 or abs(z-18)<7:continue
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
 for x,z,s,y in [(-13.6,6.6,1.04,True),(-14,-3,.88,False),(13,.45,1.17,True),(9,4,.69,False),(-10.94,25,.77,False),(-3.35,44.6,1,True),(14,45,.79,False),(-26,11,1.2,True),(25,21,1.16,False)]:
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
 for x in [-51,-39,-27,-15,-3,9,21,33,45,57]:
  for z in [-11.32,-15.77]:
   box(x,2.61,z,1.56,5.24,1.65,'aea1a3')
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
 for z in [-11,-12.6,-14,-15.6]:box(0,7.31,z,182,.16,.13,nav)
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
 box(0,2.83,1.14,15.94,5.66,2.27,'875c55',True)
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
  if j in [-3,2]:continue
  x=(j+.5)*2
  panel(x,1.84,-.012,1.91,3.63,'w1',.37)
  for i in [-.903,0,.903]:box(x+i,1.64,-.091,.054,3.27,.104,steel)
  box(x,1.23,-.085,1.94,.29,.053,jade)
  box(x,1.13,-.111,1.97,.05,.054,ivory)
 for s in [-1,1]:
  box(s*4,1.74,-.17,3.49,3.38,.4,steel)
  panel(s*4,2.36,-.385,3.17,1.98,'map')
  for j in [-1,0,1]:
   x=s*4+j*1
   box(x,.76,-.52,.92,1.48,.87,nav,True)
   front(x,1.13,-.965,.73,.45,teal,light=.68)
   box(x,.68,-.97,.46,.091,.032,ivory)
  box(s*7,2.91,-.17,1.35,.49,.41,nav)
  panel(s*7,2.91,-.39,1.32,.44,'11')
 for j in [-.91,.91]:box(j,1.5,-.195,.068,.54,.13,ivory)
 for x in [-9.2,9.36,10.56]:vending(x,-.97)
 basis()
 for j in range(15):floor(0,-9+j*.425,3.94 if j<5 else .39,.34,'db9927',.016)
 for x in [-7.87,7.87]:
  for j in range(4):floor(x,-8+j*1.7,.58,1.36,steel,.016,'grate')
def limits():
 group('09_Works')
 for x in [-21.91,21.91]:
  for z in [0,34.5]:
   length=20 if z==0 else 29
   railing(x,z-length/2,x,z+length/2,0,0,False,False)
   box(x,1.07,z,.127,2.14,length,'a5b7b2',True)
  # interlocking worksite panels with light strips
  a=90 if x<0 else -90
  basis(x,15,a)
  box(0,.76,0,10.13,1.52,.43,nav)
  coll(0,.96,0,10.18,1.92,.49)
  for j in range(20):
   u=-4.99+j*.5;col=ivory if j%2 else red
   face([(u-.24,.16,-.241),(u+.05,1.37,-.241),(u+.55,1.37,-.241),(u+.26,.16,-.241)],col)
  for j in range(7):
   x1=(j-3)*1.61
   rod((x1,1.46,0),(x1,1.84,0),.07,nav)
   rod((x1,1.81,0),(x1,2.03,0),.112,gold,8,light=.85)
  box(0,1.63,-.32,3.31,.98,.16,nav)
  panel(0,1.63,-.409,3.12,.85,'14')
  basis()
 for x in [-14.95,14.95]:
  railing(x-7,-9.81,x+7,-9.81,0,0,True,False)
  box(x,.53,-9.85,14.12,1.06,.28,steel)
  coll(x,.83,-9.84,14.2,1.66,.31)
  for j in range(11):
   u=x-6+j*1.16
   bush(u,1.01,-9.89,.78,.58,pick(['657233','405f55','999025']))
 # articulated fence along back outside bend
 for s in [-1,1]:
  z=44.61 if s==1 else 46.86
  box(21.72*s,.9,z,.48,1.8,9.47,steel,True)
  for j in range(5):box(21.72*s,1.99,z-4+j*2,.47,.6,.24,nav)
def street():
 group('11_Catenary')
 # aerial service lines over the side alleys
 for x,z0,z1,h in [(-18.46,10.9,48,8.13),(3.56,32,47,8.71),(-4.34,29,45,8.6)]:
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
  for x,z in [(-5.07,11),(-13.56,25)] if s==-1 else [(6.08,25),(11.6,11)]:
   rod((x,0,z),(x,5.66,z),.114,nav,9,.08);coll(x,2.86,z,.27,5.72,.27)
   rod((x,.03,z),(x,.59,z),.213,steel,8,.145)
   if x==6.08:s=-1
   beam((x,5.28,z),(x-s*1.54,5.59,z),.16,.124,steel)
   box(x-s*1.49,5.55,z,.74,.16,.39,nav)
   box(x-s*1.49,5.46,z,.59,.095,.264,hot,light=.88)
   sign=1 if z==11 else -1
   box(x,2.54,z+sign*.22,.54,.99,.26,nav)
   for j in [0,1]:
    box(x,2.78-.47*j,z+sign*.081,.36,.36,.041,'55ffcc' if j else '743643',light=.82)
    box(x,2.78-.47*j,z+sign*.36,.36,.36,.041,'55ffcc' if j else '743643',light=.89)
    box(x,2.99-.47*j,z+sign*.46,.5,.052,.363,steel)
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
 for x in [-1.87,1.87,0]:
  for z in [-8.61,-7.09]:
   rod((x,0,z),(x,.94,z),.073,steel)
   rod((x,.86,z),(x,.96,z),.081,gold)
  rod((x,.83,-8.61),(x,.83,-7.09),.052,steel)
  coll(x,.47,-7.85,.15,.94,1.62)
 for i in range(3):
  box(11.75,8.21-i*.2,31.956,10,.085,.097,cream if i else jade)
 for x,z in [(-17.72,6.4),(-17.71,4.5),(12.6,-6.5)]:
  pot(x,z,.51)
if __name__=='__main__':pave();clock();gate();overpass();city();grove();skyline();station();limits();street();enrich();save()


