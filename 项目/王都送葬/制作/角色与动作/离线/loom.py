"""Offline numeric material baker. Five octaves of corrosion, burnish, weave and embossed rings."""
import numpy as np
from PIL import Image,ImageDraw
import sys,os
out=sys.argv[1]
N=1024
rng=np.random.default_rng(9724)
tiles=[
('ink','272326',.12,.26),('plate','787c86',.71,.58),('blued','4c515e',.69,.47),('brass','bd8745',.69,.55),
('garnet','631826',.03,.22),('linen','99836c',0,.18),('patrol','304351',0,.22),('ochre','9e5816',.01,.19),
('leather','48312b',.06,.32),('mail','4d4847',.58,.45),('iron','413b3e',.62,.42),('rope','7e593b',0,.25),
('edge','c4bfb3',.75,.59),('velvet','3f3131',0,.19),('stone','190f17',.26,.4),('amber','da8444',.37,.67)]
B=np.zeros((4096,4096,3),np.uint8);M=np.zeros((4096,4096,4),np.uint8);D=B.copy()
y,x=np.mgrid[:N,:N].astype(np.float32)/N
def noise(k,h=0):
 a=rng.standard_normal((h or k,k),np.float32)
 return np.asarray(Image.fromarray(a).resize((N,N),Image.Resampling.BICUBIC))
def clip(v):return np.clip(v,0,1)
for i,(name,c,metal,polish) in enumerate(tiles):
 base=np.array(list(bytes.fromhex(c)),np.float32)
 a=noise(5);b=noise(19);fine=noise(410);p=noise(74);dust=noise(N);stain=clip((a*.62+b*.5+p*.27+fine*.23-1.06)*1.35)
 h=.16*fine+.07*dust+.33*p+.8*b
 v=1+.106*a+.075*b+.05*p+.075*fine+.05*dust
 if i in (1,2,3,10,12,14,15):
  scratches=Image.new('L',(N,N));draw=ImageDraw.Draw(scratches)
  for j in range(1700):
   l=rng.exponential(18);angle=rng.normal(.4,1.3);u,w=rng.uniform(0,N,2)
   draw.line((u,w,u+l*np.cos(angle),w+l*np.sin(angle)),fill=int(rng.uniform(50,250)),width=rng.choice([1,1,1,2,3]).item())
  marks=np.asarray(scratches)/255.
  v+=marks*.55+.038*noise(660,32)-stain*.41;h-=marks*1.1+stain*1.5
  grime=clip((-fine*.7-dust*.35-p*.32-b*.18-1.26)*3);v-=grime*.26;h-=grime*.84
  col=v[:,:,None]*base+stain[:,:,None]*np.array([13,2,-7])
  gl=polish+.1*b+.05*p+.06*fine-.18*stain+.11*marks
 elif i==9:
  f=0;g=0
  for k in [0,1]:
   u=(x*35+.5*k)%1-.5;w=(y*23+.5*k)%1-.5
   r=np.sqrt((u*1.33)**2+((w+.14*u))**2)
   f+=np.exp(-((r-.32)/.07)**2)
   g+=np.exp(-((r-.32)/.06)**2)*(.51+w)
  v*=.32+.8*f+.57*g; h+=f*2.5;col=v[:,:,None]*base;gl=polish+.12*fine
 else:
  warp=np.sin(2*np.pi*x*125+b*.53);weft=np.cos(2*np.pi*y*126+p*.48)
  grain=warp*weft+.45*noise(400,22)+.31*noise(23,300)
  if i==11:grain=np.sin((x*37+y*56)*6.28+b*.28)+.43*np.sin(6.28*(x*140+y*163))
  if i in (8,0):grain=noise(235)*.45+noise(95)*.36
  h+=grain*.67;v+=.116*grain-stain*.25;gl=polish+.04*b+.05*fine
  if i in (4,5,6,7,13):
   t=1-y+.002*b+.001*p+.003*fine
   braid=np.cos(x*60*np.pi)*.012
   gold=clip(.9+.6*fine+.3*p-.42*a)*( (abs(t-.075)<.004) | (abs(t-.117-braid)<.003) | (abs(t-.117+braid)<.003) | (abs(t-.156)<.002))
   edge=clip((.24-t)*5.8)
   h+=gold*.43;v+=edge*(.16+.24*b);col=v[:,:,None]*base+gold[:,:,None]*np.array([97,70,37])+edge[:,:,None]*np.array([18,11,6])
  else:col=v[:,:,None]*base
 sl=np.s_[(3-i//4)*N:(4-i//4)*N,i%4*N:(1+i%4)*N]
 B[sl]=np.clip(col,3,245).astype(np.uint8)
 M[sl]=np.uint8(255*clip(np.stack([metal*(1-.47*stain),v*.7,v*.65,gl],-1)))
 gy,gx=np.gradient(h)
 q=np.stack([-gx,gy,np.full_like(gy,1.85)],-1)
 D[sl]=np.uint8(127.5+127.45*q/np.linalg.norm(q,axis=2,keepdims=True))
for n,a in zip(['Livery','MetalGloss','Chisel'],[B,M,D]):
 Image.fromarray(a).save(os.path.join(out,n+'.png'),compress_level=2)
print('Baked',len(tiles))
