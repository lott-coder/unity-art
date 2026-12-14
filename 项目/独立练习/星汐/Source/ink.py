"""2D smoke study. Y up, unit square, periodic spectral pressure projection.
Toy hot tracer, no combustion chemistry. Script stays outside Unity."""
import sys
from pathlib import Path
import numpy as np
from scipy.ndimage import map_coordinates,gaussian_filter
from PIL import Image,ImageDraw
n=int(sys.argv[2])
out=Path(sys.argv[1])
out.mkdir(exist_ok=True)
def save_field():
    y,x=np.mgrid[:n,:n]/n
    xx=x-.5
    rng=np.random.default_rng(190)
    def field(s):
        a=gaussian_filter(rng.normal(size=x.shape),n*s,mode='wrap')
        return a/np.std(a)
    fy=np.fft.fftfreq(n)[:,None];fx=np.fft.fftfreq(n)[None,:]
    ksq=fx**2+fy**2; ksq[0,0]=1
    # Counter-rotating jets on either side of a narrow rising plume.
    u=field(.014)*.065+field(.047)*.125
    v=field(.025)*.136+.04
    z=np.zeros_like(y)
    heat=z.copy()
    for h,d,r,a in [(.33,.09,.105,.9),(.41,.055,.05,.41),(.22,.142,.067,-.42)]:
        for sign in (-1,1):
            dx=xx-sign*d; dy=y-h
            f=np.exp(-(dx*dx+dy*dy)/r**2)*a/r*sign
            u+=dy*f; v-=dx*f
    def project(u,v):
        a,b=np.fft.fft2(u),np.fft.fft2(v)
        p=(fx*a+fy*b)/ksq
        return np.fft.ifft2(a-fx*p).real,np.fft.ifft2(b-fy*p).real
    dt=.0125
    frames=[]
    for it in range(96):
        if it<13:
            taper=(1-it/13)**.6
            src=np.exp(-((xx/(.061+it*.003))**2+((y-.237)/.067)**2))*(.5+.21*field(.019)).clip(.1,.95)*taper
            z+=src*.54;heat+=src*.61
            v+=src*.29;u+=src*xx*2.6
        v+=dt*(heat*2.8-z*.21)
        w=np.gradient(v,axis=1)-np.gradient(u,axis=0)
        ny,nx=np.gradient(np.abs(w))
        boost=dt*7*w/np.sqrt(nx*nx+ny*ny+1e-11)
        u+=ny*boost; v-=nx*boost
        u,v=project(u,v)
        pos=np.array([y-dt*v,x-dt*u])*n
        def advance(a): return map_coordinates(a,pos,order=1,mode='grid-wrap')
        u,v=advance(u)*.993,advance(v)*.993
        z=advance(z)*.991;heat=advance(heat)*.954
        if it%4==3:
            t=it/95
            # Edge margins stop neighboring tiles leaking through.
            b=np.clip(np.minimum.reduce([x,y,1-x,1-y])/.085,0,1)
            a=(1-np.exp(-z*2.7))*b*np.clip((1-t)*2.6,0,1)
            light=(np.gradient(z,axis=0)*n*.032+np.gradient(z,axis=1)*n*.018).clip(-.42,.74)
            col=np.array([.12,.22,.43])+light[...,None]*np.array([.42,.78,.72])
            col+=np.clip(heat[...,None]*1.45,0,1)*np.array([.24,.73,.63])
            hot=np.clip(heat[...,None]*1.04-.52,0,1)
            col=col*(1-hot)+hot*np.array([1.,.82,.46])
            rgba=np.concatenate([col,a[...,None]],axis=2)[::-1].copy()
            frames.append((rgba.clip(0,1)*255).astype('uint8'))
    im=Image.fromarray(np.vstack([np.hstack(frames[k:k+6]) for k in range(0,24,6)]))
    im.save(out/'Plume.png')
    print('Smoke alpha sums', [int(a[:,:,3].sum()/255) for a in frames])
save_field()
if n<200:sys.exit()
# Eight ink cels. Each list is a distinct silhouette drawn on a 200-unit field.
cels=[
 [(-6,-3),(-21,-7),(-5,-6),(4,-28),(5,-5),(26,0),(4,5),(-7,23),(-5,6),(-18,6)],
 [(-11,-12),(-37,-42),(-7,-20),(13,-82),(10,-12),(52,-22),(16,1),(84,13),(13,11),(20,28),(5,18),(-9,73),(-10,16),(-45,38),(-17,6),(-78,-5)],
 [(-17,-10),(-56,-62),(-6,-19),(23,-96),(11,-15),(41,-37),(18,-5),(96,4),(16,9),(61,46),(9,16),(-17,87),(-11,18),(-43,50),(-21,9),(-96,-2)],
 [(-10,-8),(-40,-48),(-3,-12),(23,-78),(8,-8),(31,-17),(11,-2),(85,2),(10,5),(32,25),(5,10),(-17,73),(-7,10),(-40,31),(-11,5),(-84,0)],
 [(-6,-4),(-26,-31),(-2,-7),(16,-58),(5,-4),(60,0),(6,4),(25,17),(4,6),(-11,45),(-5,6),(-16,9),(-6,3),(-58,0)],
 [(-3,-3),(9,-40),(3,-3),(41,0),(3,3),(-9,36),(-3,3),(-34,0)],
 [(-2,-2),(6,-20),(2,-2),(21,0),(2,2),(-4,19),(-2,2),(-20,0)],
 [(-1,0),(2,-8),(1,0),(10,0),(1,1),(-2,8),(-1,1),(-10,0)]]
atlas=Image.new('RGBA',(1024,512))
for i,points in enumerate(cels):
    plate=Image.new('RGBA',(1024,1024))
    d=ImageDraw.Draw(plate)
    for f,c in [(1,(255,122,24,240)),(.81,(255,216,86,255)),(.52,(255,252,212,255))]:
        d.polygon([(512+5*f*a,512+5*f*b) for a,b in points],fill=c)
    atlas.paste(plate.resize((256,256),Image.Resampling.LANCZOS),((i%4)*256,(i//4)*256))
atlas.save(out/'Flare.png')
# Two seamless noise channels and a feathered lozenge for Shuriken.
r=np.random.default_rng(827)
noise=[]
for i in range(2):
    a=0
    for f in range(5):
        q=gaussian_filter(r.normal(size=(512,512)),21/2**f,mode='wrap')
        a=a+q/np.std(q)*.62**f
    noise.append((np.clip(a*.149+.5,0,1)*255).astype('uint8'))
Image.fromarray(np.dstack([*noise,noise[0]])).save(out/'Flow.png')
y,x=np.mgrid[-1:1:128j,-1:1:128j]
d=np.abs(x)+np.abs(y)
b=np.exp(-6*(x*x+y*y))*.34+np.clip((.86-d)*3.6,0,1)*.9
Image.fromarray((np.dstack([np.ones_like(b)]*3+[b.clip(0,1)])*255).astype('uint8')).save(out/'Seed.png')