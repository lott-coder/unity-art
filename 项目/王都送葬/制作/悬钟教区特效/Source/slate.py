"""Diagnostic backdrop for the isolated camera, never shipped with prefab assets."""
from PIL import Image
from pathlib import Path
import numpy as np,sys
n=1024
def noise(k,s):
    return np.asarray(Image.fromarray(np.random.default_rng(s).standard_normal((k,k)).astype('f')).resize((n,n),Image.Resampling.BICUBIC))
x,y=np.meshgrid(np.arange(n),np.arange(n))
f=sum(.74**i*noise(12<<i,23+i) for i in range(7))
g=sum(.69**i*noise(9<<i,48+i) for i in range(7))
y0=y+f*1.4
x0=x+np.floor(y0/128)*128+g*1.2
d=np.minimum(128-abs(x0%256-128),64-abs(y0%128-64))
val=.224+np.sin(np.floor(y0/128)*61+np.floor(x0/256)*29)*.021+.013*f-.011*g+.03*noise(n,549)
val+=np.where(d<1.6,-.105,np.where(d<4,.044,0))
slate=np.clip(val[:,:,None]*[.89,.98,1.08],0,1)
Image.fromarray((slate*255).astype('uint8')).save(Path(sys.argv[1])/'Assets/Slate.png')
