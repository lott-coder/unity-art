"""STORM SIGNAL • original oscillators, physical mode banks, live noise, and harbor room."""
from pathlib import Path
import math,sys,random
import numpy as np
import soundfile as sf
import scipy.signal as sig
import pyloudnorm as pyln
from functools import lru_cache
B=Path(__file__).resolve().parent
V=B.parent/'验证'; OUT=Path(sys.argv[1])/'StormImpact'
S=48000; tau=2*np.pi
gen=np.random.default_rng(78291)
def db(x):return 20*np.log10(np.maximum(1e-9,x))
def rms(x):return np.sqrt(np.mean(x*x))
def gain(db):return 10**(db/20)
def tm(d):return np.arange(round(S*d))/S
def nrm(x):return x/(np.max(np.abs(x))+1.e-10)
def fade(t,a=.001,r=.008):
 return np.minimum(1,t/a)*np.minimum(1,(t[-1]-t)/r)
def hz(n):return 440*2**((n-69)/12)
def phi(f):return np.cumsum(f)*(tau/S)
def interp(t,*v):return np.interp(t,v[::2],v[1::2])
def filt(x,f,kind='low',n=2):return sig.sosfilt(sig.butter(n,f,kind,fs=S,output='sos'),x,axis=0)
def noise(t,l,h,o=2):
 y=filt(gen.normal(size=t.size),[l,h],'band',o)
 return y/rms(y)
def q(x,f,Q=1):
 return sig.lfilter(*sig.iirpeak(f,Q,fs=S),x,axis=0)
def room(x,L=.66,pr=.013,amount=.23,cut=6500,loop=False):
 def ir(j):
  z=np.random.default_rng(721+j);t=tm(L);d=np.maximum(0,t-pr)
  g=z.normal(size=len(t))*np.exp(-7*d/L)*(1-np.exp(-125*d))
  for a,v in [(.003,.48),(.012,.72),(.021,-.48),(.035,.37),(.044,.32)]:
   g[round((a+pr+z.random()*.002)*S)]+=v*np.sqrt(L*280)
  g=filt(filt(g,210,'high'),cut);return g/np.linalg.norm(g)
 y=x.copy()
 m=x if x.ndim==1 else x.mean(axis=1)
 for j in range(1 if x.ndim==1 else 2):
  w=sig.oaconvolve(m,ir(j))
  if loop:w[:len(w)-len(x)]+=w[len(x):]
  if x.ndim==1:y+=w[:len(x)]*amount
  else:y[:,j]+=w[:len(x)]*amount
 return y
def panadd(Y,x,at,level=1,p=0,loop=False):
 start=round(at*S); n=len(Y)
 if loop:start%=n
 elif start<0:x=x[-start:];start=0
 if start>=n:return
 def put(yy,xx):
  if Y.ndim==1 or x.ndim==2:yy+=xx*level
  else:
   yy[:,0]+=xx*(level*math.sqrt(1-p))
   yy[:,1]+=xx*(level*math.sqrt(1+p))
 m=min(len(x),n-start)
 put(Y[start:start+m],x[:m])
 if loop and m<len(x):put(Y[:len(x)-m],x[m:])
def wav(folder,name,x,peak=-7,lufs=None):
 d=OUT/folder;d.mkdir(exist_ok=True,parents=True)
 if lufs is not None:
  meter=pyln.Meter(S)
  for _ in range(2):
   x*=gain(lufs-meter.integrated_loudness(x))
   if db(np.max(abs(x)))>peak:x=gain(peak)*np.tanh(x/gain(peak))
 x=nrm(x)*gain(peak) if lufs is None else x
 if not np.isfinite(x).all() or np.max(abs(x))>=1:raise ValueError(name)
 sf.write(d/('SS_'+name+'.wav'),x,S,'PCM_16')
 return x
def modes(t,f,bank):
 g=np.zeros_like(t)
 for r,v,d in bank:
  if r*f<18000:g+=v*np.sin(tau*f*r*t+gen.uniform(-1,1))*np.exp(-t/d)
 return g
def drop(t,base,delta,decay,length):
 return np.sin(tau*(base*t+delta*decay*(1-np.exp(-t/decay))))*np.exp(-t/length)
def cym(t,bright=.5):
 g=gen.uniform(0,1)
 x=noise(t,2300+bright*2800,15200)
 xx=np.zeros_like(t)
 for f in gen.uniform(300,3900,7):
  xx+=np.sign(np.sin(tau*t*f))
 return x*.51+filt(xx,5300,'high')*.24+noise(t,7500,11800)*.26
def metal(t,f,scale=1):
 return modes(t,f,[(1,1,.128*scale),(1.47,.44,.077*scale),(2.426,.29,.063*scale),(3.119,.34,.093*scale),(4.89,.19,.052*scale),(5.15,.12,.071*scale),(7.88,.13,.025*scale)])
