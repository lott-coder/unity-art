from pathlib import Path
from PIL import Image
import numpy as np,hashlib,sys,math,re
P=Path(sys.argv[1]); target=Path(sys.argv[2]); report=[]
def say(*t):
 txt=" ".join(map(str,t));print(txt);report.append(txt)
for f in ['Entry','Cross','Outer05','Ready']:
 before=np.asarray(Image.open('../预览/'+f+'.png')).astype(float);after=np.asarray(Image.open(P/'Proofs'/(f+'.png'))).astype(float)
 err=abs(before-after);say('Standalone BC7',f,'MAE %.4f peak %d'%(err.mean(),err.max()))
pics=[Image.open(fn).crop((340,0,640,177)) for fn in sorted((P/'Proofs').glob('Flicker*.png'))]
assert len(pics)==96
first=np.asarray(pics[0]).astype(int)
say('Loop 96 samples, changed pixels max',max(np.any(first!=np.asarray(pic),axis=2).sum() for pic in pics),'seam pixels',np.any(first!=np.asarray(pics[-1]),axis=2).sum())
pics[0].save('../预览/Bellows.webp',save_all=True,append_images=pics[1:-1],loop=0,duration=[33,33,34]*31+[33,34],lossless=True)
g=np.arange(1.1,15.56,.02)[:,None];turn=np.linspace(0,2*np.pi,361)[None,:];yaw=np.clip(64-38*(g-1.38)/4.42,26,64)*np.pi/180
r=(np.maximum(0,7.78**2-(g*np.sin(turn)/2)**2))**.5-abs(np.cos(turn))*g/2
for ratio in [16/9,4/3]:
 for l in [0,1]:
  d=(4.35+.505*g+.65*l)*max(1,1.43/ratio)
  dist=np.sqrt(r**2+d**2-2*d*r*np.cos(turn+yaw));k,j=np.unravel_index(dist.argmax(),dist.shape)
  say('Static yaw aspect %.3f lift %d max camera radius %.3f m at %.2f gap'%(ratio,l,dist.max(),g[k,0]))
for f in (target/'ForgeArena').glob('*.obj'):
 pts=np.array([list(map(float,l.split()[1:])) for l in f.read_text().splitlines() if l.startswith('v ')])
 ids=np.array([[int(c.split('/')[0])-1 for c in l.split()[1:]] for l in f.read_text().splitlines() if l.startswith('f ')])
 A=pts[ids]
 area=np.linalg.norm(np.cross(A[:,1]-A[:,0],A[:,2]-A[:,0]),axis=1)
 assert np.isfinite(A).all() and area.min()>1e-9,(f,area.min())
 A=A[A[:,:,1].max(axis=1)>.85]
 if not len(A):continue
 A=A[:,:,[0,2]];delta=np.roll(A,1,axis=1)-A
 proj=np.clip(-np.sum(A*delta,axis=2)/np.maximum(1e-12,np.sum(delta*delta,axis=2)),0,1)
 dist=np.linalg.norm(A+delta*proj[:,:,None],axis=2)
 factor=1.135 if f.stem!='Mists' else 1
 say(f.stem,len(ids),'tris, min projected edge above 0.85 m at %.3f'% (dist.min()*factor))
 assert dist.min()*factor>15
for n in ['ForgeArena','ForgeHud']:
 hashes=[]
 for f in sorted((target/n).glob('*')):
  if f.is_file():
   assert f.read_bytes()==(P/'Assets/Game/Art'/n/f.name).read_bytes(),f.name
   hashes.append(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+n+'/'+f.name)
 say(n,len(hashes),'files checked')
 Path('../预览/'+n+'.sha256').write_text('\n'.join(hashes)+'\n',encoding='utf8')
Path('../预览/Checks.txt').write_text('\n'.join(report)+'\n',encoding='utf8')
