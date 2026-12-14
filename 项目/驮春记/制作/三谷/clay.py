from draw import *
from preview import temp
from functools import lru_cache
from contextlib import contextmanager
from collections import defaultdict
import struct,json,itertools,sys
V=np.asarray
X,Y,Z=V([1.,0,0]),V([0.,1.,0]),V([0.,0.,1.])
zero=V([0.,0.,0.])
def norm(a):return np.linalg.norm(a,axis=-1,keepdims=True)
def unit(a):return a/np.maximum(norm(a),1e-10)
def rot(t,axis=Y):
 x,y,z=unit(axis);v=V([[0,-z,y],[z,0,-x],[-y,x,0]])
 return np.eye(3)+sin(t)*v+(1-cos(t))*(v@v)
def pose(d,b=Y):
 z=unit(d);x=unit(np.cross(b if abs(np.dot(z,b))<.982 else Z,z))
 if norm(x)<.1:x=X
 return np.stack([x,np.cross(z,x),z],axis=1)
class Set:
 def __init__(self,name):
  self.name=name;self.nodes={};self.data=defaultdict(list);self.keys={}
  self.cam=[];self.hits=[]
 def node(self,path,at=zero,angle=0,active=True,mode='',mesh=''):
  if '/' in path:
   p=path.rsplit('/',1)[0]
   if p not in self.nodes:self.node(p)
  self.nodes[path]=[list(map(float,at)),float(angle),active,mode,mesh]
 def save(self):
  out={}
  with open(temp/(self.name+'.dat'),'wb') as f:
   for node,array in self.data.items():
    if node not in self.nodes:self.node(node)
    v=[];ind=[];k=0
    for p,t in array:v.append(p);ind.append(t+k);k+=len(p)
    v=np.concatenate(v,axis=0).astype('<f');t=np.concatenate(ind).reshape(-1,3)
    a,b,c=(v[idx,:3] for idx in t.T)
    ok=norm(np.cross(b-a,c-a))[:,0]>1e-9;t=t[ok].astype('<i')
    assert np.isfinite(v).all() and t.max()<len(v) and t.min()>=0,node
    out[node]=[f.tell(),len(v),t.size];v.tofile(f);t.tofile(f)
  obj=dict(nodes=self.nodes,meshes=out,cameras=self.cam,clips=self.keys,hits=self.hits)
  (temp/(self.name+'.json')).write_text(json.dumps(obj,ensure_ascii=False,indent=1),'utf8')
  print(self.name,len(self.nodes),sum(k[1] for k in out.values()),sum(k[2]//3 for k in out.values()),flush=True)
def start(name):
 global job,off,A,node
 job=Set(name);A=np.eye(3);off=zero;node='Land'
 return job
def part(path):
 global node
 node=path
@contextmanager
def frame(pos=zero,R=None,scale=1):
 global A,off,node
 B,d,n=A,off,node
 off=A@V(pos)+off; A=(A if R is None else A@R)*scale
 try:yield
 finally:A,off,node=B,d,n
@lru_cache(None)
def indices(m,n,inv):
 f=np.arange(m*n).reshape(m,n)[:-1,:-1].ravel()
 a=np.stack((f,f+1,f+n+1,f+n+1,f+n,f),1).reshape(-1,3)
 return a[:,::-1] if inv else a
@lru_cache(None)
def uvtable(m,n):
 u,w=np.meshgrid(np.linspace(0,1,n),np.linspace(0,1,m))
 return np.stack([u.ravel(),w.ravel()],1)
def put(v,n,uv,c,f):
 uv=((uv*.936+.032)+[c%8,7-c//8])/8
 if node not in job.data:job.data[node]=[]
 job.data[node].append((np.concatenate([v@A.T+off,unit(n@A.T),uv],1).astype('f'),f))
def grid(v,c,inv=False,nrm=None,tex=None,wrap=False):
 v=V(v);m,n,_=v.shape
 if nrm is None:
  du=np.empty_like(v,dtype=float);dv=du.copy()
  du[:,1:-1]=v[:,2:]-v[:,:-2];dv[1:-1]=v[2:]-v[:-2]
  du[:,0]=v[:,1]-v[:,0];du[:,-1]=v[:,-1]-v[:,-2];dv[0]=v[1]-v[0];dv[-1]=v[-1]-v[-2]
  if wrap:du[:,0]=du[:,-1]=v[:,1]-v[:,-2]
  nrm=np.cross(du,dv)*(-1 if inv else 1)
 put(v.reshape(-1,3),V(nrm).reshape(-1,3),uvtable(m,n) if tex is None else tex,c,indices(m,n,inv))
def face(p,c,rev=False,both=False):
 p=V(p,dtype=float)
 if rev:p=p[::-1]
 n=np.cross(p[1]-p[0],p[2]-p[0]);l=len(p)
 uv=V([[0,0],[1,0],[1,1],[0,1]]) if l==4 else np.array([(.5+.5*cos(t),.5+.5*sin(t)) for t in np.arange(l)*tau/l])
 f=np.stack([np.zeros(l-2,dtype=int),np.arange(1,l-1),np.arange(2,l)],1)
 put(p,np.broadcast_to(n,p.shape),uv,c,f)
 if both:face(p,c,True)
@lru_cache(None)
def angles(n):
 t=np.linspace(0,tau,n+1);return np.cos(t),np.sin(t)
def oval(p,r,c,n=10,m=6,R=None,powr=1.,rug=0):
 co,si=angles(n);t=np.linspace(-1.569,1.569,m+1)[:,None]
 v=np.stack([np.cos(t)*co,np.cos(t)*si,np.sin(t)+0*co],2)
 if powr!=1:v=np.sign(v)*abs(v)**powr
 if rug:
  q=np.random.uniform(1-rug,1+rug,v.shape[:2]);q[:,-1]=q[:,0];v*=q[:,:,None]
 v*=r
 if R is not None:v=v@R.T
 grid(v+p,c,wrap=True)
def pipe(points,r,c,n=9,close=False,smooth=False,aspect=1,b=Y):
 ps=V(points,dtype=float);l=len(ps)
 rr=np.broadcast_to(r,(l,))
 if smooth:
  from scipy.interpolate import CubicSpline
  a=np.arange(l);t=np.linspace(0,l-1,3*l-2)
  ps=CubicSpline(a,ps)(t);rr=np.interp(t,a,rr);l=len(ps)
 d=unit(np.diff(ps,axis=0));t=unit(np.concatenate([d[:1],d])+np.concatenate([d,d[-1:]]))
 if close:t[0]=t[-1]=unit(d[0]+d[-1])
 u=pose(t[0],b)[:,0];us=[u]
 for f in t[1:]:
  u=u-f*np.dot(u,f);u=u/(np.sqrt(np.dot(u,u))+1e-12);us.append(u)
 if close:us[-1]=us[0]
 co,si=angles(n);us=V(us)
 v=ps[:,None]+(us[:,None]*co[None,:,None]+np.cross(t,us)[:,None]*si[None,:,None]*aspect)*rr[:,None,None]
 grid(v,c,wrap=True)
 if not close:
  if rr[0]>.002:face(v[0,:-1],c,True)
  if rr[-1]>.002:face(v[-1,:-1],c)
def post(a,b,r,c,n=10):pipe([a,b],r,c,n)
def ring3(p,r,w,c,axis=Y,n=32,m=7,a=0,b=tau):
 t=np.linspace(a,b,n+1)[:,None];x,y=pose(axis)[:,:2].T
 pipe(V(p)+r*(x*np.cos(t)+y*np.sin(t)),w,c,m,b-a>=tau-.001,b=axis)
@lru_cache(None)
def contour(bevel):
 s=1-bevel
 return V([(1,-s),(1,s),(s,1),(-s,1),(-1,s),(-1,-s),(-s,-1),(s,-1),(1,-s)])
def plank(p,d,c,R=None,bev=.117):
 # local z follows grain. Smooth chamfer planes, square end grain.
 a,b,h=V(d)*.5;cut=min(a,b,h)*bev
 co=contour(bev);xy=co*[a,b];u=co*[a-cut,b-cut]
 v=V([np.c_[u,u[:,0]*0-h],np.c_[xy,u[:,0]*0-h+cut],np.c_[xy,u[:,0]*0+h-cut],np.c_[u,u[:,0]*0+h]])
 if R is not None:v=v@R.T
 v+=p
 # four independent broad face groups with mitres
 for j in [0,2,4,6]:
  q=v[:2,j:j+2];q2=v[2:,j:j+2]
  g=v[:,j:j+3]
  normals=unit(np.cross(g[1,1:]-g[1,:-1],g[2,0]-g[1,0]))
  n=V([normals[0],normals[0],normals[1]])
  grid(g,c,nrm=np.broadcast_to(n,g.shape))
 face(v[0,:8],c,True);face(v[-1,:8],c)
def beam(a,b,w,c,h=None,up=Y):
 a,b=V(a),V(b);plank((a+b)*.5,[w,h or w,np.linalg.norm(b-a)],c,pose(b-a,up))
def box(p,d,c):
 x,y,z=d;plank(p,(x,y,z),c)
def polar(t,y=0):return V([cos(t),y,sin(t)])
def seed(n):random.seed(n);np.random.seed(n)
def save():job.save()
