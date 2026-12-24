"""Forge Duel. Metres, Unity frame +Y up, +Z forward. Offline authoring."""
import sys,json,os
from pathlib import Path
import numpy as np
from math import *
from scipy.spatial.transform import Rotation
from PIL import Image
A=lambda *p:np.array(p,float)
I=np.eye(3)
X,Y,Z=I
def norm(p):return p/max(np.linalg.norm(p),1e-12)
def rot(axis,a):return Rotation.from_rotvec(axis*radians(a)).as_matrix()
def rx(a):return rot(X,a)
def ry(a):return rot(Y,a)
def rz(a):return rot(Z,a)
def frame(y,x=X):
 y=norm(y)
 if abs(y@norm(x))>.98:x=Z
 z=norm(np.cross(x,y));return np.stack((np.cross(y,z),y,z),1)
def mix(a,b,t):return a+(b-a)*t
def smooth(t):
 t=min(1,max(t,0));return t*t*(3-2*t)
def put(file,obj):
 with open(file,'w') as f:json.dump(obj,f,separators=(',',':'),default=lambda x:x.tolist())
class Shape:
 def __init__(m):
  m.v=[];m.uv=[];m.f=[];m.w=[];m.reg('World')
 def reg(m,b,p=None,r=I,other=None):
  m.b=b;m.p=A(0,0,0) if p is None else p;m.r=r;m.other=other
 def grid(m,col,rows,rev=False):
  a=len(m.v);nr=len(rows);nc=len(rows[0]);r,c=divmod(col,8)
  for j,row in enumerate(rows):
   for k,p in enumerate(row):
    m.v.append(m.p+m.r@p);m.uv.append(((c+.065+.87*k/(nc-1))/8,(r+.065+.87*j/(nr-1))/4))
    m.w.append((m.b,None,0) if not m.other else (m.b,m.other[0],m.other[1](p)))
    if j*k:
     h=a+j*nc+k;f=[h-1-nc,h-nc,h,h-1]
     if rev:f.reverse()
     m.f.append(f)
 def loft(m,col,rings,n=16,func=None,arc=(-pi,pi),cap=True):
  # radius x, radius z, offset x, offset z
  rows=[]
  for j,ring in enumerate(rings):
   y,w,d,x,z=(*ring,*([0]*(5-len(ring))))
   row=[]
   for t in np.linspace(*arc,n+1):
    p=A(w*sin(t)+x,y,d*cos(t)+z)
    row.append(func(p,t,j) if func else p)
   rows.append(row)
  m.grid(col,rows)
  if cap:
   for k in [0,-1]:
    e=rows[k];h=len(m.v);mid=np.mean(e[:-1],axis=0)
    for p in [mid,*e]:
     dv=p-mid;m.v.append(m.p+m.r@p);m.uv.append(((col%8+.5+dv[0]*.44/max(rings[k][1],.001))/8,(col//8+.5+dv[2]*.44/max(rings[k][2],.001))/4))
     m.w.append((m.b,None,0) if not m.other else (m.b,m.other[0],m.other[1](p)))
    for j in range(n):
     f=[h,h+j+1,h+j+2];m.f.append(f if k else f[::-1])
 def ball(m,col,p,s,n=10,r=I,l=6):
  old=m.p,m.r,m.other;m.p=m.p+m.r@p;m.r=m.r@r
  if m.other:m.other=(old[2][0],lambda q:old[2][1](p+r@q))
  m.loft(col,[(s[1]*sin(t),s[0]*cos(t),s[2]*cos(t)) for t in np.linspace(-1.43,1.43,l)],n)
  m.p,m.r,m.other=old
 def band(m,col,y,h,w,d,b=.005,n=18):
  b=min(h*.32,b)
  m.loft(col,[(y-h*.5,w-b,d-b),(y-h*.5+b,w,d),(y+h*.5-b,w,d),(y+h*.5,w-b,d-b)],n)
 def line(m,col,points,r,n=6,axis=None):
  p=np.array(points);lens=np.gradient(p,axis=0);rows=[]
  for i,u in enumerate(lens):
   a=frame(u,axis if axis is not None else (X if abs(norm(u)@X)<.9 else Z))
   axis=a[:,0];s=r if np.isscalar(r) else r[i]
   if np.isscalar(s):s=(s,s)
   rows.append([p[i]+a@A(s[0]*sin(t),0,s[1]*cos(t)) for t in np.linspace(0,2*pi,n+1)])
  m.grid(col,rows)
 def box(m,col,p,s,r=I,b=.003):
  u,v,w=s;b=min(b,u*.4,v*.4,w*.4)
  rows=[]
  for y,z in [(-v,b),(-v+b,0),(v-b,0),(v,b)]:
   a=u-z;c=w-z
   rows.append([p+r@A(x,y,t) for x,t in [(-a+b,c),(a-b,c),(a,c-b),(a,b-c),(a-b,-c),(b-a,-c),(-a,b-c),(-a,c-b),(-a+b,c)]])
  m.grid(col,rows)
  for j in (0,-1):
   a=len(m.v);l=rows[j][:-1]
   for k,p0 in enumerate(l):
    m.v.append(m.p+m.r@p0);m.uv.append(((col%8+.5+.4*sin(.785*k))/8,(col//8+.5+.4*cos(.785*k))/4));m.w.append((m.b,None,0))
   for k in range(1,7):
    f=[a,a+k,a+k+1];m.f.append(f if j else f[::-1])
 def save(m,path,bones):
  inds=list(bones)
  v=np.array(m.v);w=np.array([(inds.index(i),inds.index(j) if j else 0,t) for i,j,t in m.w])
  f=[]
  for face in m.f:
   f.append(face[:3])
   if len(face)==4:f.append([face[2],face[3],face[0]])
  f=np.array(f);a,b,c=v[f].transpose(1,0,2)
  area=np.linalg.norm(np.cross(b-a,c-a),axis=1)
  f=f[area>1e-10];print(path.stem,len(v),len(f),'culled',sum(area<=1e-10))
  from Surface import shade
  ao=shade(v,f,np.array(m.uv),w,inds,path.stem) if 'draft' not in sys.argv else np.ones(len(v))
  put(path,dict(ao=ao.round(3),v=v.round(6).flatten(),uv=np.array(m.uv).round(6).flatten(),w=w.round(5).flatten(),tri=f.flatten(),quads=m.f))
def rig(E):
 # shoulder height 1.42 / 1.70. Feet and hands lock independently.
 s=1.18 if E else 1
 b={}
 def bone(name,p,parent=''):b[name]=(parent,p*s)
 bone('Pelvis',A(0,.92,0));bone('Chest',A(0,1.105,0),'Pelvis');bone('Head',A(0,1.495,0),'Chest')
 for k,d in (('L',-1),('R',1)):
  bone('Thigh'+k,A(d*(.134 if E else .119),.905,0),'Pelvis')
  bone('Shin'+k,A(d*.166,.493,0),'Thigh'+k);bone('Foot'+k,A(d*.185,.09,0),'Shin'+k)
  bone('Skirt'+k,A(.10*d,1.02,0),'Pelvis')
  bone('Upper'+k,A((.237 if E else .195)*d,1.405,0),'Chest')
  bone('Fore'+k,b['Upper'+k][1]/s+A(d*.121,-.334,0),'Upper'+k)
  bone('Hand'+k,b['Fore'+k][1]/s+A(d*.083,-.292,0),'Fore'+k)
  if E:bone("Mantle"+k,b["Upper"+k][1]/s,"Chest")
  if not E:
   bone('Tail'+k,A(.04,1.513,-.15),'Chest')
   bone('Fly'+k,A(.208 if k=='R' else .166,1.45 if k=='R' else 1.392,-.32),'Tail'+k)
  bone('Vent'+k,A(.1*d,1.019,-.07),'Pelvis')
  bone('Flap'+k,A(.098*d,1.019,.086),'Pelvis')
  if E:bone('Wing'+k,A(d*.32,1.38,0),'Mantle'+k)
 bone('Grip',A(.4,1.02,.54))
 for k in ('HandR','HandL'):
  _,p=b.pop(k);b[k]=('Grip',p)
 if not E:
  for i in range(4):
   bone('Digit'+str(i),b['HandL'][1]+A(-.034,-.036,.04-.026*i),'HandL')
   bone('Pad'+str(i),b['HandL'][1]+A(.018,-.041,.04-.026*i),'Digit'+str(i))
 return b
def posefile(b):return [dict(name=k,parent=p,rest=v) for k,(p,v) in b.items()]

if __name__=='__main__':
 from Chisel import weapon
 from Costume import garment
 from Surface import paint
 out=Path(sys.argv[1]);paint(out)
 for e,name in enumerate(('Shijian','Xuanzhen')):
  b=rig(e);put(out/(name+'Rig.json'),posefile(b))
  garment(e,b).save(out/(name+'.json'),b)
  weapon(e).save(out/(name+'Dao.json'),b)
