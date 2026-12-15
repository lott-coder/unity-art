"""栖灯渡 · offline 48 kHz session. No input audio files."""
from pathlib import Path
import numpy as np, soundfile as sf, scipy.signal as sg, pyloudnorm as pyln
from numpy import pi,sin,exp,sqrt,cos
import zlib,os
ROOT=Path(__file__).resolve().parents[1]
OUT=Path(os.environ.get('RIVER_PRINT', ROOT/'母版'))
OUT.mkdir(exist_ok=True,parents=True)
SR=48000
M=pyln.Meter(SR)
rng=np.random.default_rng(39)
def seed(label): rng.bit_generator.state=np.random.default_rng(zlib.crc32(label.encode())).bit_generator.state
def rand(a=0,b=1): return rng.uniform(a,b)
def choose(t):return t[rng.integers(len(t))]
def n(d):return int(round(d*SR))
def tme(d):return np.arange(n(d))/SR
def db(v):return 20*np.log10(v+1e-11)
def amp(d):return 10**(d/20)
def rms(x):return sqrt(np.mean(np.square(x,dtype=np.float64)))
def unit(x):return x/max(rms(x),1e-9)
def norm(x):return x/max(abs(x).max(),1e-8)
def hz(k):return 440*2**((k-69)/12)
def env(t,*pts):return np.interp(t,pts[::2],pts[1::2])
def atk(t,d=.002):return np.sin(np.minimum(1,t/d)*pi/2)**2
def end(t,d):return atk(t[::-1],d)
def osc(f):return sin(2*pi/SR*np.cumsum(f))
def glide(t,f,f1,tau):return sin(2*pi*(t*f1+(f-f1)*tau*(1-exp(-t/tau))))
def lp(x,f,order=2):return sg.sosfilt(sg.butter(order,f,fs=SR,output='sos'),x,axis=0)
def hp(x,f,order=2):return sg.sosfilt(sg.butter(order,f,fs=SR,btype='high',output='sos'),x,axis=0)
def air(t,lo,hi):return unit(lp(hp(rng.normal(size=len(t)),lo),hi))
def wander(t,rate):
    m=max(3,round(t[-1]*rate)+2)
    return np.interp(t,np.linspace(0,t[-1],m),rng.uniform(-1,1,m))
def ring(d,f,decay,ratios=(1,1.58,2.19,2.94,4.18),v=(1,.42,.38,.17,.12),a=.00065):
    t=tme(d); x=t*0
    for i,(r,w) in enumerate(zip(ratios,v)):
        if r*f<16100:x+=w*sin(2*pi*f*r*t+rand(0,5))*exp(-(1+.31*i)*t/decay)
    return x*atk(t,a)*end(t,min(.018,d*.12))
def filt(x,f,q):
    b,a=sg.iirpeak(f,q,fs=SR)
    return sg.lfilter(b,a,x)
def add(buf,sec,x,g=1,p=0,loop=False):
    j=n(sec)
    if loop:j%=len(buf)
    start=max(0,-j); j=max(0,j)
    if start>=len(x) or j>=len(buf):return
    x=x[start:]
    if buf.ndim==2 and x.ndim==1:
        if not np.isscalar(p):p=np.asarray(p)[start:]
        x=np.stack([x*sqrt(1-p),x*sqrt(1+p)],axis=1)
    m=min(len(x),len(buf)-j)
    buf[j:j+m]+=x[:m]*g
    if loop and m<len(x):buf[:len(x)-m]+=x[m:]*g
def stereo(d):return np.zeros((n(d),2),'f')
def space(x,tail=1.4,mix=.18,early=.024,loop=False,damp=4800):
    # Diffuse, decorrelated late energy and five discrete riverbank returns.
    y=np.zeros_like(x); t=tme(tail); mono=x.mean(axis=1)
    for c in range(2):
        ir=lp(hp(rng.normal(size=len(t)),145),damp)*exp(-t*6/tail)*atk(t,.064)
        ir[:n(early)]=0; ir=ir/np.linalg.norm(ir)
        for delay,g in ((1,.6),(1.6,.36),(2.4,.33),(3.7,.25),(6,.14)):
            j=n(early*delay*rand(.9,1.1))
            if j<len(ir):ir[j]+=g
        z=sg.fftconvolve(mono,ir.astype('f')); y[:,c]=z[:len(x)]
        if loop:y[:len(ir)-1,c]+=z[len(x):]
    return x+y*(mix*rms(x)/(rms(y)+1e-9))
def filterloop(x,fl,fh,L):
    # Include preceding material when filtering a continuous bed.
    if L:x=np.concatenate((x[-n(.55):],x))
    y=lp(hp(x,fl),fh)
    return y[n(.55):] if L else y
def save(key,x,level=-20,peak=-5,loop=False,lo=37,hi=13500,drive=1.14,short=False):
    x=filterloop(x,lo,hi,loop)
    if not loop:
        x[-n(.026):]*=end(tme(.026),.025)[:,None]
        x[:n(.0005)]*=atk(tme(.0005),.0005)[:,None]
    x=np.tanh(drive*norm(x))
    if len(x)>=n(.4) and not short:
        lu=M.integrated_loudness(x)
    else:lu=db(rms(x[:n(.1)]))
    x*=min(amp(level-lu),amp(peak)/abs(x).max())
    sf.write(OUT/(key+'.wav'),x,SR,subtype='PCM_16')
    print(key,len(x)/SR,round(db(abs(x).max()),1),round(db(rms(x)),1),flush=True)
    return x
def play(key):return sf.read(OUT/(key+'.wav'),dtype='float32')[0]
def drop(f=700,d=.15):
    t=tme(d); w=rand(.98,1.27)
    return glide(t,f*.94,f*w,.019)*exp(-t*rand(27,60))*atk(t,.001)*end(t,.012)
def splash(d,scale=1):
    t=tme(d)
    z=(air(t,290,1680)*.38+air(t,2020,7800)*.15)*env(t,0,0,.015,1,d*.24,.64,d*.58,.32,d,0)**2*(1+.34*wander(t,54))
    for i in range(int(d*95)+7):
        at=rand()**1.4*d
        add(z,at,drop(np.exp(rand(np.log(260),np.log(2800)))*scale,.09),rand(.05,.37)*(1-at/d))
    return z*end(t,.04)
def wood(f=550,d=.11):
    t=tme(d); z=ring(d,f,d*.15,(1,1.91,2.78,4.09),(1,.64,.29,.34))
    return z+air(t,380,5100)*exp(-t*145)*atk(t,.0006)*.46
def swish(d,lo,hi,apex=.32,pan=0,pitch=1):
    t=tme(d); a=t/d; u=np.interp(a,[0,apex,1],[0,1,0])
    shape=(.5-.5*cos(pi*u))**.76
    z=air(t,lo,hi)*.32+air(t,hi*.67,hi*1.8)*.12*shape
    z+=osc((lo*1.7+shape*lo*1.4)*pitch)*.157
    return z*shape*(1+.16*wander(t,63))

