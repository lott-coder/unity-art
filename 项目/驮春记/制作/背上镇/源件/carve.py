import os,sys,struct,json,random,math,tempfile
from pathlib import Path
from math import *
import numpy as np
out=Path(tempfile.gettempdir())/'TuoManman79f3'
base=Path(__file__).resolve().parent
random.seed(149)
R=random.uniform;pick=random.choice
def V(*a):return np.array(a if len(a)>1 else a[0],dtype=float)
X,Y,Z=V(1,0,0),V(0,1,0),V(0,0,1)
def unit(a):return a/max(1e-10,sqrt(a@a))
def cr(a,b):return V(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def spline(p,n):
 p=V(p);u=np.linspace(0,len(p)-1,n);i=np.minimum(u.astype(int),len(p)-2);u=(u-i).reshape((-1,)+(1,)*(p.ndim-1))
 a,b,c,d=p[np.maximum(0,i-1)],p[i],p[i+1],p[np.minimum(len(p)-1,i+2)]
 return b+u*.5*((c-a)+u*((2*a-5*b+4*c-d)+u*(3*(b-c)+d-a)))
def arc(n):return np.linspace(0,2*pi,n+1)
nodes={}; meshes={};clips={}; shapes={};M=np.eye(3);T=V(0,0,0)
def frame(t=(0,0,0),a=0):
 global M,T
 c=cos(a);s=sin(a);M=V([c,0,s],[0,1,0],[-s,0,c]);T=V(t)
def world(p):return V(p)@M.T+T
def node(name,p=(0,0,0),on=True):
 global curr
 curr=name
 if name not in nodes:
  assert '/' not in name or name.rsplit('/',1)[0] in nodes,name
  nodes[name]=dict(name=name,pos=world(p).tolist(),on=on,boxes=[])
 return name
def box(p,d,ang=0,name='Solid'):
 nodes[curr]['boxes'].append(dict(pos=world(p).tolist(),size=list(d),yaw=degrees(atan2(M[0,2],M[0,0]))+ang,label=name))
def anim(name,path,k,data,loop=False):
 a=clips.setdefault(name,dict(name=name,loop=loop,tracks=[]));a['tracks'].append(dict(path=path,k=k,points=[dict(t=t,v=list(v)) for t,v in data]))
def put(v,f,c,uv=None,norm=None):
 v=V(v).reshape(-1,3)@M.T+T-V(nodes[curr]['pos'])
 if uv is None:uv=np.zeros((len(v),2))+.5
 uv=np.clip(V(uv).reshape(-1,2),0,1)*.957+.0215
 uv[:,0]=(uv[:,0]+c%8)/8;uv[:,1]=1-(1-uv[:,1]+c//8)/8
 if norm is None:
  n=unit(cr(v[1]-v[0],v[2]-v[0]));norm=np.tile(n,(len(v),1))
 else:norm=V(norm).reshape(-1,3)@M.T
 mm=meshes.setdefault(curr,[[],[],0])
 mm[0].append(np.column_stack([v,norm,uv]).astype('<f'));mm[1].append(np.asarray(f,dtype='<i').reshape(-1,3)+mm[2]);mm[2]+=len(v)
def panel(p,c,uv=None,rev=False):
 if rev:p=p[::-1]
 put(p,[[0,i,i+1] for i in range(1,len(p)-1)],c,uv if uv is not None else [(0,0),(1,0),(1,1),(0,1)][:len(p)] if len(p)<=4 else None)
cache={}
def grid(v,c,flip=False,loop=True,uv=None):
 v=V(v);b,a,_=v.shape;key=(a,b,flip)
 if key not in cache:
  ids=np.arange(a*b,dtype='<i').reshape(b,a)[:-1,:-1].flatten()
  face=(ids[:,None]+np.array([[0,1,a,1,a+1,a]],dtype='<i')).reshape(-1,3)
  cache[key]=(face[:,::-1] if flip else face,np.stack(np.meshgrid(np.linspace(0,1,a),np.linspace(0,1,b)),axis=-1))
 f,tex=cache[key]
 u=v[:,np.minimum(np.arange(a)+1,a-1)]-v[:,np.maximum(np.arange(a)-1,0)]
 if loop:u[:,0]=u[:,-1]=v[:,1]-v[:,-2]
 w=v[np.minimum(np.arange(b)+1,b-1)]-v[np.maximum(np.arange(b)-1,0)]
 n=np.cross(u,w);n/=np.maximum(1e-14,np.linalg.norm(n,axis=2,keepdims=True))
 put(v,f,c,tex if uv is None else uv,(-n if flip else n))
def basis(axis):
 h=unit(V(axis));u=unit(cr(Y if abs(h[1])<.85 else Z,h));return u,cr(h,u),h
def egg(p,r,c,n=14,l=None,B=None):
 a=arc(n)[None,:];b=np.linspace(-pi/2+.0001,pi/2-.0001,(l or max(5,n//2))+1)[:,None]
 v=np.stack(np.broadcast_arrays(np.cos(b)*np.cos(a),np.sin(b),-np.cos(b)*np.sin(a)),axis=-1)*V(r)
 grid((v if B is None else v@V(B))+p,c)
def tube(ps,r,c,n=9,cap=False,ratio=1,ref=None,tw=0):
 p=V(ps);m=len(p);t=p[np.minimum(np.arange(m)+1,m-1)]-p[np.maximum(np.arange(m)-1,0)]
 t/=np.maximum(1e-13,np.linalg.norm(t,axis=-1,keepdims=True))
 h=basis(t[0])[0] if ref is None else V(ref)
 A=[]
 for w in t:
  h=unit(h-w*(w@h));A.append(h)
 a=arc(n)[None,:,None]+np.linspace(0,tw,m)[:,None,None]
 u=V(A)[:,None,:];v=np.cross(t[:,None,:],u)
 rad=V(r).reshape(-1,1,1)
 arr=p[:,None,:]+rad*(u*np.cos(a)+v*np.sin(a)*V(ratio).reshape(-1,1,1))
 grid(arr,c)
 if cap:
  for k,s in [(0,-1),(-1,1)]:
   e=arr[k,:n];put(e if s>0 else e[::-1],[[0,j,j+1] for j in range(1,n-1)],c)
def stroke(ps,r,c,n=8,m=12,**kw):
 tube(spline(ps,m),np.maximum(.0007,spline(r,m)) if isinstance(r,(list,tuple,np.ndarray)) else r,c,n,**kw)
def rod(a,b,r,c,n=10):tube([a,b],r,c,n,True)
def tor(p,axis,r,b,c,n=24,k=7,ratio=1):
 u,v,h=basis(axis);tube([V(p)+r*(u*cos(a)+v*ratio*sin(a)) for a in arc(n)],b,c,k,ref=h)
def plank(p,d,c,bevel=.025,B=None):
 # grain along local x
 a,b,h=V(d)*.5;w=min(bevel,a*.38,b*.38,h*.38)
 U,L,N=(X,Y,Z) if B is None else B
 edge=V([(b-w,h),(-b+w,h),(-b,h-w),(-b,-h+w),(-b+w,-h),(b-w,-h),(b,-h+w),(b,h-w)])
 if not w:edge=V([(b,h),(-b,h),(-b,-h),(b,-h)])
 e=V(p)+edge[:,0,None]*L+edge[:,1,None]*N
 f=e-U*a;g=e+U*a
 m=len(e);panel(f[::-1],c);panel(g,c)
 for i in range(m):panel([f[i-1],f[i],g[i],g[i-1]],c,[(0,0),(0,1),(1,1),(1,0)])
def beam(a,b,w,h,c,bev=.015,up=Y):
 a=V(a);b=V(b);t=unit(b-a)
 if abs(t@up)>.99:up=Z
 z=unit(cr(t,up));plank((a+b)/2,[np.linalg.norm(b-a),h,w],c,bev,(t,cr(z,t),z))
def save(tag):
 for n,v in nodes.items():
  if n in meshes:
   f=out/(n.replace('/','_')+'.bin');v['file']=f.name
   a,b,_=meshes[n];u=np.vstack(a);i=np.vstack(b)
   assert np.isfinite(u).all(),n
   with f.open('wb') as stream:
    stream.write(struct.pack('<iii',len(u),i.size,len(shapes.get(n,[]))));u.tofile(stream);i.tofile(stream)
    for k,z in shapes.get(n,[]):stream.write(struct.pack('<f',k));(z[:,:6]-u[:,:6]).astype('<f').tofile(stream)
 (out/(tag+'.json')).write_text(json.dumps(dict(nodes=list(nodes.values()),clips=list(clips.values()))),encoding='utf8')
 print(len(nodes),len(meshes),sum(m[2] for m in meshes.values()),sum(len(x) for m in meshes.values() for x in m[1]))
def morph(name,fn):
 fn(0);main=meshes.pop(name)
 for k in [.25,.5,.75,1]:
  fn(k);shapes.setdefault(name,[]).append((k*100,np.vstack(meshes.pop(name)[0])))
 meshes[name]=main
# pigment row index
Ink,Fur,Night,Lagoon,Cloud,Cream,Rose,Lip=range(8)
End,Walnut,Elm,Honey,Bark,Crack,Timber,Char=range(8,16)
Poppy,Red,Peach,Gold,Bronze,Milk,Turq,Jade=range(16,24)
Snow,Ice,Flake,Blue,Slate,Tile,Plum,Fog=range(24,32)
Pink,Coral,Petal,Bud,Moss,Leaf,Pine,Grass=range(32,40)
Coal,Amber,Iris,Glow,Blush,Skin,Mist,Brass=range(40,48)
Hill,Rock,Far,Glacier,Field,Stream,Brick,Parch=range(48,56)
Sugar,Straw,Cedar,Felt,Azure,Indigo,Blanc,Pearl=range(56,64)
A='Caravan';B=A+'/Lift';D=B+'/Town';H=B+'/Head';K=D+'/Apricot';F='Horizon'
path=[(-8,-15),(8,-15),(13,-10),(13,9),(8,14),(3,14),(3,18),(-3,18),(-3,14),(-8,14),(-13,9),(-13,-10)]
def roots():
 node(A);node(B);node(D);node(H,(0,-8,16.5));node(F)

