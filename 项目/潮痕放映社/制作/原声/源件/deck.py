"""Offline stereo print desk. Time in seconds, pitch in Hz. No sample inputs."""
from pathlib import Path
import wave, zlib
import numpy as np
import scipy.signal as sig
from scipy.io import wavfile
import pyloudnorm as pyln

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'母版'
S=48000
TAU=2*np.pi
si=np.sin
def seed(key):
    global rand
    rand=np.random.default_rng(zlib.crc32(key.encode()))
seed('Tide')
def n(d): return int(round(S*d))
def sec(d): return np.arange(n(d))/S
def db(x): return 10**(x/20)
def level(x): return 20*np.log10(np.maximum(1e-10,x))
def rms(x): return np.sqrt(np.mean(np.square(x,dtype='d')))
def hz(midi): return 440*2**((midi-69)/12)
def filt(x,f,mode='low',order=2):
    return sig.sosfilt(sig.butter(order,f,btype=mode,fs=S,output='sos'),x,axis=0)
def noise(t,lo,hi):
    a=filt(rand.standard_normal(len(t)),[lo,hi],'bandpass')
    return a/max(rms(a),1.e-9)
def pink(t,lo,hi):
    a=noise(t,lo,hi)
    for f in (220,730,2450,6500):
        if lo<f<hi: a+=noise(t,lo,f)
    return a/rms(a)
def amp(t,*pairs):return np.interp(t,pairs[::2],pairs[1::2])
def exp(t,tau):return np.exp(-t/tau)
def pulse(t,att,tau,rel=.01):
    return (1-exp(t,att))*exp(t,tau)*np.clip((len(t)/S-t)/rel,0,1)
def ph(f):return TAU/S*np.cumsum(f)
def taper(a,m1=.001,m2=.01):
    a=a.copy()
    for length,x in [(m1,a),(m2,a[::-1])]:
        b=min(n(length),len(x))
        if b: x[:b]*=np.linspace(0,1,b).reshape((b,)+(1,)*(x.ndim-1))**1.25
    return a
def stereo(x,p):
    theta=(np.clip(p,-1,1)+1)*np.pi/4
    return np.column_stack((x*np.cos(theta),x*np.sin(theta)))
def mix(dst,at,x,g=1,p=0,wrap=False):
    k=n(at); N=len(dst)
    if x.ndim==1:x=stereo(x,p)
    if wrap:
        k%=N
        while len(x):
            j=min(N-k,len(x))
            dst[k:k+j]+=g*x[:j]
            x=x[j:];k=0
    elif k<N and k+len(x)>0:
        a=max(k,0); b=min(N,k+len(x));dst[a:b]+=x[a-k:b-k]*g
def blank(d):return np.zeros((n(d),2),'f')
def room(x,decay,wet=.2,wrap=False,cut=5500,early=.015):
    # Two diffuse impulse responses with asymmetric early wall reflections.
    if not wet:return x
    r=np.random.default_rng(432)
    y=x.copy()
    t=sec(decay*1.25)
    for c in range(2):
        h=r.standard_normal(len(t))*exp(t,decay/6.908)*np.clip((t-early)/.035,0,1)
        h=filt(h,[185,cut],'bandpass')
        h*=.95/np.linalg.norm(h)
        for k,a in zip([early+.003*c,early+.014-.004*c,early+.029+.006*c],[.34,-.24,.16]):
            if n(k)<len(h):h[n(k)]+=a
        tail=sig.oaconvolve(.76*x[:,c]+.24*x[:,1-c],h.astype('f'))
        y[:,c]+=tail[:len(y)]*wet
        if wrap:
            for i in range(len(y),len(tail),len(y)):
                y[:len(tail)-i,c]+=tail[i:i+len(y)]*wet
    return y
def hp(x,h=30,wrap=False):
    return filt(np.concatenate((x[-S:],x)) if wrap else x,h,'high')[-len(x):].astype('f')
def meter(x):return pyln.Meter(S).integrated_loudness(x)
def gain(x,target,ceiling=-2,drive=0):
    k=db(target-meter(x))
    if drive:
        # Soft knee for a small number of drum and felt-key peaks.
        x=np.tanh(k*x*drive)/drive
        k=db(target-meter(x))
    return x*min(k,db(ceiling)/np.max(abs(x)))
def write(path,x,dither=True):
    path=Path(path);path.parent.mkdir(exist_ok=True,parents=True)
    z=np.clip(x,-.99996,.99996)*32767
    if dither:
        r=np.random.default_rng(5544)
        z+=r.random(z.shape,dtype='f')-r.random(z.shape,dtype='f')
    wavfile.write(str(path),S,np.rint(z).astype('<i2'))
def export(key,x,target=-21,ceiling=-2,loop=False,drive=0):
    x=hp(x,28,loop)
    if not loop:x=taper(x,.00025,.024 if len(x)>S//3 else .008)
    if target is not None:x=gain(x,target,ceiling,drive)
    else:x=x*(db(ceiling)/np.max(abs(x)))
    print(f'{key:40s} {len(x)/S:8.3f}s {level(np.max(abs(x))):5.1f}dB {level(rms(x)):6.1f}rms',flush=True)
    write(OUT/(key+'.wav'),x)
def read(path):
    rate,x=wavfile.read(str(path))
    assert rate==S and x.dtype==np.dtype('int16') and x.ndim==2
    return x.astype('f')/32768
