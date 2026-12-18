"""Offline only. Audio times in seconds, amplitude linear unless suffixed dB."""
from pathlib import Path
import numpy as np, soundfile as sf, scipy.signal as sg, pyloudnorm as ln
import functools,zlib
S=48000
ROOT=Path(__file__).resolve().parent.parent
OUT=ROOT/'母版'; OUT.mkdir(exist_ok=True)
rng=np.random.default_rng(391)
def seed(s): rng.bit_generator.state=np.random.default_rng(zlib.crc32(s.encode())).bit_generator.state
def u(a=0,b=1):return rng.uniform(a,b)
def sec(d):return round(d*S)
def T(d):return np.arange(sec(d),dtype=float)/S
def db(x):return 10**(x/20)
def dB(x):return 20*np.log10(max(x,1e-12))
def peak(x):return max(1e-8,np.max(np.abs(x)))
def rms(x):return np.sqrt(np.mean(x**2)+1.e-16)
def norm(x):return x/peak(x)
def stereo(x,p=0):return x[:,None]*np.sqrt([1-p,1+p])
def hp(x,f=30,n=2):return sg.sosfilt(sg.butter(n,f,'highpass',fs=S,output='sos'),x,axis=0)
def lp(x,f,n=2):return sg.sosfilt(sg.butter(n,f,'lowpass',fs=S,output='sos'),x,axis=0)
def noise(d,lo,hi,n=2):
    x=rng.standard_normal(sec(d))
    return norm(lp(hp(x,lo,n),hi,n))
def env(t,*pts):return np.interp(t,pts[::2],pts[1::2])
def ease(x):return .5-.5*np.cos(np.pi*np.clip(x,0,1))
def taper(x,a=.001,b=.012):
    y=x.copy()
    n=min(len(x),max(1,sec(a)));m=min(len(x),max(1,sec(b)))
    y[:n]*=ease(np.linspace(0,1,n)).reshape((n,)+(1,)*(x.ndim-1))
    y[-m:]*=ease(np.linspace(1,0,m)).reshape((m,)+(1,)*(x.ndim-1))
    return y
def place(y,at,x,gain=1,p=0,loop=False):
    if y.ndim==2 and x.ndim==1:x=stereo(x,p)
    i=sec(at)
    if loop:
        i%=len(y)
        if i+len(x)>len(y):y[:i+len(x)-len(y)]+=x[len(y)-i:]*gain
    elif i<0:x=x[-i:];i=0
    n=min(len(y)-i,len(x))
    if n>0:y[i:i+n]+=x[:n]*gain
def ring(d,f,a=.002,tau=.14,bend=0,speed=.04,phase=0):
    t=T(d)
    return np.sin(2*np.pi*(f*t+bend*speed*(1-np.exp(-t/speed)))+phase)*ease(t/a)*np.exp(-t/tau)*ease((d-t)/min(.025,d*.2))
def cavity(x,rt=.7,wet=.3,pre=.018,sz=1):
    # diffuse partition, followed by three first-order stone reflections
    if not wet:return x
    def convolve(v,k):
        h=ir(round(rt,3),round(pre,4),sz,k)
        return sg.oaconvolve(v.astype('f'),h,mode='full')[:len(v)]
    if x.ndim==1:return x+wet*convolve(x,0)
    v=np.mean(x,axis=1)
    return x+wet*np.stack([convolve(v,i+1) for i in [0,1]],axis=1)
@functools.lru_cache(maxsize=50)
def ir(rt,pre,sz,k):
    gen=np.random.default_rng(871+k)
    t=T(rt+pre);d=np.maximum(t-pre,0)
    h=gen.normal(size=len(t))*ease(d/.025)*np.exp(-6.91*d/rt)
    h=lp(hp(h,100),4200)+.55*lp(h,1400)
    h=h/np.linalg.norm(h)
    for delay,amp in [(.001,.38),(.013,-.25),(.032,.31),(.071,-.20),(.107,.12)]:
        h[sec((pre+delay*sz)*(1+gen.uniform(-.12,.12)))]+=amp
    return h.astype('f')
def endpoint(x,loop):
    if not loop:return taper(x,.00025,min(.08,len(x)/S*.095))
    return x
def wrap_tail(x,n):
    y=x[:n].copy()
    y[:len(x)-n]+=x[n:]
    return y
def compress(x,drive=1):return np.tanh(x*drive)
def loud(x):return ln.Meter(S).integrated_loudness(x.astype(float))
def write(name,x,pk=-5,lu=None,drive=1.4,loop=False,f=29):
    if loop:x=hp(np.concatenate([x[-S:],x]),f)[S:]
    else:x=hp(x,f)
    x=endpoint(x,loop)
    if drive:x=norm(compress(norm(x)*drive))
    else:x=norm(x)
    extra=min(pk,lu-loud(x)) if lu is not None else pk
    y=x*db(extra)
    sf.write(OUT/(name+'.wav'),y,S,subtype='PCM_16')
    return y
