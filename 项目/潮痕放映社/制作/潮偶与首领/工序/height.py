from motion import *
def lowest(name,anim):
 with open(base/'校验'/(name+'.dat'),'rb') as f:_,_,bones,parts=pickle.load(f)
 d=anim;N=next(iter(d.values())).shape[0]
 A={};offset={}
 for bn,(p,parent) in bones.items():
  if bn=='Base':
   A[bn]=np.repeat(np.eye(3)[None],N,0);offset[bn]=np.zeros((N,3));continue
  if bn not in d:continue
  a=d[bn];R=Rotation.from_euler('xyz',a[:,3:6],degrees=True).as_matrix()*a[:,None,6:]
  A[bn]=A[parent]@R
  offset[bn]=offset[parent]+np.einsum('nij,nj->ni',A[parent],p+a[:,:3])-A[bn]@p
 xv=np.vstack([x[0] for x in parts]);w=[u for x in parts for u in x[5]]
 idx={b:[] for b in A}
 for j,q in enumerate(w):
  for b,v in q.items():
   if v>0:idx[b].append((j,v))
 out=np.zeros((N,len(xv)),np.float32)
 for bn,gp in idx.items():
  if not gp:continue
  jj,ww=zip(*gp);g=xv[list(jj)]
  y=(np.einsum('nj,kj->nk',A[bn][:,2],g)+offset[bn][:,2,None])*np.array(ww)[None,:]
  out[:,list(jj)]+=y
 return out.min(1),[max(w[j],key=w[j].get) for j in out.argmin(1)]
if __name__=='__main__':
 for i,name in enumerate(ids):
  anim=dict(np.load(base/'校验'/(name+'.npz')))
  vals,bn=lowest(name,anim)
  print(name)
  for c in json.loads((base/'源件/Cuts.json').read_text())[name]:
   if 'Exit' in c['name'] or 'P2' in c['name']:continue
   ii=c['start']+np.argmin(vals[c['start']:c['end']+1]);print(c['name'],round(float(vals[ii]),3),bn[ii],end=' | ')
  print()
