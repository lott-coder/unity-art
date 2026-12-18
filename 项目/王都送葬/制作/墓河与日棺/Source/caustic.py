import numpy as np
from PIL import Image
from pathlib import Path
from scipy.ndimage import map_coordinates
import os
os.chdir(Path(__file__).resolve().parent.parent)
rng=np.random.default_rng(30570);n=1024
y,x=np.mgrid[0:n,0:n]/n
def noise(x,y,m,n):
 p=rng.normal(size=(m,n));return map_coordinates(p,[np.mod(y*m,m),np.mod(x*n,n)],mode='grid-wrap',order=3)
a=noise(x,y,7,6);b=noise(x,y,8,9)
u=x+.023*a;v=y+.013*b
h=1.04*noise(u,v,62,14)+.76*noise(u,v,24,17)+.29*noise(u,v,120,41)+.1*noise(u,v,220,113)+.038*noise(u,v,322,354)
def save(a,fn):Image.fromarray(np.uint8(np.clip(a,0,255))).save('Paint/'+fn+'.png')
dx=np.roll(h,1,1)-np.roll(h,-1,1);dy=np.roll(h,1,0)-np.roll(h,-1,0)
g=np.stack([dx*.64,dy*.48,np.ones_like(h)],2);g/=np.linalg.norm(g,axis=2)[:,:,None]
normal=(g+1)*127.5
s=np.clip(dy-.44,0,1)**1.5
color=np.array([16,59,71])+s[:,:,None]*[111,168,188]+h[:,:,None]*[5,10,13]+a[:,:,None]*[3,8,6]
rgba=np.concatenate([color,(161+12*a+63*s)[:,:,None]],2)
# bottom rows in PNG represent south
X=np.arange(2048)*53/2048-21;Z=159-np.arange(2048)*83/2048
def tile(img):
 return img[np.int32((-Z[:,None]*n/7.15)%n),np.int32((X[None,:]*n/9.2)%n)]
def mask(dist):
 v=np.clip(1-dist,0,1);return v*v*(3-2*v)
blend=mask((abs(X)-3.21)/1.38)[None,:]*mask((abs(Z-100)-6.27)/1.63)[:,None]
t=tile(rgba);t[:,:,3]*=1-.553*blend
save(t,'Water')
save(tile(normal),'Water_N')
c=41+12*b+23*noise(x,y,11,5)+6*noise(x,y,53,18)+2*h
save(np.stack([c+27,c+80,c+109],2),'Glass')
