from draw import *
from scipy.ndimage import gaussian_filter
from preview import temp
N=512
rng=np.random.default_rng(697)
def field(h,w):
 a=rng.normal(size=(h,w)).astype('f')
 return np.asarray(Image.fromarray(a).resize((N,N),Image.Resampling.BICUBIC))
y,x=np.mgrid[:N,:N].astype('f')/N
inks=[Image.new('RGB',(8*N,8*N)) for j in range(3)]
for c,clr in enumerate(pal):
 big,mid,fine=field(6,6),field(33,33),field(N,N)
 relief=.43*big+.14*mid+.06*fine
 paint=.062*big+.025*mid+.029*fine+.025*field(64,11)
 metal=0;gloss=.21
 if c in [0,1,2,3,4,5,6,54,55,60]:
  k=field(3,3)
  knot=0
  for j in range(2):
   d=np.hypot(x-rng.uniform(.24,.72),(y-rng.uniform(.15,.8))*2.35)
   knot+=np.exp(-d*12)
  u=x+k*.018+.014*field(4,9)+.022*big*.25+.11*knot
  f=np.sin(127*u+2*field(3,5))
  grain=(f*.46+np.sin(323*u)*.28+np.sin(u*411)*.13+field(8,160)*.43)
  veins=np.clip(-f-.74,0,1)*field(7,5)
  paint+=grain*.146-.27*veins-.6*knot+.056*field(4,46)
  relief+=grain*.54+2.4*veins
  gloss=.49 if c in [6,55] else .28
 elif c in [11,12,7,63]:
  metal=.54;gloss=.56
  paint+=.047*field(2,44)+.12*np.sin(y*7+.5*big)
  relief*=.4
 elif c in range(8,16) or c in [40,41,42,43]:
  loom=np.sin(319*x)*np.cos(319*y)+np.sin(81*y+218*x)
  paint+=.053*loom+.049*field(19,204)
  relief+=loom*.235
 elif c in range(32,40):
  l=field(21,3);z=field(48,6)
  p=gaussian_filter(field(20,20),1.5)
  veins=np.maximum(0,.11-abs(p))
  paint=.51*paint+.055*l+.024*z+veins*1.48
  relief=.24*relief+.25*l+.083*z+veins
  gloss=.61 if c<=36 else .26
 elif c in range(24,32) or 56<=c<=62:
  veins=np.maximum(0,.06-abs(field(10,9)))*field(11,11)
  paint+=.043*field(97,82)-veins*2.1+.05*field(12,5)+.033*np.floor(mid*.84)
  relief+=.19*field(91,84)+3.4*veins
 else:
  relief*=.6
 edge=np.minimum.reduce([x,1-x,y,1-y]);paint-=.078*np.exp(-edge*11)
 paint+=.018*field(133,56)+.031*(.5-y)
 base=(1+paint[...,None])*clr+np.array([5,2,-4])*big[...,None]
 gy,gx=np.gradient(gaussian_filter(relief,.73))
 normal=np.stack([-gx*1.62,-gy*1.62,1+0*x],axis=-1);normal/=np.linalg.norm(normal,axis=2,keepdims=True)
 for im,a in zip(inks,[base,normal*127.5+127.5,np.stack([metal+0*x,gloss+.23*paint,0*x],axis=2)*255]):
  im.paste(Image.fromarray(np.clip(a,0,255).astype('uint8')),(N*(c%8),N*(c//8)))
for im,n in zip(inks,['Gouache','Toolmarks','Finish']):
 if n=='Finish':
  im=im.convert('RGBA');im.putalpha(im.getchannel(1))
 im.save(temp/(n+'.png'),compress_level=2)
