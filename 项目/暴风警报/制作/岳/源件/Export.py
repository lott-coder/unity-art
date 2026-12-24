from Motion import *
import struct
from Check import ground
def generate():
 model();mesh();base();attacks()
 # Keep scale isolated on deform leaves, so parent stretch never shears the elbow or boot.
 for k in list(names):
  if k.startswith(('Shoulder','Thigh','Shin')):
   extra=k+'Flex';bind[extra]=bind[k].copy();parents[extra]=k
   for j in [0,1]:
    src.weights[src.weights[:,j]==names.index(k),j]=len(names)
   for clip in clips.values():
    for q in clip:
     q[extra]=q[k].copy();q[k]=q[k].copy();q[k][:3,1]=unit(q[k][:3,1])
   names.append(extra)
 def rel(q,k):
  return np.linalg.solve(q[parents[k]],q[k]) if parents[k] else q[k]
 def row(q,k):
  a=rel(q,k);s=np.linalg.norm(a[:3,:3],axis=0);r=R.from_matrix(a[:3,:3]/s).as_quat()
  return [*a[:3,3]/100,*r,*s]
 def encode(qs):
  mat=np.array([[row(q,k) for k in names] for q in qs])
  for t in range(1,len(mat)):
   mat[t,np.sum(mat[t,:,3:7]*mat[t-1,:,3:7],axis=1)<0,3:7]*=-1
  assert np.isfinite(mat).all()
  return mat.astype('f4')
 motion={k:encode(qs) for k,qs in clips.items()}
 with (work/'Yue.bin').open('wb') as fd:
  def put(s):
   v=s.encode('ascii');fd.write(bytes([len(v)])+v)
  def puti(v):fd.write(struct.pack('<i',v))
  puti(len(names))
  for k in names:
   put(k);puti(names.index(parents[k]) if parents[k] else -1)
   fd.write(np.array(row(bind,k),'f4').tobytes())
  puti(len(src.verts));puti(len(src.inds)*3)
  for dat,kind in [(src.verts/100,'f4'),(src.norms,'f4'),(src.cols,'u1'),(src.weights,'f4'),(src.inds,'i4')]:fd.write(dat.astype(kind).tobytes())
  puti(len(clips))
  for k,mat in motion.items():
   put(k);puti(len(mat));fd.write(mat.tobytes())
 print(len(names),'bones',len(clips),'actions',sum(map(len,clips.values())),'keyed frames')
 dry={k:dict(key=k,frames=len(v)-1,loop=k in ('Idle','WalkF','WalkB','Crouch','Guard','GuardLow')) for k,v in clips.items()}
 for k,(f,a,tip,w) in events.items():
  dry[k].update(peak=f,tip=tip,pos=np.round(clips[k][f][tip][:3,3]/100,4).tolist(),reach=data[k]['reach'],start=data[k]['start'],active=data[k]['active'])
 Path('../预览/cues.json').write_text(json.dumps(dry,ensure_ascii=False,indent=2),encoding='utf8')
 # Separate, self-contained portable scene data for the .blend authoring file.
 cursor=0;mapping=[]
 for s in sections:
  mapping.append([s.id,cursor,len(s.p),len(s.f)]);cursor+=len(s.p)
 np.savez_compressed(work/'Edit.npz',v=src.verts/100,f=src.inds,w=src.weights,n=src.norms,c=src.cols,names=names,
   parents=[parents[k] for k in names],bind=np.array([bind[k][:3,3] for k in names])/100,
   actions=list(motion),sections=mapping,**motion)
 if 'audit' in sys.argv:ground()
if __name__=='__main__':generate()

