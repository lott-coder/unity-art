# Yue / Breakwater. Control rig measures in hundredths of one Ran.
from pathlib import Path
import math, json, os, sys, itertools
import numpy as np
from scipy.spatial.transform import Rotation as R
from math import sin,cos,pi,sqrt,radians as rad,atan2
out=Path(__file__).resolve().parents[1]/'预览'
work=Path(os.environ['TEMP'])/'SSYue_01a29da304d0'
work.mkdir(exist_ok=True)
V=lambda *p:np.array(p,dtype=float)
X=V(1,0,0);Y=V(0,1,0);Z=V(0,0,1);O=X*0
def unit(a): return a/max(1e-8,np.linalg.norm(a))
def rot(axis,angle):return R.from_rotvec(axis*rad(angle)).as_matrix()
def yaw(a):return rot(Y,-a)
def lean(a):return rot(Z,-a)
def pitch(a):return rot(X,a)
def tr(p=O,m=np.eye(3)):
 a=np.eye(4);a[:3,3]=p;a[:3,:3]=m;return a
def act(m,p):return m[:3,:3]@p+m[:3,3]
def basis(y,x):
 y=unit(y);z=unit(np.cross(x,y));return np.stack((np.cross(y,z),y,z),1)
def limb(a,b,x):return tr(a,basis(a-b,x))
def ik(a,b,pole,l1,l2):
 v=b-a;d=np.linalg.norm(v);v=unit(v);t=np.clip((l1*l1-l2*l2+d*d)/(2*d),0,l1)
 return a+t*v+unit(pole-v*(pole@v))*sqrt(max(0,l1*l1-t*t))
# front side L is far from camera
sides=[(-1,'R'),(1,'L')]
parents={}; bind={}
def bone(k,parent,p):
 parents[k]=parent;bind[k]=tr(p)
bone('Hip','',V(0,54,0))
bone('Chest','Hip',V(0,66,0))
bone('Head','Chest',V(0,92,-1))
bone('Look','Head',V(0,98.5,-1))
bone('Smile','Head',V(0,94.7,-1))
bone('TieA','Head',V(0,99.6,5))
bone('TieB','Head',V(0,99.6,5))
bone('Strap','Hip',V(3.8,58,-8))
for s,k in sides:
 bone('Thigh'+k,'Hip',V(s*6,54,0))
 bone('Shin'+k,'Thigh'+k,V(s*6,30,0))
 bone('Boot'+k,'Shin'+k,V(s*6,6,0))
 bone('Shoulder'+k,'Chest',V(s*13.6,84,0))
 bone('Barrel'+k,'Shoulder'+k,V(s*13.6,66,0))
 bone('Ram'+k,'Barrel'+k,V(s*13.6,55,0))
 bone('Fist'+k,'Ram'+k,V(s*13.6,50,0))
 bone('FistTip'+k,'Fist'+k,V(s*13.6,43,0))
 bone('Toe'+k,'Boot'+k,V(s*6,4,-13))
for i in range(6):bone('Wake'+str(i),'',O)
names=list(bind)
# Swatches are authored in gamma, fourth byte = cel family. Skin receives warm shadows.
inks={'i':'160f21','char':'21192b','rub':'2f2939','coal':'413949','fold':'1b192c','n':'33324c','n2':'494962','nh':'64627d','h':'26233e','hs':'484567','hl':'74739c','u':'ffeaca','w':'fffcdf','wr':'c29b7a','s':'f6a563','sm':'d66a43','sd':'943d31','sh':'ffca83','o':'ff5518','v':'c9280f','oh':'ff9632','rd':'8e1c1c','y':'ffc127','g':'bc7114','yl':'fff493','mt':'9199ac','l':'ecf3ff','nav':'202137','fx':'ff5720','fy':'ffb322','fw':'fff8c5'}
def col(c):
 a=255 if c in ('i','sd','wr','l','hl','sh','oh','w','yl') else (205 if c in ('g','y','mt','coal') else (150 if c in ('s','sm') else (0 if c in ('fx','fy','fw') else 78)))
 return list(bytes.fromhex(inks.get(c,c)))+[a]
# Mesh sections remain editable by material and part.
sections=[]
class Section:
 def __init__(self,name,k):
  self.id=name; self.k=k;self.p=[];self.f=[];self.c=[];self.w=[];self.a=bind[k].copy();self.blend=None
  sections.append(self)
 def v(self,p,c):
  q=act(self.a,p);self.p.append(q);self.c.append(col(c))
  j=self.k;t=0
  if self.blend:j,t=self.blend(p)
  self.w.append([names.index(self.k),names.index(j),float(np.clip(t,0,1))]);return len(self.p)-1
 def face(self,*f,flip=False):
  if flip:f=f[::-1]
  for j in range(1,len(f)-1): self.f.append((f[0],f[j],f[j+1]))
def use(k,label=None):
 global m
 m=Section(label or k,k)
def ring(c,rows,n=16,pow=1,ang=(-180,180),shift=0,warp=None,caps=True):
 full=(ang[1]-ang[0])==360
 ts=np.linspace(*ang,n+1)[:n if full else n+1]+shift
 rings=[]
 for j,row in enumerate(rows):
  y,w,d,x,z=(list(row)+[0,0])[:5]
  r=[]
  for i,t in enumerate(ts):
   f=lambda v:np.sign(v)*abs(v)**pow
   p=V(x+w*f(sin(rad(t))),y,z-d*f(cos(rad(t))))
   if warp:p=warp(p,j,t)
   r.append(m.v(p,c(j,t) if callable(c) else c))
  if j:
   for i in range(n):
    a=(i+1)%len(ts)
    m.face(rings[-1][i],r[i],r[a],rings[-1][a])
  rings.append(r)
 if full and caps:
  for r,fl in [(rings[0],False),(rings[-1],True)]:
   h=m.v(np.mean([np.linalg.solve(m.a[:3,:3],m.p[i]-m.a[:3,3]) for i in r],0),c(0,0) if callable(c) else c)
   for i in range(n): m.face(h,r[i],r[(i+1)%n],flip=fl)
 return rings
def band(c,y,h,w,d,x=0,z=0,n=16,p=.72,bevel=.12):
 b=min(bevel,h*.35,w*.45,d*.45)
 ring(c,[(y-h/2,w-b,d-b,x,z),(y-h/2+b,w,d,x,z),(y+h/2-b,w,d,x,z),(y+h/2,w-b,d-b,x,z)],n,p)
def box(c,pos,dims,b=.16):
 x,y,z=pos;w,h,d=dims;band(c,y,h,w/2,d/2,x,z,8,.22,b)
def orb(c,pos,size,n=12,t=8,p=1):
 x,y,z=pos;w,h,d=size;ring(c,[(y+h*sin(a),w*cos(a),d*cos(a),x,z)for a in np.linspace(-1.49,1.49,t)],n,p)
def strip(c,pts,ww,face=(0,0,-1),th=.0):
 pts=np.array(pts,float);v=[]
 for i,P in enumerate(pts):
  a=pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]
  u=unit(np.cross(face,a))*(ww[i] if isinstance(ww,(list,tuple,np.ndarray)) else ww)*.5
  r=[m.v(P-u,c),m.v(P+u,c)]
  if i:m.face(*v,*r[::-1],flip=True)
  v=r
def patch(c,pts,front=(0,0,-1)):
 v=[m.v(p,c) for p in pts];a,b,d=np.array(pts[:3]);m.face(*v,flip=np.dot(np.cross(b-a,d-a),front)<0)
def tube(c,a,b,w,n=8,tip=None):
 a=np.array(a);b=np.array(b);old=m.a
 m.a=old@tr(a,basis(b-a,X if abs(unit(b-a)[0])<.9 else Z));r=w if tip is None else tip
 ring(c,[(0,w,w),(np.linalg.norm(b-a),r,r)],n);m.a=old
def line(c,pts,w=.12,n=6):
 for a,b in zip(pts,pts[1:]):tube(c,a,b,w,n)
def place(p,r):
 global stack
 stack.append(m.a);m.a=m.a@tr(p,r)
def back():m.a=stack.pop()
stack=[]
def body(detail):
 use('Hip','Waist')
 ring('n', [(-6,9,6),(-3,11.5,7.7),(1,11.6,8.1),(6,9,7.2),(8,8,6)],20,.82)
 band('i',5,4.6,11.1,8.32,p=.67)
 band('coal',5,3.1,11.2,8.42,p=.67)
 box('i',(0,5,-8.62),(6,4.6,1))
 box('y',(0,5,-9.1),(5.6,4,.7));box('rub',(.4,5,-9.52),(4.2,2.8,.5))
 box('y',(-1.55,5,-9.95),(2.7,.49,.38))
 for s,k in sides:
  box('i',(s*5.1,5,-7.8),(1.2,5,2))
  for i in range(3):
   a=(44+i*15)*s;place((sin(rad(a))*11.45,5,-cos(rad(a))*8.82),yaw(a)@lean(31))
   box('y',(0,0,0),(1.34,3.65,.44));back()
 use('Strap');ring('o',[(-15,1.4,.25,1,-2.1),(-8,1.5,.24,.5,-1.5),(-3,1.4,.25,0,-1),(2,1.2,.25)],8,.32,warp=lambda p,j,t:p+Y*(p[0]*-.36 if j==0 else 0))
 use('Chest','Singlet')
 m.blend=lambda p:('Hip',(.7-p[1])/7)
 ring('n',[(-6,9,7),(-3,9.6,7.4),(-1,9.2,7.3),(3,10.1,7.1),(6,11.6,7.8),(10,14.1,8.5),(14,15.1,9.1,0,-.65),(17,14,8.8),(20,12,7.6),(21,7,5)],24,.83)
 m.blend=None
 for s,k in sides:
  orb('n',(s*5.6,14,-5.7),(7,5.7,4.5),14)
  if detail:
   for i in range(3):strip('fold',[(s*1,10-i*3,-8.84+i*.53),(s*4,8-i*3,-8+i*.5),(s*7,8.6-i*3,-7+i*.5)],(.12,1.1,.03))
 ring('s',[(16,7,5,0,-5.1),(19,10.7,6,0,-3.6),(21,12.8,6.3),(23,7.3,5.5),(25,5.1,5),(30,4.5,4.1)],24,.88,warp=lambda p,j,t:p+Y*(abs(p[0])*.26 if j==0 else 0))
 for s,k in sides:
  strip('sd',[(0,18.1,-10.18),(s*2,19.1,-9.92),(s*6,19.6,-9.3)],(.05,.6,.04))
  strip('sm',[(s*4,25,-4.35),(s*3.1,21.7,-6.54),(s*1.8,19.35,-9.67)],(.08,1.28,.1))
 use('Chest','LifeJacket')
 def vest(c,rows,extra=0):
  ring(c,[(y,w+extra,d+extra,0,z) for y,w,d,z in rows],32,.86,ang=(25,335),warp=lambda p,j,t:p+Y*max(0,1-abs(180-t)/155)*1.45)
 jacket=[(-3,12,9.2,0),(-1,12.4,9.4,0),(2,12,9,0),(7,13.6,9.38,0),(12,15.1,10,-.47),(17,16.2,10,-.45),(21,14.3,8,0),(22,10,7.4,0)]
 vest('o',jacket);vest('rd',jacket[:2],.11);vest('u',[(9,14.4,9.8,-.23),(12,15.2,10.2,-.48)],.17)
 vest('u',[(4.2,12.9,9.36,0),(6,13.55,9.49,0)],.15)
 for s,k in sides:
  pts=[(s*(w*.48),y,z-d*.96) for y,w,d,z in jacket]
  line('i',pts,.55);line('u',[(x,y,z-.38) for x,y,z in pts],.19)
  if detail:
   for a,b in zip(pts,pts[1:]):
    for f in np.arange(.16,1,1/(b[1]-a[1])):
     p=np.array(a)*(1-f)+np.array(b)*f
     box('w',p-Z*.55,(.54,.26,.22),.04)
   strip('v',[(s*7,1,-8.4),(s*9,5,-8.4),(s*10.5,9,-8.36)],[.05,1.4,.02])
   strip('oh',[(s*7,18,-10),(s*8,15,-9.86),(s*10.5,14,-9.05)],[.01,.46,.02])
   tube('i',(s*9,2,-7.2),(s*9,2,-8.04),.98,10)
   tube('y',(s*9,2,-8),(s*9,2,-8.3),.66)
 ring('o',[(19,10,7),(24,10.6,8),(27,12,9)],20,.95,(37,323),warp=lambda p,j,t:p-Y*(max(0,abs(t-180)-70)*.04))
 ring('u',[(19,9.7,6.8),(24,10.2,7.75),(27,11.55,8.7)],20,.95,(37,323),warp=lambda p,j,t:p-Y*max(0,abs(t-180)-70)*.04)
 for s,k in sides:
  patch('u',[(s*6.8,18,-9.4),(s*6.1,22,-8.1),(s*6.9,26,-7),(s*12.3,24,-3.7),(s*10,21,-7.6)])
  line('i',[(s*6.8,18,-9.4),(s*6.1,22,-8.15),(s*6.9,26,-7),(s*12.3,24,-3.7)],.19)


def legs(s,k,detail):
 use('Thigh'+k)
 m.blend=lambda p:('Hip',(p[1]+4)/8) if p[1]>-5 else ('Shin'+k,(-p[1]-18)/11)
 def fold(p,j,t):
  return p+V(s*.46*sin(rad(t*3+j*60)),.66*sin(rad(t*2+j*67)),.56*sin(rad(t*4+j*43)))
 rows=[(-28,5.5,6),(-26,7,7),(-23,7.9,8.5),(-20,7.1,7.8),(-17,7.6,8.6),(-13,8.3,9),(-8,8.3,8.74),(-4,7.7,8.1),(1,6.3,7),(4,4.4,5.4)]
 ring('n',rows,16,.79,warp=fold)
 ring('u',[(y,w+.24,d+.24) for y,w,d in rows],3,.79,(s*72-10,s*72+10),warp=fold)
 if detail:
  for i in range(4):
   y=-6-i*5
   strip('fold',[(s*-3,y-3,-8.25),(s*1,y,-9.3),(s*5,y+.7,-7.55)],[.1,1.75,.04])
  place((s*6.9,-12,-5.33),yaw(50*s))
  box('fold',(0,0,-.15),(7.32,10.5,2.5),.7)
  box('n',(0,-.27,-1.26),(7.13,9,1.25),.36)
  box('n2',(0,3,-2),(7.36,3.3,.93));tube('y',(0,2.3,-2.43),(0,2.3,-2.78),.52)
  back()
 use('Shin'+k)
 m.blend=lambda p:('Thigh'+k,(p[1]+4)/9)
 ring('n',[(-6,4.3,4.81),(-4,6.3,6.7),(0,7.73,7.9),(4,6.9,7.8)],14,.83,warp=fold)
 ring('u',[(-5,5.4,5.9),(-4,6.63,7.14),(0,8,8.29),(4,7.2,8.2)],3,.83,(s*72-10,s*72+10),warp=fold)
 m.blend=None
 band('fold',-5,3.8,5.65,5.95)
 for a in range(0,360,24):
  place((0,-5,0),yaw(a))
  box('n',(0,0,-5.68),(1.73,3.13,.43))
  back()
 ring('s',[(-23,3,3.6),(-16,3.5,4.2,0,.2),(-11,4.4,5.3,0,.55),(-7,4.5,5.1),(-4,4.3,4.44)],14)
 ring('v',[(-25,4.3,5.4),(-21,4.2,5.1),(-17,4.6,5.4),(-14.7,5.5,6.45)],14,.78)
 band('o',-15,1.35,5.58,6.49)
 box('rub',(0,-19,-5.36),(3,11,1.17))
 band('y',-19.83,2.95,5.02,6.04)
 box('g',(s*4.98,-19.86,-.63),(.65,3.25,3.97))
 box('i',(s*5.35,-19.86,-.63),(.38,2.03,2.36),.1)
 box('g',(s*2.17,-20,-5.72),(3.35,3.3,.7))
 box('i',(s*2.17,-20,-6.16),(2.3,2.1,.5))
 use('Boot'+k)
 ring('i',[(-6,5,8.8,0,-3.6),(-5.65,5.5,9.4,0,-3.8),(-3.2,5.4,9.5,0,-3.78),(-2.5,5.2,9.4,0,-3.77)],16,.58)
 ring('o',[(-3,5.13,9.2,0,-3.65),(-1.1,4.98,8.7,0,-3.88),(1,4.54,7.3,0,-2.48),(3.7,4.3,5.4),(5,4,5.3)],16,.65)
 ring('u',[(-2.73,5.14,4.32,0,-8.79),(-.65,4.92,4.54,0,-8.62),(.54,4.16,4,0,-8.4),(1.13,3.05,3.18,0,-8.58)],16,.64)
 place((0,.74,-4.86),pitch(-30))
 band('y',.51,2.43,5.35,3.4,x=0,z=1.4,n=12,p=.65,bevel=.27)
 for side in [-1,1]:
  box('g',(side*5.14,.57,1.19),(.94,2.65,3.27),.13)
  box('rub',(side*5.61,.57,1.19),(.32,1.63,1.97),.04)
 box('y',(0,1.07,-1.12),(9.48,1.78,2.48));box('g',(s*3.16,1.65,-1.31),(2.62,.54,2.81))
 back()
 if detail:
  for z in [-10,-6,-2,2]:
   box('rub',(0,-4.82,z),(10.98,1.91,2.57))
def arms(s,k,detail):
 use('Shoulder'+k)
 ring('s',[(-19,3.5,3.9),(-17,4.6,4.43),(-15,4.68,4.96,0,-.32),(-12,5.82,6.12,0,-.7),(-9,5.87,6.05,0,-.6),(-6,5.6,5.7),(-3,6.5,6.5),(0,6.2,6.3),(3,5.2,5.3),(5,3.3,4),(6,.82,1)],18,.95)
 orb('s',(s*.22,-2,-.8),(6.71,7.35,6.8),16,10)
 orb('s',(-s*.45,-10.44,-2.04),(5.22,6.85,4.46),14)
 if detail:
  strip('sm',[(s*5.61,-4,-4),(s*4.2,-6.75,-4.95),(s*1.7,-8.5,-6.6)],[.03,.9,.07])
  strip('sm',[(s*5.9,1.28,-2.54),(s*6.97,-2.3,-1.84),(s*6.25,-4.99,-2.86),(s*4.91,-6.27,-4.24)],[.01,1.06,.67,.01],(s,0,-.13))
  strip('sh',[(s*2,3,-5),(s*4.1,.16,-6),(s*4.64,-2,-5.91)],[.01,1.04,.01])
  strip('sd',[(s*3.5,-12,-5.63),(s*3.24,-14.53,-5.1),(s*1.6,-16.62,-4)],[.01,.25,.02])
  strip('sm',[(s*4.7,-8,-4.23),(s*4.9,-11.4,-4.31),(s*4.2,-13,-4.37)],[.02,.47,.01])
 use('Barrel'+k)
 m.blend=lambda p:('Shoulder'+k,(p[1]+3)/6)
 orb('s',(0,.6,0),(4.7,4.7,4.83))
 m.blend=None
 band('i',-3,4.3,5.68,5.91)
 band('v',-5.27,5.5,7.25,7.18,n=12,p=.54,bevel=.6)
 band('o',-3.31,1.3,7.4,7.32,n=12,p=.54)
 band('rub',-10.1,10,6.07,6.41,p=.6)
 band('o',-10,9,6.27,6.72,n=12,p=.47,bevel=.58)
 for side in [1,-1]:
  box('i',(0,-5,side*7.09),(8.2,2.78,.8))
  for i in range(-2,3):box('coal',(i*1.45,-5,side*7.52),(.85,2,.26),.04)
  if side==1:continue
  # front arrow with recessed surround
  box('u',(0,-8.86,-6.79),(2.64,5.02,.32))
  patch('u',[(3.5,-10.44,-7),(0,-14.1,-7.18),(-3.5,-10.44,-7)])
  line('rd',[(-4.26,-13,-6.15),(-4.26,-9,-6.15),(-2.3,-7.4,-6.85)],.14)
 for z in [-2.59,2.59]:
  x=s*7.25
  band('i',-7.2,15.2,1.92,1.92,x,z,12,1)
  band('mt',-7.37,10,2.09,2.09,x,z,12,1)
  for y in [-2.56,-12.2]:
   band('y',y,3.64,2.42,2.42,x,z,10,1,.34)
   band('g',y+.94,.37,2.485,2.485,x,z,10,1)
  band('rub',-.44,1.81,1.84,1.84,x,z,8,1)
  tube('l',(x+s*1.84,-4.54,z-.88),(x+s*1.84,-10.45,z-.88),.21)
  if detail:
   tube('yl',(x+s*2.03,-1.47,z-1.13),(x+s*2.03,-3.42,z-1.13),.21)
   tube('i',(x+s*1.78,-4.51,z+1.08),(x+s*1.78,-10.46,z+1.08),.22)
 use('Ram'+k)
 # Chrome rods descend into sliding wrist. Stowed rods also slide into upper barrels.
 for z in [-2.59,2.59]:
  band('mt',1,14.5,1.48,1.48,s*7.23,z,12,1)
  band('coal',-4.34,2,2.22,2.16,s*7.22,z,10,1)
  band('y',-4.76,.65,2.32,2.26,s*7.22,z,10,1)
 band('i',.5,13,4.25,4.4)
 for y in (-3,-1,1,3,5):band('coal',y,.54,4.62,4.73)
 band('o',-5,4.5,7.85,7.6,n=12,p=.49,bevel=.71)
 band('rd',-6.8,1.16,7.29,7.16,n=12,p=.5)
 box('rub',(0,-5.74,-7.5),(9.82,2.95,.72))
 for j in [-1,0,1]:
  place((j*3.11,-5.74,-7.94),lean(33))
  box('y',(0,0,0),(1.65,3.24,.25),.06);back()
 for z in (-4.2,4.2):
  tube('i',(s*6.86,-5,z),(s*7.99,-5,z),.86)
  tube('mt',(s*7.98,-5,z),(s*8.11,-5,z),.59,6)
 use('Fist'+k)
 band('rub',-3.65,7.74,5.71,5.89,p=.61,bevel=1.18)
 for j in range(4):
  x=(j-1.5)*2.76;y=-6.51+.16*(j-1.3)**2;z=-3.34+.21*(j-1.5)**2
  box('i',(x,y,z),(2.82,5.4,5.18),.56)
  box('coal',(x,y-1.2,z+2.21),(2.48,3.39,5.56),.55)
  box('u',(x,y-.71,z-2.17),(2.47,3.21,2.06),.29)
  box('w',(x,y-2.2,z-1.47),(2.19,.65,2.6),.15)
  box('n',(x,y-1,z+5.43),(2.45,2.85,2.61),.53)
 place((-s*5.42,-4.51,1.23),lean(26*s))
 box('i',(0,0,0),(4.68,6.59,4.66),.97);box('coal',(0,-2.45,.23),(4.39,3.2,4.74),.7);back()


def head(detail):
 use('Head')
 face=[(-.6,.62,1.1,0,-3.82),(-.26,2.03,2.46,0,-3.12),(.7,3.41,3.92,0,-2.08),(2.45,4.91,5.94,0,-.51),(4.86,5.53,6.29,0,-.16),(6.38,5.74,6.11,0,-.07),(7.41,5.87,6.34),(10,5.79,6.26),(12,4.56,5.55),(14,2.29,3.26),(14.7,.41,.83)]
 ring('s',face,40,.86)
 # analytic facial shell
 def surface(x,y):
  w,d,_,z=[np.interp(y,[p[0] for p in face],[(list(p)+[0,0])[i] for p in face]) for i in range(1,5)]
  return z-d*max(0,1-(abs(x)/w)**(2/.86))**(.86/2)
 def draw(c,points,d=.08):
  # conform every edge and interior to the cheek
  a=np.array(points[0]); 
  for b,h in zip(points[1:],points[2:]):
   b=np.array(b);h=np.array(h);n=max(1,round(max(np.linalg.norm(b-a),np.linalg.norm(h-a))*1.62))
   rows=[]
   for i in range(n+1):
    r=[]
    for j in range(n+1-i):
     x,y=a+(b-a)*(i/n)+(h-a)*(j/n);r.append(m.v(V(x,y,surface(x,y)-d),c))
    rows.append(r)
   for i in range(n):
    for j in range(n-i):
     flip=np.linalg.det([b-a,h-a])>0
     m.face(rows[i][j],rows[i+1][j],rows[i][j+1],flip=flip)
     if j<n-i-1:m.face(rows[i][j+1],rows[i+1][j],rows[i+1][j+1],flip=flip)
 for s,k in sides:
  orb('s',(s*5.83,5.21,.12),(1.36,2.27,1.11))
  orb('sm',(s*6.12,5.28,-.46),(.88,1.6,.89))
  line('sd',[(s*6.02,5.83,-1.23),(s*6.55,6.2,-1.16),(s*6.64,5.2,-1.26),(s*6,4.91,-1.41)],.13)
  if s==-1:orb('y',(-6.26,3.55,-.25),(.54,.66,.54))
  def paint(c,pts,d=.08):draw(c,[(s*x,y) for x,y in pts],d)
  paint('sm',[(.19,6.16),(1.7,7.94),(4.96,7.96),(4.11,6.15),(1.17,5.71)],.065)
  paint('sd',[(.72,6.68),(1.3,7.05),(4.01,7.32),(4.5,6.92),(1.2,6.33)],.09)
  paint('i',[(.39,6.62),(1.1,7.38),(3.87,8.19),(5.17,7.88),(3.85,7.72),(1.6,6.56)],.21)
  paint('i',[(.44,6.68),(3.94,7.88),(.24,7.32)],.2)
  paint('sd',[(.9,5.39),(3.21,4.89),(3.85,5.38),(2.87,5.16)],.09)
  if detail:
   paint('sd',[(4.06,5.86),(4.8,6.35),(4.36,5.79)],.13)
   paint('sm',[(2.78,4.45),(4.94,5.43),(4.38,4.35)],.065)
   for j in range(3):paint('sd',[(3.15+j*.31,5.1+j*.09),(3.04+j*.31,4.57+j*.09),(3.27+j*.31,4.89+j*.09)],.095)
  if s==-1:
   paint('wr',[(2.62,3.1),(5.1,3.44),(5.21,4.41),(2.67,4.13)],.105)
   paint('w',[(2.54,3.23),(5.07,3.56),(5.11,4.5),(2.65,4.23)],.152)
  use('Look','Eyes'+k)
  def lid(c,pts,d):
   v=[]
   for x,t,b in pts:
    r=[m.v((x*s,y-6.5,surface(x,y)-d),c) for y in (b,t)]
    if v:m.face(*v,*r[::-1],flip=s<0)
    v=r
  lid('i',[(.52,5.88,5.87),(1.33,6.22,5.43),(2.53,6.76,5.36),(3.78,7.02,5.58),(4.63,7.07,6.48),(4.92,7.28,7.26)],.205)
  lid('w',[(.78,5.91,5.89),(1.4,6.03,5.59),(2.54,6.48,5.45),(3.68,6.69,5.78),(4.22,6.76,6.45)],.259)
  for c,x,y,rx,ry,d in [('i',2.34,6.01,.75,.72,.32),('g',2.34,6.01,.57,.58,.39),('y',2.34,5.81,.53,.33,.43),('i',2.31,6.08,.32,.48,.47),('w',2.53,6.27,.169,.17,.56)]:
   lid(c,[(x+rx*cos(t),min(y+ry*sin(t),6.07+.385*(x+rx*cos(t)-1.42)),y-ry*sin(t)) for t in np.linspace(3.11,.032,9)],d)
  use('Head','Profile'+k)
 # wedge nose, teeth and soul patch
 nose=[(0,4.29,-7.94),(-.85,4.02,-6.44),(0,6.77,-6.28),(.85,4.02,-6.44),(0,3.83,-6.58)]
 for i,c in enumerate(['sm','s','sd','sd']):patch(c,[nose[0],nose[i+1],nose[(i+1)%4+1]])
 draw('sd',[(-1.03,4.1),(-.59,4.25),(-.39,4.06)])
 draw('sd',[(.46,4.08),(.91,4.17),(1.13,4.03)])
 draw('sm',[(-1.54,1.2),(1.8,1.37),(.47,.98),(-.59,.93)])
 use('Smile')
 def grin(c,pts,d):
  v=[]
  for x,a,b in pts:
   r=[m.v((x,y-2.7,surface(x,y)-d),c) for y in (b,a)]
   if v:m.face(*v,*r[::-1])
   v=r
 grin('i',[(-3,3.2,3.19),(-2.63,3.32,2.62),(-1.64,3.01,1.97),(-.52,2.9,1.68),(.9,2.95,1.74),(2,3.13,2.05),(2.98,3.35,3.31)],.16)
 grin('w',[(-2.65,3.05,2.97),(-1.61,2.79,2.21),(-.51,2.68,1.98),(.97,2.71,2.07),(1.9,2.93,2.39),(2.63,3.14,3.11)],.215)
 grin('wr',[(-2.22,2.71,2.62),(-1.57,2.46,2.39),(-.85,2.4,2.396)],.282)
 use('Head','Chin')
 ring('h',[(-1.1,.23,.44,0,-4.16),(-.55,1.75,1.94,0,-3.79),(.24,2.98,2.91,0,-3.15),(1.1,3.68,3.99,0,-2.2)],16,.9,warp=lambda p,j,t:p+Y*(abs(p[0])*.39-.67+cos(t)*.19 if j==3 else abs(p[0])*.27))
 for s,k in sides:
  draw('h',[(s*.08,.3),(s*.72,1.22),(s*1.4,.41),(s*2.6,.72),(s*.95,-.3)],.166)
  for j in range(3):draw('h',[(s*(1.46+j*.37),.92+j*.21),(s*(1.48+j*.37),.44+j*.16),(s*(1.6+j*.37),.52+j*.21)],.147)
 use('Head','Crest')
 ring('h',[(3,6.06,6.7,0,.71),(7,6.72,7.48,0,.53),(11,7.24,7.5),(14,6,6),(15.5,2.84,4)],24,1,(72,288))
 ring('h',[(9,6.3,6.8),(12,6.72,7.42),(14.9,5.68,5.66),(16.4,2,3)],20)
 ring('o',[(7.8,7.09,7.46),(9.24,7.34,7.57),(10.87,6.94,7.14)],26,.92,warp=lambda p,j,t:p+Y*(p[0]*-.095+cos(rad(t))*1.02))
 def lock(a,b,c,w,ivory=False,mark=True):
  a,b,c=map(np.array,(a,b,c));axis=unit(c-a);up=unit(np.cross(axis,X if abs(axis@X)<.76 else Z));d=unit(np.cross(axis,up))
  pts=[];v=[]
  for j,t in enumerate([0,.31,.54,.77,.92,1.]):
   q=(1-t)**2*a+2*(1-t)*t*b+t*t*c
   g=w*(.74,1,.84,.46,.15,.009)[j]
   cur=[]
   for i in range(7):
    point=q+g*(cos(2*pi*i/7)*up+sin(2*pi*i/7)*d*.74)
    cur.append(m.v(point,'u' if ivory else 'h'))
   if v:
    for i in range(7):m.face(v[i-1],v[i],cur[i],cur[i-1])
   pts.append(q);v=cur
  if mark and detail:
   offset=unit(np.cross(unit(np.cross(axis,-Z)),axis))
   strip('w' if ivory else 'hs',[pts[i]+offset*w*e for i,e in zip([0,1,2,3,4],[.73,.92,.86,.49,.13])],[.01,.48*w,.25*w,.1*w,.01])
 for s,k in sides:
  lock((s*5.27,10,-2.4),(s*6.25,7.57,-3.9),(s*5.31,4.08,-3.49),1.46)
  lock((s*4.6,10,-3.42),(s*7.54,11,-6.53),(s*7.92,6.4,-4.42),1.62)
  for j in range(4):
   lock((s*(4.3-j*.35),6+j*1.92,2),(s*(7+j),3+j*2.75,6.9),(s*(7.2+j*.85),1+j*3.9,10.3+j*1.19),2.14+j*.23)
  lock((s*3.1,12,-2),(s*7.3,10,1),(s*9.62,16.4,4),2.67)
  lock((s*2,12,-3.7),(s*7.52,15,-3.84),(s*8.61,17.6,-1.1),2.47)
  lock((s*2.7,12,-3.7),(s*6,12,-7.88),(s*9.14,9.06,-6),1.83)
 for j in range(5):
  x=(j-2)*2
  lock((x*.79,11.6,-4),(x*1.4-2,16.9,-1),(x*1.58-3,16.86+1.6*cos(j*3),6.5+sin(j)*4.1),2.72)
 lock((.23,10.65,-5.42),(-.67,15,-8.55),(-4.31,17.86,-2.11),1.79,True)
 lock((1.55,10.04,-5.07),(-.21,14.96,-9.19),(-5.64,7.68,-7.19),1.5,True)
 lock((.96,10.95,-6.13),(-2,12.2,-9.62),(-2.63,6.73,-7.54),1.19,True)
 lock((.94,11.53,-6.13),(1.38,10.15,-8.84),(.35,8.02,-7.55),1.01,True)
 orb('o',(0,7.75,7),(2.21,1.64,2.16))
 for j,k in enumerate(('TieA','TieB')):
  use(k)
  ring('o' if j==0 else 'v',[(-22,1.43,.18,1,4),(-18,1.56,.19,1,1.4),(-13,1.58,.21,-.5,.24),(-8,1.52,.21,-.7,1.25),(-3,1.47,.23,.6,1.8),(1,1,.24)],8,.45,warp=lambda p,l,t:p-Y*p[0]*.86 if l==0 else p)


def model(detail=True):
 sections.clear()
 body(detail);head(detail)
 for s,k in sides:legs(s,k,detail);arms(s,k,detail)
 for i in range(6):
  use('Wake'+str(i))
  # flow ribbon, root at leading edge. Shape animates on 6 distinct trails, always clears with pose.
  a=[(0,.12,0),(-.11,.36,0),(-.36,.55,0),(-.69,.64,0),(-1,.58,0)]
  strip(('fx','fy','fw')[i%3],a,[.002,.17,.26,.12,.002])
  strip('fw',[(x,y*.84-.12,z-.004)for x,y,z in a],[.001,.12,.07,.02,.001])
  strip('fy',[(-.44,.91,0),(-.66,.91,0),(-.9,.86,0)],[.001,.12,.003])
def P(base=None,**kw):
 d=dict(hip=(-2,45),turn=42,tor=26,bend=14,roll=0,look=52,nod=4,eyes=1,mouth=1,
        r=(8,64,-20),l=(31,83,10),er=(-1,-1,-1),el=(-.3,-1,.8),
        a=(-24,6,28,0),b=(23,6,76,0),z=10,knee=0,kneelift=0,ram=0,twist=-46,tie=0,strap=0)
 if base is not None:d.update(base)
 d.update(kw);return {k:np.array(v,float) for k,v in d.items()}
idle=P()
def solve(d,t=0):
 q={};p=V(*d['hip'],0)
 h=lean(d['bend']*.55)@yaw(d['turn'])
 c=lean(d['bend'])@yaw(d['tor'])@pitch(d['roll'])
 q['Hip']=tr(p,h);q['Chest']=tr(p+12*h@Y,c)
 q['Head']=tr(act(q['Chest'],V(0,26,-1)),lean(d['nod'])@yaw(d['look']))
 for k,y,v in [('Look',6.5,d['eyes']),('Smile',2.7,d['mouth'])]:
  q[k]=q['Head']@tr(Y*y,np.diag([1,float(v),1]))
 for i,k in enumerate(['TieA','TieB']):
  q[k]=q['Head']@tr(V(0,7.6,6))@tr(O,pitch(-79+27*i+8*sin(.112*t+i)+d['tie'])@lean(15-23*i)@yaw(-28))
 q['Strap']=q['Hip']@tr(V(3.8,4,-8),pitch(16+d['strap']+6*sin(.157*t))@lean(-7))
 for s,k in sides:
  x,y,u,v=d['a' if s<0 else 'b'];foot=V(x,y,s*d['z']);
  if 'soles' in globals():foot[1]=max(y,-np.min(soles[k]@(lean(v)@yaw(u))[1]))
  start=p+h@(X*6*s)
  knee=ik(start,foot,V(1 if s>0 else -.55,.07+d['kneelift'],s*.85+d['knee']),24,24)
  for key,a,b in [('Thigh',start,knee),('Shin',knee,foot)]:
   q[key+k]=limb(a,b,yaw(u)@X)
   q[key+k][:3,1]*=np.linalg.norm(a-b)/24
  q['Boot'+k]=tr(foot,lean(v)@yaw(u))
  q['Toe'+k]=q['Boot'+k]@tr(V(0,-2,-13))
  shoulder=act(q['Chest'],V(13.6*s,18,0))
  fist=d[k.lower()]
  a=fist-shoulder;D=np.linalg.norm(a)
  if D>44:fist=shoulder+unit(a)*44
  elbow=ik(shoulder,fist,d['e'+k.lower()],max(18,np.linalg.norm(shoulder-fist)-18.98),19)
  outward=V(.33,.04,1)
  q['Shoulder'+k]=limb(shoulder,elbow,yaw(d['tor'])@X)
  q['Shoulder'+k][:3,1]*=np.linalg.norm(elbow-shoulder)/18
  b=limb(elbow,fist,outward)
  b[:3,:3]=b[:3,:3]@yaw(d['twist'] if s<0 else 52)
  q['Barrel'+k]=b
  q['Ram'+k]=tr(fist+b[:3,:3]@Y*(8-(d['ram'] if s<0 else 0)),b[:3,:3])
  q['Fist'+k]=q['Ram'+k]@tr(-5*Y)
  q['FistTip'+k]=q['Fist'+k]@tr(-9*Y)
 for i in range(6):q['Wake'+str(i)]=tr(O,np.eye(3)*.00001)
 return q
def mesh():
 global verts,cols,inds,norms,weights,soles
 soles={k:np.array(next(sec.p for sec in sections if sec.id=='Boot'+k))-bind['Boot'+k][:3,3] for s,k in sides}
 verts=[];cols=[];inds=[];weights=[]
 for sec in sections:
  f=np.array(sec.f)+len(verts);inds.extend(f);verts.extend(sec.p);weights.extend(sec.w);cols.extend(sec.c)
 verts=np.array(verts);cols=np.array(cols);weights=np.array(weights);inds=np.array(inds)
 a,b,c=verts[inds].transpose(1,0,2)
 face=np.cross(b-a,c-a);mag=np.linalg.norm(face,axis=1)
 keep=mag>1e-7;inds=inds[keep];face=face[keep]/mag[keep,None]
 norms=np.zeros_like(verts)
 for k in range(3):np.add.at(norms,inds[:,k],face)
 norms/=np.maximum(1e-8,np.linalg.norm(norms,axis=1,keepdims=True))
 print(len(verts),'vertices',len(inds),'triangles',len(face)-sum(keep),'reduced')
def bake(q):
 M=np.array([q[k]@np.linalg.inv(bind[k])for k in names])
 ids=weights[:,:2].astype(int);t=weights[:,2,None,None]
 mat=M[ids[:,0]]*(1-t)+M[ids[:,1]]*t
 return ((mat[:,:3,:3]@verts[:,:,None])[:,:,0]+mat[:,:3,3],(mat[:,:3,:3]@norms[:,:,None])[:,:,0])
def init():
 import moderngl as gl
 global ctx,prog,vao,buf
 ctx=gl.create_standalone_context()
 prog=ctx.program(vertex_shader="""#version 330
 in vec3 p,n; in vec4 c; uniform vec3 shift;uniform vec3 scale;
 uniform float thick;
 out vec4 color;out vec3 norm;
 void main(){
  norm=n;color=c;
  gl_Position=vec4((p+normalize(n)*thick*step(.1,c.a)-shift)*scale,1.);
 }""",fragment_shader="""#version 330
 in vec4 color; in vec3 norm; uniform float thick; out vec4 o;void main(){
  vec3 n=norm;vec4 c=color;
  vec3 l=normalize(vec3(-.26,.75,-.52)),normal=normalize(n);
  float h=dot(normal,l);float x=c.a;
  vec3 rgb=c.rgb*(h>.14?vec3(1):h>-.43?vec3(.67,.56,.65):vec3(.39,.32,.49));
  if(x>.5&&x<.7) rgb=c.rgb*(h>-.12?vec3(1):h>-.66?vec3(.81,.64,.65):vec3(.54,.36,.43));
  if(x>.73&&x<.9&&h>.73) rgb=mix(rgb,vec3(1,.96,.8),.63);
  if(x>.92||x<.1)rgb=c.rgb;
  o=vec4(thick>0?vec3(.066,.042,.105):rgb,1);}""")
 buf=ctx.buffer(reserve=len(verts)*10*4)
 vao=ctx.vertex_array(prog,[(buf,'3f 3f 4f','p','n','c')],ctx.buffer(inds.astype('i4').tobytes()))
 ctx.enable(gl.DEPTH_TEST)
 ctx.front_face='cw'
def shot(q,w=640,h=760,cx=0,cy=54,span=120,a=0,thick=.23,aa=1.5):
 from PIL import Image
 import moderngl as gl
 w1,h1=int(w*aa),int(h*aa)
 p,n=bake(q);M=yaw(a)
 buf.write(np.concatenate((p@M.T,n@M.T,cols/255),1).astype('f4').tobytes())
 tar=ctx.simple_framebuffer((w1,h1));tar.use();tar.clear(.87,.86,.83)
 prog['scale'].value=(2*h/w/span,2/span,.0025);prog['shift'].value=(cx,cy,0)
 prog['thick'].value=0.;ctx.disable(gl.CULL_FACE);vao.render()
 if thick:
  ctx.enable(gl.CULL_FACE);ctx.cull_face='front';prog['thick'].value=thick;vao.render()
 im=Image.frombytes('RGB',(w1,h1),tar.read()).transpose(Image.Transpose.FLIP_TOP_BOTTOM).resize((w,h),Image.Resampling.LANCZOS);tar.release()
 return im
def montage(ims,cols):
 from PIL import Image
 w,h=ims[0].size;im=Image.new('RGB',(cols*w,math.ceil(len(ims)/cols)*h),'#dedbd5')
 for i,v in enumerate(ims):im.paste(v,((i%cols)*w,(i//cols)*h))
 return im
def trials():
 model(False);mesh();init()
 q=solve(idle)
 montage([shot(q,520,600,cx=3),shot(q,520,600,cx=3,a=-34)],2).save(out/'Block.png')
 model(True);mesh();init()
 montage([shot(q,560,720,cx=3),shot(q,560,720,cx=3,a=-32)],2).save(out/'Test.png')
 cx,cy,_=q['Head'][:3,3]
 montage([shot(q,510,480,cx=(yaw(a)@q['Head'][:3,3])[0],cy=cy+6,span=26,a=a,thick=.098) for a in [-47,0]],2).save(out/'TestHead.png')
if __name__=='__main__':trials()

