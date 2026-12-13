"""逆晓列车 | Audio / offline production tools. 48 kHz. Seeded synthesis, no media input."""
from pathlib import Path
import numpy as np
from scipy import signal as sg
from scipy.io import wavfile
import pyloudnorm as pyln

ROOT=Path(__file__).resolve().parents[1]
PRINT=ROOT/'Print'
SR=48000
BPM=160
BEAT=60/BPM
BAR=4*BEAT
TAU=2*np.pi
sin=np.sin
exp=np.exp
R=np.random.default_rng(51211)
def frames(sec): return int(round(sec*SR))
def clock(sec): return np.arange(frames(sec))/SR
def phase(freq): return TAU/SR*np.cumsum(freq)
def hz(midi): return 440.*2**((midi-69)/12)
def db(x): return 20*np.log10(np.maximum(1e-10,x))
def peak(x): return np.max(np.abs(x))
def rms(x): return np.sqrt(np.mean(x**2))
def unity(x): return x/max(peak(x),1e-8)
def tone(x,f,kind='lowpass',order=2):
    return sg.sosfilt(sg.butter(order,f,btype=kind,fs=SR,output='sos'),x,axis=0)
def band(x,lo,hi,order=2): return tone(x,[lo,hi],'bandpass',order)
def noise(t,lo=60,hi=15000,order=2):
    x=band(R.standard_normal(len(t)),lo,hi,order)
    return x/(rms(x)+1e-12)
def fade(t,a=0.002,b=0.01):
    return np.sin(np.minimum(1,t/a)*np.pi/2)**2*np.sin(np.minimum(1,(t[-1]-t)/b)*np.pi/2)**2
def overlay(dst,x,start=0,g=1,pan=0):
    i=frames(start)
    j=max(i,0)
    y=x[max(-i,0):min(len(x),len(dst)-i)]
    if len(y)==0 or i>=len(dst): return
    if dst.ndim==2 and y.ndim==1:
        dst[j:j+len(y),0]+=y*(g*np.sqrt(1-pan))
        dst[j:j+len(y),1]+=y*(g*np.sqrt(1+pan))
    else: dst[j:j+len(y)]+=g*y
def fold(x,n):
    out=x[:n].copy()
    for i in range(n,len(x),n):
        z=x[i:i+n]
        out[:len(z)]+=z
    return out
def space(x,amount=.18,sec=.55,predelay=.019,seed=789):
    """Synthetic early reflections and diffuse late tail."""
    rng=np.random.default_rng(seed)
    t=clock(sec)
    ir=band(rng.normal(0,1,len(t)),230,6600)
    ir*=exp(-6*t/sec)*fade(t,.018,.03)
    ir*=.64/np.linalg.norm(ir)
    for s,a in zip([.0002,.0091,.0217,.0472,.0641],[.7,-.29,.25,.17,-.13]):
        ir[frames(s)]+=a
    wet=sg.oaconvolve(x,ir)[:len(x)]
    out=x.copy()
    overlay(out,wet,predelay,amount)
    return out
def clang(sec,f,partials,dec=.15,attack=.00055,drift=0):
    t=clock(sec)
    y=np.zeros_like(t)
    for i,(ratio,gain,life) in enumerate(partials):
        if f*ratio>17700: continue
        p=TAU*f*ratio*(t+drift*.022*(1-exp(-t/.022)))
        y+=gain*sin(p+i*1.31)*exp(-t/(dec*life))
    return y*fade(t,attack,min(.035,sec/5))
BELL=[(1,1,1),(1.004,.26,.84),(2.006,.43,.59),(2.98,.13,.35),(4.079,.17,.21),(5.47,.16,.13),(7.73,.075,.08),(10.8,.034,.065)]
STEEL=[(1,.47,.94),(1.409,.84,1.1),(1.91,.61,.66),(2.61,.92,.52),(3.071,.56,.31),(4.01,.44,.34),(5.32,.37,.41),(7.51,.27,.29),(10.31,.21,.21)]
def chime(midi,dec=.43,d=.95):
    f=hz(midi)
    t=clock(d)
    y=clang(d,f,BELL,dec,.0012,.009)
    y+=.16*noise(t,1330,8600)*exp(-t/.009)*fade(t,.0005,.013)
    return y
def clack(f=410):
    t=clock(.176)
    return (.43*clang(.176,f,STEEL,.021,.00031,.035)
     +.36*noise(t,900,5750)*exp(-t/.012)*fade(t,.0004,.04)
     +sin(TAU*(.35*f*t+1.4*(1-exp(-t/.008))))*exp(-t/.031)*fade(t,.0004,.03))
def press(y,threshold=.61):
    a=np.abs(y)
    return np.sign(y)*(np.minimum(threshold,a)+(1-threshold)*np.tanh(np.maximum(a-threshold,0)/(1-threshold)))
def lufs(x): return pyln.Meter(SR).integrated_loudness(x)
def save(name,y):
    path=PRINT/(name+'.wav')
    path.parent.mkdir(exist_ok=True,parents=True)
    assert np.all(np.isfinite(y)) and .03<peak(y)<.999,name
    wavfile.write(path,SR,np.rint(32767*y).astype('<i2'))
    print(f'{name:38} {len(y)/SR:7.4f} s   {db(peak(y)):5.1f} dBFS   {db(rms(y)):5.1f} rms')

