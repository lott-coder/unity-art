"""Tide film club | offline mesh drafting tools. Y up, metres. Python 3 + numpy."""
from layout import *
import sys, random, struct
from math import sin,cos,pi,radians,exp,sqrt
from functools import lru_cache
out=Path(sys.argv[1]); out.mkdir(exist_ok=True,parents=True)
rough='rough' in sys.argv
rand=random.uniform; choose=random.choice
V=lambda *v:np.asarray(v,float)
@lru_cache(None)
def rgb(c):
 return np.array(list(bytes.fromhex(c.lstrip('#')))+( [255] if len(c.lstrip('#'))==6 else []),float)
def col(c):return rgb(c) if isinstance(c,str) else np.asarray(c,dtype=float)
def mix(a,b,t):return col(a)*(1-t)+col(b)*t
def mul(c,t):return col(c)*[t,t,t,1]
def alpha(c,t):return np.r_[col(c)[:3],255*t]
def unit(a):return a/max(np.linalg.norm(a),.000001)
def yaw(d):
 a=radians(d);return np.array([[cos(a),0,sin(a)],[0,1,0],[-sin(a),0,cos(a)]])
O=V(0,0,0); I=np.eye(3); X,Y,Z=I
def frame(x=0,y=0,z=0,d=0):
 global T,M
 T=V(x,y,z); M=yaw(d)
def begin(i):
 global groups,lights,idx
 idx=i;groups={};lights=[];frame();random.seed(441+i)
def group(name,mat='Ink',pivot=O):
 global g
 if name not in groups:
  groups[name]=dict(name=name,mat=mat,pivot=list(M@pivot+T),v=[],tri=[],curves=[],shapes={})
 g=groups[name]
 assert g['mat']==mat,name
def curve(prop,fn,n=72):
 vals=[float(fn(2*pi*i/n)) for i in range(n+1)]
 assert abs(vals[-1]-vals[0])<.001,(prop,vals[0],vals[-1])
 g['curves'].append(dict(key=prop,values=vals))
def drift(x=0,y=0,z=0,speed=1,phase=0):
 for j,v in enumerate((x,y,z)):
  if v:curve('localPosition.'+'xyz'[j],lambda t:g['pivot'][j]+v*sin(t*speed+phase+j*1.23))
def spin(axis,fn,n=96):
 for j in range(3):
  if axis[j]:curve('localRotation.'+'xyz'[j],lambda t:axis[j]*sin(fn(t)/2),n)
 curve('localRotation.w',lambda t:cos(fn(t)/2),n)
def light(name,xyz,c,power,reach=0,target=None):
 lights.append(dict(name=name,xyz=xyz,c=list(rgb(c)[:3]/255),power=power,reach=reach,target=target or [0,0,0]))
def face(pts,c,uv=None,sh=0):
 n=len(pts);base=len(g['v']); vs=np.asarray(pts)@M.T+T
 cs=np.asarray([col(x) for x in c]) if type(c)==list and (type(c[0])==str or not np.isscalar(c[0])) else np.tile(col(c),(n,1))
 if sh:
  a=np.cross(vs[1]-vs[0],vs[2]-vs[0]); normal=unit(a)
  level=normal@[-.51,.78,.32]
  cs[:,:3]*=np.array([1.09,1.05,.96]) if level>.42 else ([.63,.71,.84] if level<-.24 else [.90,.91,.96])
 if uv is None:uv=[(0,0),(1,0),(1,1),(0,1)][:n] if n<=4 else [(0,0)]*n
 g['v'].extend(np.column_stack((vs,cs,uv)).tolist())
 for j in range(1,n-1):g['tri']+=[base,base+j,base+j+1]
def box(x,y,z,w,h,d,c,shade=True):
 p=V(x,y,z)
 for j in [0,1,2]:
  a,b,k=(j+1)%3,(j+2)%3,j
  dim=[w,h,d];A=I[a]*dim[a]*.5;B=I[b]*dim[b]*.5
  for s in [-1,1]:
   m=p+s*I[k]*dim[k]*.5
   face([m-A-s*B,m+A-s*B,m+A+s*B,m-A+s*B],c,sh=shade)
def rod(a,b,r,c,n=8,r2=None,sh=True):
 a,b=np.array(a),np.array(b);u=unit(b-a)
 if np.linalg.norm(u)<.01:return
 v=unit(np.cross(u,Y if abs(u[1])<.9 else X));w=np.cross(u,v)
 ring=[cos(i*2*pi/n)*v+sin(i*2*pi/n)*w for i in range(n)]
 A=[a+t*r for t in ring];B=[b+t*(r if r2==None else r2) for t in ring]
 face(A[::-1],c,sh=sh);face(B,c,sh=sh)
 for j in range(n):face([A[j-1],A[j],B[j],B[j-1]],c,sh=sh)
def path(pts,r,c,n=5,sh=True):
 for a,b in zip(pts,pts[1:]):rod(a,b,r,c,n,sh=sh)
def disk(p,a,b,c,n=20):
 face([p+cos(t)*a+sin(t)*b for t in np.arange(n)*(-2*pi/n)],c)
def ring(p,a,b,w,c,n=32,start=0,end=2*pi):
 for i in range(n):
  t=start+(end-start)*i/n;u=start+(end-start)*(i+1)/n
  A=a*cos(t)+b*sin(t);B=a*cos(u)+b*sin(u)
  face([p+A,p+A-unit(A)*w,p+B-unit(B)*w,p+B],c)
def glow(p,a,b,c,peak,n=24):
 for j in range(n):
  t=2*pi*j/n;u=2*pi*(j+1)/n
  face([p,p+a*cos(t)+b*sin(t),p+a*cos(u)+b*sin(u)],[alpha(c,peak),alpha(c,0),alpha(c,0)])
def ball(p,r,c,n=8):
 p=np.array(p); r=np.array(r)
 for j in range(5):
  for k in range(n):
   def q(a,b):
    a=a*2*pi/n;b=(b/5-.5)*pi
    return p+r*V(cos(a)*cos(b),sin(b),sin(a)*cos(b))
   pts=[q(k,j),q(k,j+1),q(k+1,j+1),q(k+1,j)]
   if j==0:pts.pop()
   if j==4:pts.pop(1)
   face(pts,c,sh=True)
def sag(a,b,d,n=24):
 a,b=np.array(a),np.array(b)
 return [a+(b-a)*t-Y*(4*t*(1-t)*d) for t in np.linspace(0,1,n+1)]
def shape(key,displacement,func):
 g['shapes'][key]=np.array(displacement).astype('f')
 curve('blendShape.'+key,lambda t:100*func(t),144)
def finish():
 name=names[idx];items=[]
 with open(out/(name+'.bin'),'wb') as f:
  for m in groups.values():
   if not m['v']:continue
   v=np.array(m['v']); tri=np.array(m['tri']).reshape(-1,3)
   a,b,c=v[tri,0:3].transpose(1,0,2)
   ok=np.linalg.norm(np.cross(b-a,c-a),axis=1)>1e-9
   if not ok.all():print('collapsed triangles',m['name'],sum(~ok))
   tri=tri[ok].flatten()
   v[:,:3]-=m['pivot'];v[:,3:7]=v[:,3:7].clip(0,255)
   assert np.isfinite(v).all()
   items.append(dict(name=m['name'],mat=m['mat'],pivot=m['pivot'],curves=m['curves'],shapes=list(m['shapes']),nv=len(v),nt=len(tri)))
   v.astype('<f4').tofile(f);tri.astype('<i4').tofile(f)
   for arr in m['shapes'].values():assert len(arr)==len(v);arr.tofile(f)
 with open(out/(name+'.json'),'w') as file:json.dump(dict(name=name,meshes=items,lights=lights,cams=[dict(name=k,pos=a,look=b,fov=f) for k,(a,b,f) in cameras.items() if (idx==0)==(k in ['Title','Prep'])]),file)
 print(name,len(items),sum(x['nv'] for x in items),sum(x['nt'] for x in items)//3)
def grey():
 for i,parts in enumerate(mass):
  begin(i)
  for j,(label,x,y,z,w,h,d) in enumerate(parts):
   if label=='Player': continue
   group(label.replace(' ','')+str(j))
   if label=='Wheel':
    ring(V(x,y,z),X*3.3,Y*3.3,.29,'a4afbf')
    for t in np.arange(12)*pi/6:rod([x,y,z],[x+3.3*cos(t),y+3.3*sin(t),z],.05,'788693')
   elif label=='Portal' or label=='Rib':
    if label=='Portal':
     ring(V(0,3.3,13.5),X*4,Y*4,.64,'728294')
     for zz in [-6,-2,2,6,10,13.5]:
      ring(V(0,.5,zz),X*6.5,Y*6.5,.29,'93a3af',40,0,pi)
   elif label=='Lighthouse':rod([x,-1,z],[x,9,z],1.4,'ced5de',12,.86)
   elif label=='Tide window':
    for a in [-1,1]:box(x+a*w/2,y,z,.13,h,.2,'6f7e89')
    box(x,.4,z,w,.8,.3,'a1b2bb')
   elif label=='Projector':
    box(x,.53,z,w,1.06,d,'536073');box(x,1.34,z,.38,.56,.84,'747f8a')
    for a in [-1,1]:rod([x-.12,1.91,z+a*.35],[x+.12,1.91,z+a*.35],.33,'637488',20)
   elif label=='Seats':
    for a in range(3):
     for b in range(6):box(x+(b-2.5)*.73,.49,z+(a-1)*1.1,.67,.98,.6,'939fab')
   elif label=='Tickets':
    frame(x,0,z,-33);box(0,1.56,0,w,3.12,d,'93a5b0');box(0,3.19,0,w+.45,.32,d+.8,'71899d');disk(V(0,3.42,-2.03),X*.58,Y*.58,'d2dee0');frame()
   else:box(x,y,z,w,h,d,'d6dee2' if j else 'a4afb8')
  finish()
if __name__=='__main__':grey()

