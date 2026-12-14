import pickle,numpy as np,sys
from scipy.spatial.transform import Rotation
from design import names
for i,name in enumerate(names):
 P,B,L=pickle.load(open('源件/'+name+'.meshdata','rb'));anim=pickle.load(open('源件/'+name+'.motion','rb'))
 verts={}
 for b,v,_,_ in P['BodyArt']:verts.setdefault(b,[]).append(v)
 for n in verts:verts[n]=np.concatenate(verts[n])
 for c,(F,loop,m) in anim.items():
  res=[]
  for k in range(F+1):
   mat={}
   for n,(par,base) in B.items():
    t=np.eye(4);t[:3,3]=base-(B[par][1] if par else 0)
    if n in m:
     a=m[n][k];t[:3,3]+=a[:3];t[:3,:3]=Rotation.from_quat(a[3:7]).as_matrix()@np.diag(a[7:])
    mat[n]=mat[par]@t if par else t
    if n not in verts:continue
    z=(verts[n]-base)@mat[n][2,:3]+mat[n][2,3]
    if z.min()<-.0005:res.append((z.min(),n,k))
  if res:print(name,c,*min(res))
