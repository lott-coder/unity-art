import numpy as np,sys,math
from pathlib import Path
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter
root=Path(sys.argv[1])
n=2048;rng=np.random.default_rng(731)
y,x=np.mgrid[-1:1:2048j,-1:1:2048j].astype('f')
r=np.sqrt(x*x+y*y)
f=np.zeros_like(r)
for k,w in [(72,4),(17,2.8),(4,2.4),(1.3,1.5)]:
    a=gaussian_filter(rng.normal(size=r.shape).astype('f'),(k*.39,k)); f+=a*w/a.std()
c=np.array([8,14,30])+np.exp(-r[...,None]**2*3.3)*np.array([31,49,62])+f[...,None]*np.array([.43,.72,1.])
im=Image.fromarray(c.clip(0,255).astype('uint8'))
d=ImageDraw.Draw(im,'RGBA')
def p(a,r):return (1024+math.cos(a)*r,1024+math.sin(a)*r)
for rad,w in [(130,2),(144,1),(270,2),(281,1),(445,3),(491,1),(505,2),(667,2),(672,1),(810,3)]:
    d.ellipse((1024-rad,1024-rad,1024+rad,1024+rad),outline=(103,176,192,72),width=w)
for j in range(144):
    a=j*math.tau/144
    d.line([p(a,448),p(a,464+(17 if j%6==0 else 0))],(165,183,185,63),width=2)
    if j%6==0:
        d.line([p(a,500),p(a,666)],(125,188,202,32),width=1)
        d.polygon([p(a,500),p(a+.019,521),p(a,560),p(a-.019,521)],fill=(113,179,181,45))
    if j%18==0:
        d.line([p(a,146),p(a,266)],(160,178,199,39),width=2)
        d.polygon([p(a,297),p(a+.064,343),p(a,430),p(a-.064,343)],outline=(137,198,198,48),width=2)
for i in range(540):
    x,y=rng.integers(0,2048,2)
    r=rng.choice([1,1,1,2,2,3])
    d.ellipse((x-r,y-r,x+r,y+r),fill=(155,210,217,int(rng.integers(11,106))))
im.save(root/'Slate.png')