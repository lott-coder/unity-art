from dance import *
rs,parts=pickle.load(open(out/'studio.pkl','rb'));clips=pickle.load(open(out/'motion.pkl','rb'))
def positions(M,k):return M[:,list(rs).index(k)]@np.r_[point(k),1]
for n,(times,mat) in clips.items():
 r=mat[:,:,:3,:3];ang=np.rad2deg(np.arccos(np.clip(((r[:-1]*r[1:]).sum((2,3))-1)*.5,-1,1)))
 i,j=np.unravel_index(ang.argmax(),ang.shape)
 left=positions(mat,'Foot.L');right=positions(mat,'Foot.R')
 print(n,'ankles',np.round(max(np.ptp(left,axis=0).max(),np.ptp(right,axis=0).max()),4),'max step',list(rs)[j],round(ang[i,j],1),times[i])
 if n in ('RoomIdle','BattleIdle','Guard','Parry','Down'):
  for i in {'RoomIdle':[0,130,148,163],'BattleIdle':[0,120],'Guard':[16],'Parry':[2,7,10,14],'Down':[34,48,90]}[n]:print(' ',int(times[i]),' '.join('%s%s'%(k,positions(mat,k)[i].round(1)) for k in ['ReelFace','FilmOut','Hand.R','Hand.L','Hips','FilmTip']))
 if n=='Down':
  for nm,(v,f,uv,w,ma) in parts.items():
   weight=np.zeros((len(v),len(rs)),np.float32)
   for i,ww in enumerate(w):
    for key,value in ww.items():weight[i,list(rs).index(key)]=value
   z=np.einsum('tij,ij->ti',np.einsum('tbj,ib->tij',mat[:,:,2,:],weight),np.c_[v,np.ones(len(v))])
   print(nm,round(z.min(),2),times[z.min(1).argmin()],z.min(1)[::10].round(1))

