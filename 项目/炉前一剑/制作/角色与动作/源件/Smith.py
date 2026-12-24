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
# legend: indigo, dark, piping, jade, skin, leather, bronze, gilt; coal, red, under, cream ...
pal="""39416a 232840 94b4d1 249997 c68154 664031 c48846 f3bf68
302938 a73127 59202a ebd2af 14141d 4c3840 362927 d8a158
fff2d5 758599 cbdfea f9ffff 433939 464050 1d555b ff9d28
202739 313551 146467 8a4a38 8b2b28 c24b30 93826e 000007""".split()
def atlas(folder):
 rng=np.random.default_rng(4312);n=256
 rgba=np.empty((n*4,n*8,4),np.uint8);data=rgba.copy()
 y,x=np.mgrid[:n,:n]
 for i,s in enumerate(pal):
  r,c=divmod(i,8)
  cloth=i in (0,1,2,3,8,11,21,25,26)
  metal=i in (6,7,9,10,12,17,18,19,24,28,29,30)
  gl=.2 if cloth else .57 if metal else .31
  rgb=np.array(list(bytes.fromhex(s)))
  def grain(k):return np.array(Image.fromarray(rng.normal(0,1,(k,k)).astype('f')).resize((n,n),3))
  noise=grain(n);wave=grain(9)*.029+grain(39)*.023+noise*.032
  if cloth:wave+=.049*(np.cos((x+y)*2.1)+np.sin((x-y)*1.55))
  if i==15:wave+=.135*np.cos(x*1.36)+.1*np.cos(x*.38)+.12*np.cos(y*.64)*np.sin(x*.38)
  if metal:wave+=np.maximum(0,grain(51)-1.34)*.085+.06*np.sin(.025*x-.014*y)+.02*np.sin(.6*y)
  if i in (6,7,17,18,19):wave+=.13*np.cos(.059*y+.005*x)
  v=rgba[n*r:n*r+n,n*c:n*c+n];w=data[n*r:n*r+n,n*c:n*c+n]
  v[:,:,:3]=np.clip(rgb*(1+wave[:,:,None]),0,255);v[:,:,3]=255
  w[:,:,0]=105 if i in (6,7,17,18,19) else 49 if metal else 0
  w[:,:,1:3]=0;w[:,:,3]=np.clip(255*(gl+wave*.33),0,255)
 for name,img in [('Lacquer',rgba),('Temper',data)]:Image.fromarray(img[::-1]).save(folder/(name+'.png'))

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
  put(path,dict(v=v.round(6).flatten(),uv=np.array(m.uv).round(6).flatten(),w=w.round(5).flatten(),tri=f.flatten(),quads=m.f))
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
  if not E:bone('Tail'+k,A(.036,1.50,-.16),'Chest')
 bone('Grip',A(.4,1.02,.54))
 for k in ('HandR','HandL'):
  _,p=b.pop(k);b[k]=('Grip',p)
 return b
def posefile(b):return [dict(name=k,parent=p,rest=v) for k,(p,v) in b.items()]
def garment(E,b,coarse):
 m=Shape();s=1.18 if E else 1; C=8 if E else 0
 def reg(bn,p=A(0,0,0),r=I,other=None):m.reg(bn,p*s,r*s,other)
 def joint(bn,r=I,other=None):reg(bn,b[bn][1]/s,r,other)
 reg('Chest',other=('Pelvis',lambda p:1-smooth((p[1]-1.04)/.19)))
 m.loft(C,[(.91,.14,.10),(1.035,.17,.135),(1.088,.156,.119),(1.115,.181,.128), (1.145,.164,.12),(1.25,.195,.144),(1.34,.211,.149),(1.397,.224,.122),(1.438,.167,.109),(1.476,.092,.083)],28,lambda p,t,j:p+A(0,.011*sin(3*t+j*.6),.007*sin(5*t+j*.3)))
 reg('Pelvis')
 m.loft(C,[(.804,.134,.084),(.9,.15,.098),(1.05,.166,.129)],24)
 if coarse:m.band(21 if E else 5,1.064 if E else 1.08,.105,.201 if E else .182,.16 if E else .141)
 reg('Head');m.band(8 if E else 4,1.505,.2,.091,.094)
 for k,d in [('L',-1),('R',1)]:
  U,F,H,T,S,B,K=[i+k for i in ('Upper','Fore','Hand','Thigh','Shin','Foot','Skirt')]
  joint(U,rz(d*19.92), (F,lambda p:.48*smooth((-p[1]-.295)/.083)))
  w=.104 if E else .084
  m.loft(C,[(-.357,w*.88,w*.84),(-.324,w*1.03,w),(-.28,w*1.1,w*.97),(-.24,w*.94,w*.97),(-.196,w*1.04,w),(-.122,w,w),(-.027,w,w*1.08),(.04,w*.85,w*.9),(.067,w*.5,w*.52),(.074,.023,.024)],18,lambda p,t,j:p+A(.005*cos(4*t+j),.014*sin(2*t+j),.01*sin(t*4-j*.84)))
  m.band(8 if E else 1,-.312,.052,w*1.13,w*1.09)
  joint(F,rz(d*15.87),(U,lambda p:.46*smooth((p[1]+.065)/.08)))
  m.loft(8 if E else 4,[(-.32,.044,.045),(-.233,.046,.05),(-.13,.057,.064),(-.05,.062,.062),(.015,.057,.058),(.045,.042,.044)],16)
  if coarse:m.band(9 if E else 13,-.214,.18,.077 if E else .054,.08 if E else .057)
  if coarse:joint(H);m.ball(12,A(0,0,0),(.062,.053,.07))
  joint(T,rz(d*6.52 if not E else d*4.44),(S,lambda p:.45*smooth((-p[1]-.36)/.11)))
  w=.149 if E else .119
  m.loft(8 if E else 25,[(-.49,.068,.075),(-.466,.087,.084),(-.429,w*.84,.117),(-.394,w,.126),(-.347,w*1.04,.135),(-.27,w*.945,.116),(-.126,w*.767,.117),(-.02,w*.57,.109),(.052,w*.46,.079)],20,lambda p,t,j:p+A(.013*cos(t*3+j),.022*sin(t*3+j*.78),.014*sin(5*t-j*.88)))
  joint(S,rz(d*2.7),(T,lambda p:.42*smooth((p[1]+.079)/.098)))
  m.loft(11 if not E else 8,[(-.41,.054,.055),(-.3,.052,.057),(-.208,.06,.067,0,-.013),(-.146,.067,.078,0,-.013),(-.067,.071,.071),(.03,.075,.078)],16)
  m.band(C,-.086,.084,.085,.095)
  joint(B,other=(S,lambda p:.93*smooth((p[1]-.022)/.107)))
  def shoe(p,t,j):return p+A(.006*sin(t*2),max(0,-.34+cos(t))*.018 if j<3 else 0,0)
  w=.088 if E else .074
  m.loft(30, [(-.09,w*.96,.134,0,.05),(-.082,w,.144,0,.05),(-.066,w,.144,0,.05),(-.061,w*.985,.14,0,.05)],20,shoe)
  m.loft(13,[(-.063,w,.14,0,.05),(-.022,w,.14,0,.05),(-.002,w*.94,.131,0,.049),(.026,w*.905,.096,0,.017),(.057,w*.88,.076),(.12,.063,.067)],20,shoe)
  m.band(14,.084,.063,.069,.075)
  m.band(13,.049,.017,.071,.077);m.band(14,.12,.012,.065,.069)
  m.loft(14,[(.102,.065,.064),(.143,.06,.064),(.164,.052,.06)],14)
  if not E:
   joint(K)
   for a1,a2 in [(.018,1.69),(1.68,pi-.013)]:
    def skirt(p,t,j):
     return p+A(.009*sin(t*7),(.012*sin(3*t)+.017*cos(t*5))*(1-j/4),.011*cos(t*6))
    rows=[]
    for v in (0,.035,.45,.77,1):
     r=.182+.136*(1-v)
     row=[]
     for u in np.linspace(0,1,14):
      t=d*mix(a1+.137*(1-v),a2,u if d==1 else 1-u)
      row.append(skirt(A(r*sin(t)-d*.1,-.42+.455*v,(.135+.097*(1-v))*cos(t)),t,v*4))
     rows.append(row)
    m.grid(0,rows[1:]);m.grid(2,rows[:2]);m.grid(1,[[p*A(.981,1,.979) for p in row] for row in rows],True)
    for l in (0,-1):
     edge=[row[l] for row in rows]
     m.line(2,edge,.009,6)
    m.line(2,rows[0],.006,6)
 if not E:
  reg('Head')
  m.loft(4,[(1.486,.054,.06,0,.033),(1.55,.088,.097,0,.017),(1.638,.098,.115),(1.732,.093,.098),(1.772,.04,.062)],28)
  if coarse:m.band(3,1.519,.119,.116,.135);m.band(3,1.459,.071,.142,.153)
  m.loft(15,[(1.653,.248,.248),(1.665,.264,.264),(1.681,.253,.253),(1.799,.05,.05)],48)
  m.band(6,1.801,.051,.045,.045)
 else:
  reg('Head')
  m.loft(12,[(1.47,.062,.079,0,.05),(1.515,.101,.11,0,.043),(1.632,.119,.144,0,.015),(1.68,.104,.105)],14)
  m.loft(9,[(1.616,.147,.17),(1.68,.127,.155),(1.72,.099,.125),(1.744,.056,.069),(1.75,.02,.02)],24)
  for d in [-1,1]:
   m.line(6,[A(d*x,y,z) for x,y,z in [(.104,1.65,0),(.153,1.675,.005),(.171,1.704,.012),(.178,1.75,.022),(.17,1.795,.033),(.148,1.839,.049),(.104,1.888,.076)]],[.054,.047,.042,.034,.024,.015,.001],12)
  reg('Chest');m.loft(10,[(1.09,.20,.155),(1.246,.232,.18),(1.411,.226,.164)],24)
  for k,d in [('L',-1),('R',1)]:
   if coarse:joint('Upper'+k,rz(d*24));m.band(9,-.052,.20,.141,.17)
   if coarse:joint('Skirt'+k);m.loft(9,[(-.412,.227,.196,d*.049,0),(.025,.135,.146)],18)
 if not coarse:
  from Chisel import detail
  detail(m,E,b,reg,joint)
 return m

if __name__=='__main__':
 out=Path(sys.argv[1]);study='study' in sys.argv
 atlas(out)
 for e,name in enumerate(('Shijian','Xuanzhen')):
  b=rig(e);put(out/(name+'Rig.json'),posefile(b))
  garment(e,b,study).save(out/(name+'.json'),b)
  from Chisel import weapon
  if not study:weapon(e).save(out/(name+'Dao.json'),b)
