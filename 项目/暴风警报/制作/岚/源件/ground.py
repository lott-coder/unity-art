from studio import *
d=json.loads((cache/'model.json').read_text('utf8'))
def read(f,k=3,dt='f'):return np.fromfile(cache/f,dt).reshape(-1,k)
pts=read('p');ids=read('b',4,'i');weights=read('w',4)
groups=read('groups',1,'i').ravel()
p=pts[:,None,:]-np.array(d['rest'])[ids[:,0:2]];w=weights[:,:2]
q=read('keys',10).reshape(-1,len(d['bones']),10)
mat=Rot.from_quat(q[:,:,3:7].reshape(-1,4)).as_matrix().reshape(len(q),-1,3,3)*q[:,:,None,7:10]
start=0
for k,(n,_) in d['info'].items():
 a=np.arange(start,start+n+1);start+=n+1
 if k.startswith('J'):continue
 result=[]
 for t in a:
  y=(mat[t,:,1,:][ids[:,:2]]*p).sum(2)+q[t,:,1][ids[:,:2]]
  y=(w*y).sum(1);j=y.argmin()
  if y[j]<-3:result.append((round(float(y[j]),2),int(t-a[0]),d['parts'][groups[j]],d['bones'][ids[j,0]]))
 if result:print(k,min(result),set(x[3] for x in result))

