"""FREQUENCY 96 — offline sound stage, no external samples or game dependencies."""
import numpy as np
from scipy import signal as sig
from pathlib import Path
import soundfile as sf
R=48000
ROOT=Path(__file__).resolve().parents[1]
WAV=ROOT/'母版'
PLAY=ROOT/'试听'
SCORE=ROOT/'总谱'
for p in [WAV,PLAY,SCORE]:p.mkdir(exist_ok=True)
rng=np.random.default_rng(26734)
pi=np.pi
def seed(i):
    global rng
    rng=np.random.default_rng(i)
def rand(a=0,b=1):return rng.uniform(a,b)
def n(d):return round(d*R)
def ts(d):return np.arange(n(d))/R
def db(x):return 10**(x/20)
def rms(x):return np.sqrt(np.mean(x*x))
def dB(x):return 20*np.log10(np.maximum(x,1e-12))
def unit(x):return x/(np.max(np.abs(x))+1e-10)
def freq(m):return 440*2**((m-69)/12)
def phase(hz):return np.cumsum(hz)*2*pi/R
def ss(hz):return np.sin(phase(hz))
def interp(t,*xy):return np.interp(t,xy[::2],xy[1::2])
def flt(x,a=0,b=0,k=2):
    if not a and not b:return x
    mode='bandpass' if a and b else 'lowpass' if b else 'highpass'
    return sig.sosfilt(sig.butter(k,[a,b] if a and b else a or b,fs=R,btype=mode,output='sos'),x,axis=0)
def noise(t,a=0,b=0,k=2):
    y=flt(rng.standard_normal(len(t)),a,b,k)
    return y/(rms(y)+1e-10)
def env(t,a=.001,r=.009):
    return np.minimum(1,t/a)*np.clip((len(t)/R-t)/r,0,1)
def dec(t,fall,a=.0005,r=.006):
    return env(t,a,r)*np.exp(-t/fall)
def blank(d):return np.zeros((n(d),2))
def stereo(y,p=0):
    if y.ndim==1:y=y[:,None]
    return y*np.stack([np.sqrt(1-np.asarray(p)),np.sqrt(1+np.asarray(p))],-1)
def put(buf,at,y,g=1,p=0,loop=False):
    i=n(at);a=stereo(y,p)*g
    if loop:
        i%=len(buf)
        l=min(len(buf)-i,len(a));buf[i:i+l]+=a[:l]
        if l<len(a):buf[:len(a)-l]+=a[l:]
    else:
        if i>=len(buf) or i+len(a)<=0:return
        buf[max(i,0):min(i+len(a),len(buf))]+=a[max(-i,0):min(len(a),len(buf)-i)]
def room(x,tail=.44,loop=False,early=.012):
    # Two diffuse stereo impulse responses with separate early reflections
    y=np.zeros_like(x)
    t=ts(tail);m=x.mean(axis=1);rg=np.random.default_rng(27)
    for i in [0,1]:
        ir=rg.standard_normal(len(t))*np.exp(-6*t/tail)*np.clip((t-early)*300,0,1)
        ir=flt(ir,230,6200);ir/=np.linalg.norm(ir)
        for a,v in [(1,.55),(1.58,-.28),(2.2,.36),(3.56,.17)]:
            ir[n(early*(a+i*.25))]+=v
        u=sig.oaconvolve(m,ir)
        y[:,i]=u[:len(m)]
        if loop:y[:len(u)-len(m),i]+=u[len(m):]
    return y
def glide(t,start,end,d,fall=.4):
    return start*(end/start)**(np.clip(t/d,0,1)**fall)
def wheel(d,f1=1.7,f2=-.7):
    # Resample a formant-filtered, original voiced vowel through a changing platter speed
    t=ts(d);u=ts(d*max(abs(f1),abs(f2))+1)
    cycle=phase(146+2*np.sin(37*u)+.3*noise(u,0,30))
    voice=sig.sawtooth(cycle,.14)+.14*noise(u,180,5600)
    z=sum(g*flt(voice,a,b) for g,a,b in [(1,500,830),(1.5,1000,1370),(2.2,2350,2900),(1.2,3200,3850)])
    z+=.013*noise(u,5200,8200)
    v=np.linspace(f1,f2,len(t));pos=np.cumsum(v)+n(.4);pos-=pos.min()-100
    return unit(np.interp(pos,np.arange(len(z)),z)*np.minimum(1,abs(v)*2.5)*env(t,.004,.018))
def dust(d):
    t=ts(d);x=.018*noise(t,550,8200)+.028*noise(t,85,430)
    for _ in range(int(d*36)+2):
        q=ts(rand(.0016,.010));i=int(rand(0,len(x)-len(q)))
        x[i:i+len(q)]+=noise(q,1150,8200)*dec(q,rand(.0001,.0014),.00004,.0004)*rand()**3
    return x
def save(p,x):
    assert np.isfinite(x).all() and abs(x).max()<.9999,(p,abs(x).max())
    sf.write(p,x,R,subtype="PCM_16")
def read(key):return sf.read(WAV/(key+'.wav'),always_2d=True)[0]
def transient(d,hz,fall,drop=3,a=.00055):
    t=ts(d);ph=phase(hz*(1+drop*np.exp(-t/.008)+.28*np.exp(-t/.048)))
    return np.sin(ph)*dec(t,fall,a)
