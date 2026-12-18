import os, json, sys, struct, math, random, collections
import numpy as np
from math import sin, cos, pi, atan2, sqrt, hypot
from contextlib import contextmanager
from pathlib import Path
root=Path(__file__).resolve().parent.parent
os.chdir(root)
P=np.array
X,Y,Z=np.eye(3)
D=pi/180
tau=2*pi
U=lambda v: v/np.maximum(1e-9,np.linalg.norm(v,axis=-1,keepdims=True))
def rot(a,d):
 a=U(P(a));b,c,e=a;t=d*D
 return cos(t)*np.eye(3)+(1-cos(t))*np.outer(a,a)+sin(t)*P([[0,-e,c],[e,0,-b],[-c,b,0]])
def frame(axis):
 w=U(P(axis));u=U(np.cross([0.,0.,1.] if abs(w[2])<.9 else [0.,1.,0.],w));v=np.cross(w,u)
 return u,v,w
pos=P([0.,0.,0.]); R=np.eye(3);group=''; mats=collections.defaultdict(lambda:collections.defaultdict(list)); pivots={}; lights=[]
@contextmanager
def move(t=(0,0,0),axis=Y,d=0,m=None):
 global pos,R
 op,orr=pos,R;pos=pos+R@P(t);R=R@(m if m is not None else rot(axis,d))
 try:yield
 finally:pos,R=op,orr
def node(name,origin=(0,0,0),angle=(0,0,0),active=True):
 global group
 group=name;pivots[name]=(list(origin),list(angle),active)
def point(p,intensity=1.7,r=4,color=(1,.52,.19)):
 lights.append(dict(group=group,p=list(pos+R@P(p)),strength=intensity,r=r,c=list(color)))
scales={'Floor':4,'Wall':4,'Pale':4,'Dark':3,'Marble':4,'Gold':1.6,'Bell':2.2,'Roof':3,'Red':2,'Iron':2.5,'Robe':11,'Mask':11,'Dock':3,'Sea':35,'Inscribed':3,'Reliquary':2.4}
def put(mat,p,f,uv=None,n=None):
 p=np.asarray(p,dtype=float).reshape(-1,3)
 f=np.asarray(f,dtype=np.int32).reshape(-1,3)
 if n is None:
  a,b,c=p[f].transpose(1,0,2);fn=np.cross(b-a,c-a)
  n=np.zeros_like(p)
  for k in range(3):np.add.at(n,f[:,k],fn)
 if uv is None:uv=p[:,[0,2]]/scales.get(mat,2.5)
 mats[group][mat].append((p@R.T+pos,U(P(n).reshape(-1,3))@R.T,P(uv).reshape(-1,2),f))
def quad(mat,a,b,c,d,uv=None):
 p=P([a,b,c,d]);n=U(np.cross(p[1]-p[0],p[2]-p[0]))
 if uv is None:
  i=abs(n).argmax();uv=p[:,[(i+1)%3,(i+2)%3]]/scales.get(mat,2)
 put(mat,p,[[0,1,2],[0,2,3]],uv,[n]*4)
def grid(mat,p,uv=None,flip=False,n=None):
 p=P(p);h,w,_=p.shape;i=np.arange(h*w).reshape(h,w)[:-1,:-1].ravel()
 f=np.stack([i,i+1,i+w+1,i,i+w+1,i+w],1).reshape(-1,3)
 if uv is None:
  def dist(a):return np.cumsum(np.linalg.norm(np.diff(p,axis=a,prepend=np.take(p,[0],axis=a)),axis=2),axis=a)
  uv=np.stack([dist(1),dist(0)],2)/scales.get(mat,2)
 put(mat,p,f[:,::-1] if flip else f,uv,n)
# hard-edged six faces, per-face metric texture projection
corners=P([[-1,-1,-1],[-1,-1,1],[-1,1,1],[-1,1,-1],[1,-1,-1],[1,1,-1],[1,1,1],[1,-1,1],[-1,-1,-1],[1,-1,-1],[1,-1,1],[-1,-1,1],[-1,1,-1],[-1,1,1],[1,1,1],[1,1,-1],[-1,-1,-1],[-1,1,-1],[1,1,-1],[1,-1,-1],[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]])*.5
bf=np.vstack([P([[0,1,2],[0,2,3]])+i*4 for i in range(6)])
def block(mat,c,s,shear=(0,0),offset=(0,0)):
 p=corners*P(s)+P(c);p[:,1]+=corners[:,0]*shear[0]+corners[:,2]*shear[1]
 uv=np.vstack([p[:8,2::-1][:,:2],p[8:16][:,[0,2]],p[16:,:2]])/scales.get(mat,2)+offset
 put(mat,p,bf,uv)
def beam(mat,a,b,w,t=None):
 a,b=P(a),P(b);u,v,d=frame(b-a)
 with move((a+b)/2,m=P([u,v,d]).T):block(mat,(0,0,0),(w,t or w,np.linalg.norm(a-b)))
def turn(mat,base,profile,k=16,axis=Y,start=0,end=360,flutes=0,amp=0):
 u,v,w=frame(axis);t=np.linspace(start*D,end*D,k+1)
 q=P(profile);y=q[:,0];r=q[:,1]
 ray=np.cos(t)[:,None]*u+np.sin(t)[:,None]*v
 p=base+y[:,None,None]*w+r[:,None,None]*ray*(1+amp*np.cos(flutes*t)[None,:,None])
 length=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]
 uv=np.stack(np.meshgrid(t*max(r),length),2)/scales.get(mat,2)
 grid(mat,p,uv)
def rod(mat,a,b,r,k=10,r2=None):
 a,b=P(a),P(b);l=np.linalg.norm(b-a);r2=r if r2 is None else r2
 if l>1e-5:turn(mat,a,[(0,.001*r),(0,r),(l,r2),(l,.001*r)],k,b-a)
def tube(mat,pts,r,k=7,closed=False):
 p=P(pts,dtype=float)
 if closed:p=np.vstack((p,p[:1]))
 tang=U(np.gradient(p,axis=0))
 if closed:tang[0]=tang[-1]=U(p[1]-p[-2])
 ref=np.eye(3)[np.max(abs(tang),axis=0).argmin()]
 u=U(np.cross(tang,ref));v=np.cross(tang,u)
 az=np.linspace(0,tau,k+1)
 ray=np.cos(az)[None,:,None]*u[:,None]+np.sin(az)[None,:,None]*v[:,None]
 radius=np.broadcast_to(np.asarray(r),(len(p),))
 coords=p[:,None]+ray*radius[:,None,None]
 uv=np.stack(np.meshgrid(az*max(radius),np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]),2)/scales.get(mat,2)
 grid(mat,coords,uv,n=ray)
def hoop(mat,c,r,w,axis=Z,k=32,res=7,stretch=1,deg=0):
 u,v,n=frame(axis);u,v=rot(axis,deg)@u,rot(axis,deg)@v
 ang=np.arange(k)*tau/k
 tube(mat,c+np.cos(ang)[:,None]*u*r+np.sin(ang)[:,None]*v*r*stretch,w,res,True)
def orb(mat,c,r,k=16,h=10):
 t=np.linspace(0,tau,k+1);b=np.linspace(-1.569,1.569,h+1)[:,None];x=np.cos(t)*np.cos(b);z=np.sin(t)*np.cos(b);y=np.sin(b)+t*0
 p=np.stack([x,y,z],2)
 grid(mat,c+p*r,flip=True,n=U(p/r))
def export(name='Cathedral'):
 meta={'parts':[],'lights':lights}
 with open('Source/'+name+'.meshdata','wb') as f:
  for path,(p,angle,active) in pivots.items():
   obj={'path':path,'p':p,'angle':angle,'active':active,'slots':[]}
   for mat,chunks in mats[path].items():
    v,n,uv,fs=zip(*chunks);idx=np.cumsum([0]+[len(t) for t in v])
    faces=np.vstack([a+b for a,b in zip(fs,idx)])
    V=np.vstack(v);N=np.vstack(n);UV=np.vstack(uv)
    assert np.isfinite(V).all() and np.isfinite(UV).all()
    obj['slots'].append(dict(mat=mat,verts=len(V),tris=len(faces)))
    np.c_[V,N,UV].astype('<f4').tofile(f);faces.astype('<i4').tofile(f)
   meta['parts'].append(obj)
 print(name,'nodes',len(meta['parts']),'triangles',sum(s['tris'] for p in meta['parts'] for s in p['slots']),'materials',len(set(s['mat'] for p in meta['parts'] for s in p['slots'])))
 Path('Source/'+name+'.json').write_text(json.dumps(meta,indent=1))

