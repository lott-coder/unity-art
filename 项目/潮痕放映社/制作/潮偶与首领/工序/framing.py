from motion import *
def project(name="ScreenWhale",fit=0):
 d=dict(np.load(base/'校验'/(name+'.npz')))
 if fit:
  d['Tail'][:,2]+=0
  d['Tail'][:,5]=d['Tail'][:,5]*.45+fit
  d['Flukes'][:,5]+=12
 with open(base/'校验'/(name+'.dat'),'rb') as fi:_,_,bones,parts=pickle.load(fi)
 N=len(d['Hull']);tr=defaultdict(list) if False else {b:[] for b in bones}
 for xyz,_,_,_,_,wt in parts:
  for p,w in zip(xyz,wt):tr[max(w,key=w.get)].append(p)
 A={};offset={}
 pos=np.array([6.02,1.05,-3.82]);aim=np.array([-.41,1.11,-.94]);front=unit(aim-pos);side=unit(np.cross(Y,front));up=unit(np.cross(front,side))
 bounds=[]
 for bn,(p,parent) in bones.items():
  if bn=='Base':
   A[bn]=np.repeat(np.eye(3)[None],N,0);offset[bn]=np.zeros((N,3));continue
  if bn not in d:continue
  z=d[bn];R=Rotation.from_euler('xyz',z[:,3:6],degrees=True).as_matrix()*z[:,None,6:]
  A[bn]=A[parent]@R
  offset[bn]=offset[parent]+np.einsum('nij,nj->ni',A[parent],p+z[:,:3])-A[bn]@p
  if not tr[bn]:continue
  from scipy.spatial import ConvexHull
  xyz=np.stack(tr[bn]);xyz=xyz[ConvexHull(xyz).vertices]
  world=(np.einsum('kp,njp->nkj',xyz,A[bn])+offset[bn][:,None,:])[:,:,[0,2,1]]+np.array([0,0,2.5])-pos
  proj=np.einsum('nkp,pm->nkm',world,np.stack([side,up,front],1))
  pix=proj[:,:,:2]/proj[:,:,2,None]*(540/tan(radians(44.5*.5)))+np.array([960,540])
  bounds.append((bn,pix.max(axis=1)))
 m=np.stack([x[1] for x in bounds])
 for c in json.loads((base/'源件/Cuts.json').read_text())[name]:
  if c['name']=='Exit':continue
  mm=m[:,c['start']:c['end']+1];ix=np.unravel_index(mm[:,:,0].argmax(),mm.shape[:-1])
  print(c['name'],bounds[ix[0]][0],int(1920-np.max(mm[:,:,0])),int(1080-np.max(mm[:,:,1])))
for x in [0]:
 print(x);project(fit=x)


