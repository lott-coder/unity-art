from dance import *
clips=pickle.load(open(out/'motion.pkl','rb'))
M=A([[-1.,0,0],[0,0,1],[0,-1,0]])
with open(out/'curves.bin','wb') as f:
 f.write(np.int32(len(rig)))
 for k in rig:f.write(bytes([len(k)])+k.encode('ascii'))
 f.write(np.int32(len(clips)))
 xyz=A([point(k) for k in rig])[None,:,:,None]
 for name,(times,mat) in clips.items():
  f.write(bytes([len(name)])+name.encode('ascii'));f.write(np.int32(len(times)))
  np.float32(times*.001).tofile(f)
  pos=(M@(mat[:,:,:,:3]@xyz+mat[:,:,:,3:]))[:,:,:,0]*.01
  quat=Rotation.from_matrix((M@mat[:,:,:,:3]@M.T).reshape(-1,3,3)).as_quat().reshape(len(times),len(rig),4)
  np.concatenate([pos,quat],axis=2).astype('f4').tofile(f)

