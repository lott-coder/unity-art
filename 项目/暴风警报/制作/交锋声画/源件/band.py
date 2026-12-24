"""Tone generators and kit. No sound font or samples used."""
from waves import *
def drive(x):
 x=filt(x,74,'high');x=x+.44*q(x,720,1.3)
 x=np.tanh(3.5*x+.14)
 x=np.tanh(1.6*filt(x,110,'high'))
 x=filt(x+q(x,195,1.3)*.61+q(x,1490,1)*.66-.39*q(x,3900,1),4900,n=3)
 return filt(x,93,'high')
def string(t,f,off=0,n=10):
 # displaced steel string with short pick transient, inharmonic upper modes
 timbre=gen.uniform(.137,.275);u=tau*f*t
 z=np.zeros_like(t)
 for j in range(1,n+1):
  if j*f>10700:break
  p=(u+off)*j*(1+.000027*j*j)+.06*j*gen.uniform(-1,1)
  z+=np.sin(p)*(np.sin(j*np.pi*timbre)*np.cos(j*.241)/j**1.18)*np.exp(-t*(.7+j*.53))
 return z
@lru_cache(maxsize=512)
def voice(v,n,d,variant):
 f=hz(n);t=tm(d+.04);a=gen.uniform(.05,.9)
 if v in ('left','right','muteL','muteR'):
  palm=v.startswith('mute')
  f*=1+(.0035 if v in ('left','muteL') else -.004)
  g=tau*f*(.0034*(1-np.exp(-t*19))+.00037*np.sin(t*19+a))
  x=string(t,f,g,18)
  if not palm:
   x+=string(t,1.498*f,g*1.5-.86,12)*.82+string(t,2.002*f,g*2-.57,10)*.45
  else:x+=string(t,f*1.5,g*1.5-.4,8)*.36
  x+=noise(t,680,5750)*.21*np.exp(-t*157)
  x=drive(x*np.exp(-t*(19 if palm else .61)))
  if palm:x=(x*.7+.64*q(x,145,1.7))*np.exp(-t*8)
  x=filt(x,3600 if palm else 5130)*fade(t,.0015,.04)
 elif v=='bass':
  off=tau*f*.0013*(1-np.exp(-t*38));p=tau*t*f+off
  x=string(t,f,off,14)*2+noise(t,1400,3200)*np.exp(-t*135)*.22
  x=np.sin(p)*.89+np.tanh(x*2)*.41+q(x,1020)*.21
  x=filt(x,2560)*np.exp(-t*.93)*fade(t,.002,.039)
 elif v=='lead' or v=='harmony':
  # bent and doubled electric lead
  f*=.5
  g=interp(t,0,-.042 if variant==1 else -.015,.018,.004,.086,0)
  if variant==2 and d>.34:g+=interp(t,0,-.105,.03,-.021,.048,.01,.083,0)
  f*=1.002 if v=='harmony' else 1
  g+=np.sin(tau*t*(5.4+a)+a)*.012*interp(t,0,0,.067,0,.22,1)
  g-=np.maximum(0,(t-d)*2.33)
  p=phi(f*(1+g))
  y=string(t,f,p-tau*f*t,14)+.27*np.sin(p+.53*np.sin(p*2))
  x=drive(1.45*y+noise(t,550,6600)*.145*np.exp(-t*86))
  x+=drive(np.sin(p*2+.46*np.sin(p*4))+.24*np.sin(p))* .39
  x=filt(x+q(x,1350+560*a,1.8)*.76+q(x,2960,2)*.57,4580)
  x*=fade(t,.004,.048)*np.exp(-t*.56)
 elif v in ('reed','horn','air'):
  # cross-blown upper melody and two detuned harbor reeds
  low=v=='horn';swell=v=='air'
  p=phi(f*(1+.0054*np.sin(tau*t*(4.9+a)+a)*np.minimum(1,t*4)-.024*np.exp(-t*39)))
  x=np.zeros_like(t)
  for k in range(-3,4):
   u=p*(1+k*.0027)+k*1.55*a
   x+=np.sin(u+.36*np.sin(u))+.28*np.sin(2*u-.3)+.17*np.sin(3*u+.4)+np.sin(4*u)*.07
  x=x*.24+np.sin(p)*.6
  x+=noise(t,840 if not low else 150,3800)*(.09 if not swell else .04)
  x=filt(x,(860 if low else 1450 if swell else 3260))
  x*=fade(t,min(.23 if swell else .066 if low else .023,d*.39),min(.33 if swell else .17 if low else .081,d*.31))
  x*=1+.075*np.sin(t*32+a)
 else:
  # electric piano / tide bells / plucked wire
  pick=v=='wire'; soft=v=='keys'
  p=tau*t*f
  if pick:
   x=string(t,f,0,14)+string(t,f*1.004,.45,11)*.68
   x+=noise(t,1800,5800)*np.exp(-t*181)*.071
   x=np.tanh(x*1.52)*np.exp(-t*3.2)
  else:
   x=np.sin(p+np.sin(p*(2 if soft else 3.007))*(.94 if soft else 1.64)*np.exp(-t*8))
   x+=np.sin(p*1.003+.31*np.sin(2*p))* .52+np.sin(p*2)*.23
   if not soft:x+=metal(t,f*2.014,1)*.18
   x*=np.exp(-t*(2.4 if soft else 3.33))
  x*=fade(t,.001 if pick else .004,.061)
 return nrm(x).astype('float32')
@lru_cache(maxsize=64)
def drum(v,j):
 t=tm({'crash':2.61,'ride':1.21,'open':.49,'kick':.41,'snare':.58,'hat':.148}.get(v,.77))
 if v=='kick':
  x=drop(t,50,146,.022,.101)+.37*drop(t,84,219,.009,.049)
  x+=.276*noise(t,980,5950)*np.exp(-t/.005)+.124*noise(t,280,2440)*np.exp(-t/.027)
  x=np.tanh(x*1.6)
 elif v=='snare':
  x=drop(t,180+j*1.8,132,.016,.069)+.41*drop(t,337,128,.009,.05)
  x+=modes(t,214+j*2,[(1,.6,.054),(1.72,.42,.062),(2.351,.34,.038),(4.37,.22,.024)])
  x+=noise(t,1160,9200)*.57*np.exp(-t*18.6)+noise(t,490,1750)*.43*np.exp(-t*22)
  x=np.tanh(1.41*x)*np.exp(-t*2)
 elif v=='rim':
  x=modes(t,617,[(1,1,.016),(1.49,.55,.02),(2.16,.4,.009)])+.31*noise(t,2100,5900)*np.exp(-t*43)
 elif v.startswith('tom'):
  f=[165,128,91][int(v[-1])]
  x=drop(t,f,78,.019,.119)+.5*drop(t,1.47*f,72,.014,.089)
  x+=noise(t,170,2500)*.29*np.exp(-t/.029)
  x=np.tanh(x*1.52)
 elif v=='rail':
  x=metal(t,446+j*5,.93)+.62*noise(t,1200,5200)*np.exp(-t*74)
 else:
  n={'crash':2.6,'ride':5,'open':9.4,'hat':34}[v]
  x=(cym(t,.32 if v=='crash' else .74)+.52*cym(t,.49))*np.exp(-t*n)
  if v=='ride':x+=metal(t,1211,1.27)*.64
  if v=='crash':x+=noise(t,776,6700)*np.exp(-t*3.17)*.49
  x+=noise(t,6400,14000)*np.exp(-t*140)*.63
  x=np.tanh(x*.68)
 return nrm(x*fade(t,.00063,.016)).astype('float32')
