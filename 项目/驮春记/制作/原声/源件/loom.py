"""《驮春记》音色工坊。1 second = 48000 frames. Standalone offline sources only."""
from pathlib import Path
import numpy as np, soundfile as sf, scipy.signal as sp, pyloudnorm as pyln, zlib
R=48000
P=Path(__file__).resolve().parents[1]
OUT=P/'母版'
TAU=np.pi*2
def seed(key):
    global rng
    rng=np.random.default_rng(zlib.crc32(key.encode()))
def u(a=0,b=1): return rng.uniform(a,b)
def idx(s):return round(s*R)
def time(s):return np.arange(idx(s),dtype=np.float32)/R
def hz(n):return 440*2**((n-69)/12)
def ramp(t,a,b):
    y=np.clip((t-a)/(b-a),0.,1.)
    return y*y*(3-2*y)
def env(t,a,r):return ramp(t,0,a)*ramp(t,t[-1],t[-1]-r)
def wave(f,t,p=0):return np.sin((TAU*f)*t+p)
def phi(freq):return (TAU/R*np.cumsum(freq,dtype='f8')).astype('f')
def db(v):return 10**(v/20)
def norm(x):return x/max(.000001,np.max(np.abs(x)))
def noise(t,lo,hi,order=2):
    f=[lo,hi] if lo else hi
    x=sp.sosfilt(sp.butter(order,f,'bandpass' if lo else 'lowpass',fs=R,output='sos'),rng.standard_normal(len(t),dtype='f')).astype('f')
    return x/(np.std(x)+.0000001)
def drift(t,rate):
    n=max(3,round(t[-1]*rate)+2)
    points=rng.normal(0,1,n)
    return np.interp(t,np.linspace(0,t[-1],n),points).astype('f')
def texture(t,lo,hi,d=.08,a=.002):
    return noise(t,lo,hi)*np.exp(-t/d)*env(t,a,.012)
def rise(t,f,g,loud=1):
    return loud*np.sin(phi(f*(g/f)**(t/t[-1])))
def wood(t,f,d,metal=0): # bamboo tube to porcelain
    ratios=[1,1.49+metal*.54,2.66+metal*.36,3.97+metal*1.42,5.47+metal*1.67]
    x=sum(wave(f*r,t,u(-.5,.5))*a*np.exp(-t*(1+i*.45)/d) for i,(r,a) in enumerate(zip(ratios,[1,.52,.31,.205,.105])) if f*r<17000)
    return (x+.22*texture(t,1500,7100,.006))*env(t,.0008,.022)
def drum(t,f,tail,skin=1):
    p=phi(f*(1+.85*np.exp(-t/.013)+.16*np.exp(-t/.09)))
    y=np.sin(p)+.46*np.sin(1.53*p+.14)+.26*np.sin(2.21*p)*np.exp(-t/.05)
    y=y*np.exp(-t/tail)+skin*(.36*texture(t,180,920,.045)+.28*texture(t,1200,5100,.009))
    return y*env(t,.001,.023)
def pluck(t,f,d,k,hard): # struck / fingered partials and bridge
    q={'qin':.224,'silk':.148,'harp':.285,'bass':.31,'felt':.135,'dulc':.108}[k]*u(.90,1.1)
    stiff={'qin':.00022,'silk':.00009,'harp':.000025,'bass':.00015,'felt':.00036,'dulc':.00018}[k]
    dark=k in ('bass','felt','harp')
    p=phi(f*(1+.004*np.exp(-t/.03)+(.0014*np.sin(31*t) if k=='qin' else 0)))
    v=0
    for h in range(1, min(15,int(15800/f))):
        partial=f*h
        body=sum(g*np.exp(-((partial/c-1)*3.8)**2) for c,g in [(192,.43),(424,.32),(960,.29),(1460,.33)])
        a=(.86+body)*np.sin(q*np.pi*h)/h**(1.47 if dark else 1.21)
        if h>1:a*=hard
        r=h*np.sqrt(1+stiff*(h*h-1))
        z=np.sin(r*p+.14*h)
        if h<5 and k in ('silk','felt','dulc'):
            z=z+.62*np.sin(r*p*(1.0018 if k!='dulc' else 1.0033))
        v=v+z*a*np.exp(-t*(.92+h*(.37 if dark else .23))/d)
    v+=.085*hard*texture(t,1320,6150,.009)+.064*texture(t,300,1670,.023)
    return v*env(t,.0035 if dark else .0014,.052)
def voice(k,n,s,accent=1):
    f=hz(n)*u(.9987,1.0013)
    if k in ('bow','alto','choir','reed','flute'):
        pad=k in ('bow','choir')
        t=time(s+(.34 if pad else .115))
        out=0
        for j in range(4 if pad else (2 if k=='alto' else 1)):
            vib=(.0024 if pad else .005)*np.sin(u(27.8,34.2)*t+u(0,6))*ramp(t,.07,.38)
            bend=-u(.012,.034)*np.exp(-t/.024) if not pad else 0
            th=phi(f*(1+bend+vib+drift(t,5)*.00145+(u(-.004,.004) if pad else 0)))
            if k=='flute':
                v=np.sin(th)+.28*np.sin(2*th+.38)+.17*np.sin(3*th+.85)+.034*np.sin(4*th)
                air=noise(t,f*.9,3*f,2)*.069+noise(t,2600,7900)*.018
                v+=air*(.65+2.8*np.exp(-t/.062))
            elif k=='reed':
                v=np.sin(th)+.13*np.sin(2*th)+.41*np.sin(3*th)+.12*np.sin(5*th)+.034*noise(t,700,3100)
            else:
                v=0
                for h in range(1,min(14,int(15000/f))):
                    g=(1+np.exp(-((h*f-510)/145)**2)*1.3+np.exp(-((h*f-1220)/230)**2)*.75)
                    if k=='choir':g*=np.exp(-h*.41)+np.exp(-((h*f-800)/158)**2)*.55
                    v+=g*np.sin(th*h+u(-.46,.46))/h**(1.35 if k=='bow' else 1.12)
                v+=.029*noise(t,1100,4700)
            v*=1+.05*drift(t,7)+.13*np.sin(t*u(2.5,4)+u(0,6))
            out+=v*env(t,min(s*.52,u(.21,.45) if pad else u(.029,.064)),.41 if pad else .14)
        return norm(out)
    if k in ('bass','harp','qin','silk','felt','dulc'):
        d={'bass':.49,'harp':.68,'qin':.57,'silk':.38,'felt':.83,'dulc':.56}[k]
        t=time(min(d*6,s+(.25 if k=='bass' else .76)))
        return norm(pluck(t,f,d,k,accent))
    if k in ('bamboo','bell','glass'):
        t=time(s+(.42 if k=='bamboo' else 1.48))
        if k=='bamboo': return norm(wood(t,f,.123))
        return norm(wood(t,f,.68,.86 if k=='glass' else .52)+wave(2.009*f,t)*np.exp(-t/.64)*env(t,.01,.12)*.35)
    if k in ('skin','deep','rim'):return norm(drum(time(.56 if k!='deep' else .96),f,.22 if k=='deep' else .102,.7 if k=='deep' else 1.65))
    if k=='stick':return norm(wood(time(.146),f,.032))
    if k=='husk':
        t=time(.135)
        return norm(noise(t,4900,10600)*env(t,.024,.093)*(.75+.24*drift(t,143)))
    raise ValueError(k)
def place(buf,y,sec,level=1,pan=0,loop=False):
    a=idx(sec)
    if y.ndim==1:
        y=y[:,None]*np.array([(1-pan)**.5,(1+pan)**.5],dtype='f')
    if loop:a%=len(buf)
    elif a<0:y=y[-a:]; a=0
    if a>=len(buf):return
    j=min(len(y),len(buf)-a)
    buf[a:a+j]+=y[:j]*level
    while loop and j<len(y):
        m=min(len(buf),len(y)-j)
        buf[:m]+=y[j:j+m]*level
        j+=m
def room(x,wet,rt,loop):
    if not wet:return x
    for i in range(2):
        t=time(rt)
        ir=noise(t,125,5300)*np.exp(-6.74*t/rt)*ramp(t,.018,.08)*env(t,.002,.04)
        ir/=np.linalg.norm(ir)
        for ms in [.022,.039,.062,.104,.179,.229]:
            ir[idx(ms*u(.86,1.2))]+=u(.18,.49)
        y=sp.oaconvolve(x[:,i],ir)
        if loop:y[:len(y)-len(x)]+=y[len(x):]
        x[:,i]+=y[:len(x)]*wet
    return x
def master(x,lu,peak,loop=False):
    # High pass with periodic history. Short previews use a separate gain.
    sos=sp.butter(2,31,'highpass',fs=R,output='sos')
    for i in range(2):
        y=x[:,i]
        hist=y[-9600:] if loop else np.zeros(9600,'f')
        x[:,i]=sp.sosfilt(sos,np.r_[hist,y])[9600:]
    if not loop:
        x[:15]*=np.linspace(0,1,15)[:,None]
        k=min(idx(.016),len(x)//6)
        x[-k:]*=np.linspace(1,0,k)[:,None]
    if lu is not None:
        strength=pyln.Meter(R).integrated_loudness(x)
        x*=db(lu-strength)
    else:x*=db(peak)/np.max(np.abs(x))
    a=db(peak)
    if np.max(np.abs(x))>a:
        # smooth knee with no look-ahead across the loop boundary
        v=np.maximum(0,np.abs(x)/a-.69)
        x[:]=np.sign(x)*(np.minimum(np.abs(x),.69*a)+.31*a*np.tanh(v/.31))
    return x
class Tape:
    def __init__(self,key,s,loop=False):
        seed(key)
        self.key=key
        self.x=np.zeros((idx(s),2),'f')
        self.loop=loop
    def put(self,*args):place(self.x,*args,loop=self.loop)
    def print(self,peak=-4,lu=None,wet=.124,rt=1.22):
        path=OUT/(self.key+'.wav')
        path.parent.mkdir(parents=True,exist_ok=True)
        x=master(room(self.x,wet,rt,self.loop),lu,peak,self.loop)
        sf.write(path,x,R,'PCM_16')
        print(self.key,len(x)/R,flush=True)
seed('apricot')

