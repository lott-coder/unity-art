import numpy as np,pickle,json,sys,os,struct
from math import *
from scipy.spatial.transform import Rotation as Rot
from design import names
V=np.asarray
def sat(x):return min(1,max(0,x))
def blend(x):x=sat(x);return x*x*(3-2*x)
def span(x,a,b):return blend((x-a)/(b-a))
def pulse(x,a,b,c):return span(x,a,b)-span(x,b,c)
def qu(e):return Rot.from_euler('xyz',e,degrees=True)
def clips(i):
 seq=[('Idle',66,1),('Move', [18,19,18,24,42,26][i],1),('Hit',10,0),('Flinch',7,0)]
 if i<3:seq.append(('Dissolve',21,0))
 if i>=2:seq+= [('Break',14,0),('Exposed',45,1),('Wake',17,0)]
 if i>=3:seq+=[('Purify',45,0),('Free',66,1)]
 if i==5:seq.append(('Crack',22,0))
 for atk in [['Pounce'],['Ice'],['Charge'],['Charge','Shock'],['Ice1','Ice2','Ice3','Dive'],['Charge','Shock','Pounce1','Pounce2','FrostRing']][i]:
  seq+=[(atk+'_'+k,n,0) for k,n in zip(['Track','Lock','Strike','Recover'],[9 if atk in ('Pounce2','Ice2','Ice3') else 15,34 if atk=='Shock' else 50 if atk=='FrostRing' else 20 if atk.startswith('Pounce') and i==5 else 21 if atk in ('Ice2','Ice3') else 25 if i>=3 or atk=='Ice' else 22,7 if atk.startswith(('Pounce','Charge','Dive')) else 5,20 if i>=3 else 26])]
 return seq
def pose(i,B,L,c,t):
 bird=i in [1,4];deer=i==5;kite=i==4;dog=i==3
 p=t*tau;S=np.sin;C=np.cos;h=B['Body'][1][2]
 b=0;push=0;roll=0;pitch=0;turn=0;neck=0;head=0;tail=0;fold=0;flap=0;ear=0;squash=0;loft=0;rear=0;split=0;broken=0;hop=0;stride=0;walk=False;settle=0;flourish=0;vanish=1
 if c in ('Idle','Free'):
  b=.018*S(p) if not bird else (.058 if kite else .047)*S(p*2)
  neck=3.1*S(p-.3);head=(8 if c=='Free' else 4.1)*S(p);tail=9*S(p*2-.4);ear=11*pulse(t,.52,.57,.72)
  flap=(6 if kite else 23)*S(p*(2 if kite else 6)) if bird else 0;roll=2*S(p)
  if c=='Free':neck+=7;tail*=1.8;flourish=1
 elif c=='Move':
  walk=True;stride=t
  if bird:
   b=-.06*C(p*(2 if kite else 1));pitch=-7;neck=5;roll=3*S(p);flap=(11 if kite else 39)*S(p*(2 if kite else 1)-.51);fold=.29
  elif i==0:
   hop=sin(pi*sat((t-1/9)*9/7))**2;loft=.187*hop;pitch=11*S(p);squash=.126*C(p);ear=24*S(p-.5)
  else:b=-.03*cos(2*p-.88);pitch=2.1*S(2*p);neck=-pitch*.8;roll=2*sin(p-.3);tail=12*sin(p-.27)
 elif c in ['Hit','Dissolve']:
  q=pulse(t,0,.217,1);pitch=8*q;neck=13*q;push=-.095*q;b=.066*q;ear=49*q;flap=-16*q;roll=-5.5*q
  if c=='Dissolve':vanish=1-.999*span(t,.22,.99);loft=.48*span(t,.11,.96);roll+=31*t;fold=span(t,.12,.8)
 elif c in ('Break','Exposed','Wake','Purify'):
  broken={'Break':span(t,.05,.74),'Wake':1-span(t,.16,.88),'Exposed':1,'Purify':1-span(t,.08,.59)}[c]
  recoil=pulse(t,0,.15,.54) if c=='Break' else 0
  if c=='Purify':flourish=span(t,.27,.86);neck=13*pulse(t,.24,.6,.91)+7*flourish;tail=19*sin(t*tau*2)*flourish;head=13*sin(p)*flourish
  if c=='Wake':squash=.14*pulse(t,0,.21,1);neck=13*pulse(t,.22,.74,1)
  if c=='Exposed':b=.012*S(p);neck=1.65*S(p-.33)
  pitch=(-1 if i==2 else -5)*broken+7*recoil;roll=(2 if i==2 else 5)*broken-6*recoil;neck+=-23*broken+9*recoil;ear=55*broken;tail-=16*broken;flap=-14*broken;head+=11*broken;push=-.105*recoil
  b+=-([0,0,.102,.169,.257,.455][i])*broken+.07*recoil
  if c=='Purify' and kite:b+=.246*pulse(t,.42,.76,1);roll+=-10*sin(p);flap+=10*sin(p*2)
 elif c=='Crack':
  pitch=7*pulse(t,.02,.65,1);neck=-17*pulse(t,0,.29,.62)+17*pulse(t,.41,.63,.98);head=13*sin(3*p)*sin(pi*t)**2;ear=41*pulse(t,0,.48,1);rear=pulse(t,.21,.59,1)*.57
 elif '_' in c:
  a,phase=c.split('_')
  tr=phase=='Track';lk=phase=='Lock';strike=phase=='Strike';rec=phase=='Recover'
  wind=span(t,0,.85) if tr else (1 if lk else (1-span(t,0,.29)) if strike else 0)
  power=span(t,0,.28) if strike else (1-span(t,.12,.92) if rec else 0)
  if lk:
   spin=pulse(t,.09,.69,1)
   wind+=.069*spin
   if a=='Shock' or a.startswith('Ice'):
    wind=wind*(1-span(t,.817,1));power=span(t,.817,1)
   if a=='FrostRing':
    wind=wind*(1-span(t,.9,1));power=span(t,.9,1)
  elif strike and (a=='Shock' or a.startswith('Ice') or a=='FrostRing'):
   wind=0;power=1+.086*sin(pi*t)
  sweep=sin(pi*t)**2 if strike else 0
  settle=pulse(t,.51,.921,1.29) if strike else ((1-blend(t/.32))*pulse(1,.51,.921,1.29) if rec else 0)
  if a=='Charge':
   b=-.119*h*wind-.041*h*power;pitch=-6*wind-4*power;neck=(-20 if deer else -14)*wind-7*power;ear=36*wind+61*power;tail=18*wind-9*power
   push=h*(-.092*wind+.085*power);walk=strike;stride=t*(2 if not deer else 1)
  if a.startswith('Pounce'):
   second=a.endswith('2');b=-.107*h*wind-.082*h*settle;squash=(.063 if i==0 else .157)*wind-.117*sweep+.083*settle
   ear=84*wind+58*power;pitch=(-5*wind+16*sin(p)*sweep-6*power);neck=-9*wind+7*power;loft=(.53 if second else .389)*sweep;hop=sweep
   rear=(.37 if second else .16)*wind;push=-.079*wind+.068*power;tail=18*wind-22*power
   if deer:roll=(-1 if second else 1)*(4*wind+4*sweep)
   if i==0:ear=76*wind+52*power;pitch=7*wind-7*power+9*sin(p)*sweep
  if a=='Dive':
   b=.078*wind-.196*power;pitch=-12*wind-9*power;flap=-9*wind-12*power;fold=1.99*wind+.83*power;neck=-6*wind+8*power;tail=11*wind
  if a.startswith('Ice'):
   side=0 if a in ['Ice','Ice3'] else (-1 if a=='Ice1' else 1)
   flap=(21 if kite else 52)*wind-(15 if kite else 34)*power
   if tr:flap+=(9 if kite else 25)*sin(4*pi*t)*sin(pi*t)
   b=.168*wind-.06*power;neck=14*wind-23*power;pitch=4*wind-7*power;roll=side*8*(wind+power);head=-side*12*wind
  if a=='Shock':
   rear=wind;pitch=14*wind-5*power;neck=10*wind-17*power;b=h*(.146*wind-.118*power);tail=-16*wind+21*power;push=-.108*wind+.061*power
  if a=='FrostRing':
   b=.031*wind;pitch=4*wind;neck=19*wind+6*power;ear=-29*wind;head=19*sin(tau*t)*sin(pi*t) if tr else 0
   split=wind+power;tail=21*wind;head+=32*sin(p)*sin(pi*t)+21*sin(pi*t)**2 if lk else 0;rear=0;neck+=12*wind;push=.081*wind
 result={}
 def add(n,pos=(0,0,0),e=(0,0,0),scale=(1,1,1),q=None):
  if n not in B:return
  result[n]=np.r_[pos,(qu(e) if q is None else q).as_quat(),scale]
 if c=='Flinch':
  q=pulse(t,0,.24,1)
  add('Impact',(0,-.038*q,.019*q),(.89*q,-.92*q,0));return result
 add('Pivot',(0,0,loft),scale=[vanish]*3)
 bodyPos=V([0,push,b]);bodyRot=qu((pitch,roll,turn));scale=V([1+squash*.43,1+squash*.41,1-squash*.76])
 add('Body',bodyPos,q=bodyRot,scale=scale)
 add('Head',e=(neck,0,head));add('Tail',e=(tail,0,tail*.69))
 for s in (-1,1):
  k=str(s)
  add('Ear'+k,e=(ear*.83,11*s*split,s*7*broken))
  add('Paw'+k,e=(-ear*.6,-s*ear*.44,0))
  advance=0
  if i==0 and walk:
   w=(t+1/9)%1;advance=1.05*(1/9-w+blend((w-2/9)*9/7))
  add('Foot'+k,(0,advance-hop*.051,0),(hop*32,0,0))
  add('Wing'+k,e=(0,-s*flap,-s*fold*(25 if kite else 21)))
  add('Train'+k,e=(-5-pitch*.73-5*broken+(4*S(p-.29) if c in ['Idle','Free','Move'] else -flap*.35),-s*roll*.61,s*flourish*9))
  add('Streamer'+k,e=(-3-pitch*.39-4*broken+(5*S(p-.76) if c in ['Idle','Free','Move'] else -flap*.35),0,s*flourish*6))
 for n,pts in L.items():
  front=n.startswith('Front');sgn=-1 if n.endswith('L') else 1;f=1 if front else -1
  o,q,j,ank,toe=pts
  top=B['Body'][1]+bodyPos+bodyRot.apply((o-B['Body'][1])*scale)
  dy=0;up=0
  if walk:
   w=(stride+(.5 if sgn*f>0 else 0))%1;D=[0,0,1.05,1.96,0,2.12333][i]
   dy=D*(.25-w+(blend(2*w-1) if w>.5 else 0));up=h*.253*max(0,-sin(tau*w))**2
   if c!='Move':dy*=sin(pi*t)
  new=ank+V([sgn*(.109*broken+.074*split),dy+f*h*.261*hop+(.218*rear if front else 0)+f*.165*broken,up+(.43*h*rear if front else 0)+.109*hop])
  zshift=new-ank;td=top-o
  orig=[o,q,j,ank];dest=[top,q+td*.73+zshift*.27+V([0,-f*(broken*(.078 if i==2 else .15)+.082*hop),-.016*broken]),j+td*.19+zshift*.81+[0,f*(.048 if i==2 else .09)*broken,0],new]
  for m in range(3):
   v=orig[m+1]-orig[m];v2=dest[m+1]-dest[m];cross=np.cross(v,v2)
   r=Rot.from_rotvec(cross/max(1e-8,np.linalg.norm(cross))*atan2(np.linalg.norm(cross),v@v2))
   add(n+str(m),dest[m]-orig[m],q=r,scale=(1,1,np.linalg.norm(v2)/np.linalg.norm(v)))
  add(n+'3',zshift,(-13*rear if front else 0,0,sgn*11*broken))
 for n in B:
  if n not in result and n!='Impact' and not n.startswith('FX_'):add(n)
 return result
def go(i):
 P,B,L=pickle.load(open('源件/'+names[i]+'.meshdata','rb'))
 anim={}
 for c,frames,loop in clips(i):
  samples=[pose(i,B,L,c,t) for t in np.linspace(0,1,frames+1)]
  if c in ('Ice2_Track','Ice3_Track','Pounce2_Track'):
   prev=pose(i,B,L,{'Ice2_Track':'Ice1_Strike','Ice3_Track':'Ice2_Strike','Pounce2_Track':'Pounce1_Strike'}[c],1)
   for j in range(4):
    for n in samples[j]:
     samples[j][n]=prev[n]*(1-blend(j/4))+samples[j][n]*blend(j/4)
     samples[j][n][3:7]/=np.linalg.norm(samples[j][n][3:7])
  data={n:np.array([f[n] for f in samples],dtype='f') for n in samples[0]}
  for values in data.values():
   if loop:values[-1]=values[0]
  anim[c]=(frames,loop,data)
 with open('源件/'+names[i]+'.motion','wb') as file:pickle.dump(anim,file,protocol=4)
 print(names[i],len(anim))
if __name__=='__main__':
 for i in range(6):go(i)





