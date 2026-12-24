import numpy as np,pickle,json,math,sys,time
from embreex.rtcore_scene import EmbreeScene
from embreex.mesh_construction import TriangleMesh
from PIL import Image
from scipy.ndimage import gaussian_filter
from pathlib import Path
data=pickle.load(open('核验/data.bin','rb'))
types=pickle.load(open('核验/category.bin','rb'))
tri=[];cols=[];sts=[];T=time.time()
def unit(v):
 return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-7)
for k,(n,p,st,col) in data.items():
 if k in ['Sky','TunnelMouth']:continue
 I=np.cumsum(n)-n;M=(types[k]!=8)
 J=np.concatenate([I[M,None]+[0,1,2],I[(n==4)&M,None]+[0,2,3]])
 tri.append(p[J])
 cols.append(np.concatenate((col[M],col[M&(n==4)])))
 sts.append(st[J])
tri=np.concatenate(tri).astype('f');colors=np.concatenate(cols).astype('f')/255.;UV=np.concatenate(sts)
scene=EmbreeScene();mesh=TriangleMesh(scene,tri)
def trace(o,d):
 return scene.run(np.ascontiguousarray(o,dtype='f'),np.ascontiguousarray(d,dtype='f'),output=1)
def bounce(pos,norm,iters,scale):
 normals=np.broadcast_to(norm,pos.shape).astype('f')
 bias=normals*scale
 p=pos+bias
 # cosine-weighted hemisphere with both near contact and skylight terms
 z=np.zeros(len(pos),'f');denom=z.copy()
 for i in range(iters):
  y=((i+.5)/iters)*2-1
  v=np.sqrt(1-y*y);a=i*2.399963229
  d=np.array([v*math.cos(a),y,v*math.sin(a)],dtype='f')
  dots=normals@d
  use=dots>.025
  if not use.any():continue
  w=dots[use]
  origin=p[use]
  dist=trace(origin,np.broadcast_to(d,origin.shape))['tfar']
  denom[use]+=w
  z[use]+=w*(.71*np.exp(-np.minimum(dist,10)*3.15)+.29*np.exp(-np.minimum(dist,32)*.376))
 return 1-np.clip(z/np.maximum(denom,.001),0,1)
def ambient():
 V=[];N=[]
 for k,(num,p,st,col) in data.items():
  I=np.cumsum(num)-num
  nor=unit(np.cross(p[I+1]-p[I],p[I+2]-p[I]))
  center=(p[I]+p[I+2])*.5
  nor=np.repeat(nor,num,axis=0)
  V.append(p+.017*unit(np.repeat(center,num,axis=0)-p))
  N.append(nor)
 pos=np.concatenate(V);norm=np.concatenate(N)
 mask=(abs(pos[:,0])<36)&(pos[:,2]<60)&(pos[:,2]>-29)&(pos[:,1]<15)
 keep=np.ones(len(pos),'f')
 print('vertices',mask.sum(),flush=True)
 stream=32
 keep[mask]=bounce(pos[mask],norm[mask],stream,.024)
 out={};a=0
 for k,(n,p,st,col) in data.items():
  b=a+len(p)
  out[k]=np.stack([np.repeat(types[k],n),keep[a:b]],axis=1)
  a=b
 pickle.dump(out,open('核验/风与受光.bin','wb'))
 print('AO',keep.mean(),keep.min(),time.time()-T,flush=True)
 # continuous floor occlusion across masonry, rolling stock, undercroft
 w=1024;H=1536
 v,u=np.mgrid[:H,:w]
 xyz=np.stack([u*68./w-34,0*u+.084,60-v*90./H],axis=2).astype('f')
 A=bounce(xyz.reshape(-1,3),[0,1,0],38,.013).reshape(H,w)
 A=gaussian_filter(A,.93)
 # the upper path is compressed into the bottom strip
 v,u=np.mgrid[:512,:w]
 x=u*68./w-34;z=32-v*56./512
 y=np.where(z<0,7.8,np.clip((x-4.4)*.3,0,4.08))
 xyz=np.stack([x,y+.099,z],axis=2).astype('f')
 B=bounce(xyz.reshape(-1,3),[0,1,0],28,.026).reshape(512,w)
 B=gaussian_filter(B,.661)
 Image.fromarray(np.uint8(np.vstack([A,B])*255)).save('源件/StoneShade.png')
 print('floors',A.mean(),time.time()-T,flush=True)
def reflections():
 print('windows',flush=True)
 atlases=[np.array(Image.open('源件/'+t+'.png').convert('RGB')).astype('f')/255 for t in ['Shopprint','InteriorPrint','Pavers']]
 W,H=512,384; windows=Image.new('RGBA',(4096,2048),(135,167,209,0))
 y,x=np.mgrid[:H,:W]
 a=(x/W-.5)*np.pi
 e=(.5-y/H)*np.pi*.89
 for i,(X,Y,Z,dx,dz) in enumerate(json.load(open('核验/窗位.json',encoding='utf8'))):
  ori=np.array([X+dx*.18,Y,Z+dz*.18],dtype='f')
  D=np.stack([(dx*np.cos(a)+dz*np.sin(a))*np.cos(e),np.sin(e),(dz*np.cos(a)-dx*np.sin(a))*np.cos(e)],axis=2).reshape(-1,3).astype('f')
  hit=trace(np.broadcast_to(ori,D.shape),D)
  ids=hit['primID'];mask=ids!=-1;id=ids[mask]
  U=hit['u'][mask,None];V=hit['v'][mask,None]
  xy=UV[id,0]*(1-U-V)+UV[id,1]*U+UV[id,2]*V
  c=colors[id,:3].copy();s=colors[id,3].copy()
  for j,im in enumerate(atlases):
   m=[xy[:,0]<1.5,(xy[:,0]>=1.5)&(xy[:,0]<4.25),xy[:,0]>=4.25][j]
   c[m]*=im[np.int32(((1-xy[m,1])%1)*(im.shape[0]-1)),np.int32((xy[m,0]%1)*(im.shape[1]-1))]
  no=unit(hit['Ng'][mask]);sun=np.maximum(0,no@np.array([.68,.61,.35]))
  c=c*(.738+.36*sun[:,None])+.05
  f=np.exp(-np.minimum(hit['tfar'][mask],160)*.014)[:,None]
  c=c*f+[.68,.81,1.]*(1-f)
  sky=np.clip(D[:,1]*1.38,0,1)
  out=np.zeros((len(D),4),'f')
  out[:,:3]=np.array([.962,.866,.783])+np.array([-.607,-.224,.118])*sky[:,None]
  out[mask,:3]=c;out[mask,3]=s
  out=gaussian_filter(out.reshape(H,W,4),(.91,.91,0))
  windows.paste(Image.fromarray(np.uint8(np.clip(out,0,1)*255)),(i%8*W,i//8*H))
 windows.save('源件/GlassArc.png',compress_level=2)
 print('probe time',time.time()-T,flush=True)
if 'windows' not in sys.argv:ambient()
if 'ao' not in sys.argv:reflections()

