import os,sys,json,math
import numpy as np
from numpy import array as A, sin,cos,pi,exp,linspace as L
from scipy.interpolate import CubicSpline,PchipInterpolator
from scipy.spatial.transform import Rotation
from PIL import Image
from pathlib import Path
out=Path(os.getenv('CC','.'))
def unit(x):return x/np.maximum(1e-8,np.linalg.norm(x,axis=-1,keepdims=True))
def cross(x,y):return np.cross(x,y)
X,Y,Z=np.eye(3)
def R(x=0,y=0,z=0):return Rotation.from_euler('xyz',[x,y,z],degrees=True).as_matrix()
def mix(a,b,t):return a+(b-a)*t
def ramp(x,a,b):
 t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def smooth(a,n=3):
 a=A(a,float);return CubicSpline(np.arange(len(a)),a,bc_type='natural')(L(0,len(a)-1,(len(a)-1)*n+1)) if len(a)>2 and n>1 else a
palette=dict(ink='15162d',black='202340',blue='243758',denim='334e72',sea='266681',trim='5b7b93',light='9cb7c1',milk='fff0d8',cream='e5cfb2',sand='c5a990',white='fffefe',ice='dafffc',peel='ff6021',red='b83923',gold='ffb653',teal='19b9b0',glow='6ffff4',dark='0b182e',skin='ffdfc9',shade='ea9987',lip='c46863',lip2='793340',cheek='f2a28e',nail='ffbab0',sclera='fff6f3',lash='22162b',brow='473047',hair='162542',silk='28416a',ray='587d9e',face='ffdecb',iris='38ada5',knee='ffd1b6',wave='22375e',lock='1c3052',canvas='fff0d8',rubber='29334d',sock='303857',coral='ff8471',shiny='a1fff2',deep='11766f')
def rgb(k):return np.array(list(bytes.fromhex(palette.get(k,k))),float)
def atlas():
 h=256;atlas=np.zeros((h*8,h*8,3));y,x=np.mgrid[0:h,0:h]/(h-1);x=np.clip((x-.05)/.9,0,1);y=np.clip((1-y-.05)/.9,0,1);u=2*x-1;v=2*y-1
 for i,k in enumerate(palette):
  c=np.zeros((*x.shape,3))+rgb(k)
  def tint(col,m):
   nonlocal c
   c=mix(c,rgb(col),np.clip(m,0,1)[...,None])
  if k=='face':
   xx=abs(u)*10;zz=y*24
   def spot(a,b,w,d):return exp(-((xx-a)/w)**2-((zz-b)/d)**2)
   tint('fff0de',.55*spot(0,8,6,6));tint('e97e77',.34*spot(5.1,7.15,2.99,1.54)+.48*spot(0,6.5,.95,.99));tint('bb646d',.44*spot(4,10.8,3.1,1.3));tint('be6062',.36*spot(0,4.1,1.8,.72));tint('d58d85',.26*ramp(zz,11,16)+.35*ramp(xx,6.8,9))
  if k=='knee':tint('fff0d6',.52);tint('dd7870',.42*exp(-(v/.16)**2)+.32*ramp(v,.33,.65));tint('c55b66',.17*abs(u)**3)
  if k in ('wave','lock'):
   tint('121835',.58*(abs(u)**1.8)+.45*ramp(y,.68,1));tint('386e90',.62*ramp(y,.71,1));tint('456495',.53*exp(-((y-.37)/.22)**2))
   c*=.987+.013*np.cos((u+.045*sin(8*v))*32)[:,:,None]
   tint('659bc1',.38*((abs(y-.39-.052*u-.013*sin(14*u))<.037*(1-u*u)) & (u<.70)&(abs(u-.17)>.05)))
  if k=='iris':
   uu,vv=u,v;u=u*2.25;v=v*2.25;r=(u*u+v*v)**.5;theta=np.arctan2(u,v)
   tint('83ffe3',ramp(v,.13,-.75));tint('fbe58f',ramp(v,-.60,-1)*.8)
   tint('165673',(.24+.18*np.cos(37*theta)+.08*np.sin(53*theta))*ramp(r,.48,.85))
   tint('183462',ramp(v,-.2,.59));tint('181934',ramp(r,.79,.96)+ramp(r,.51,.42))
   tint('0e1429',ramp(v,0,.73)*.8);tint('eaffff',.84*exp(-((u+.12)/.41)**2-((v+.62)/.065)**2))
   for a,b,d in [(-.32,.39,.205),(-.58,.13,.066),(.48,-.34,.099)]:tint('ffffff',ramp(((u-a)**2+(v-b)**2)**.5,d,d-.017))
   tint("sclera",ramp(r,.985,1.012));tint("d1bcca",ramp(v,.25,1.12)*.7*ramp(r,.91,1));u,v=uu,vv
  if k in ['canvas','denim','rubber','sock']:c*=(.985+.015*sin(x*260)*cos(y*211))[:,:,None]
  j=(i//8)*h;a=i%8*h;atlas[j:j+h,a:a+h]=c
 Image.fromarray(np.uint8(atlas)).save(out/'CC_Colors.png')
def tex(k,uv):
 i=list(palette).index(k);return ((A([i%8,7-i//8])+.05+.9*np.clip(uv,0,1))/8)
bones={};parts={};part='Head'
def bone(name,par,co,end=None):
 bones[name]=(par,A(co,float),A(co,float)+Z*2 if end is None else A(end,float));return name
def W(a,b,t):
 if t<.0001:return {a:1}
 if t>.9999:return {b:1}
 return {a:1-t,b:t}
def add(q,f,k,w,uv=None,rev=False):
 q=A(q).reshape(-1,3);co,ind,col,weights,mat=parts.setdefault(part,[[],[],[],[],[]])
 f=A(f,int)
 if rev:f=f[:,::-1]
 glow=k in ('glow','shiny');mat.extend([int(glow)]*len(f))
 ind.extend(f+len(co));co.extend(q)
 col.extend(tex(k,np.zeros((len(q),2))+.5 if uv is None else A(uv).reshape(-1,2)))
 if isinstance(w,str):weights.extend([{w:1.}]*len(q))
 elif isinstance(w,dict):weights.extend([w]*len(q))
 elif callable(w):weights.extend([w(*p) for p in q])
 else:weights.extend(w)
def grid(q,k,w,closed=True,cap=True,rev=False,uv=None):
 q=A(q);m,n=q.shape[:2];a=np.arange(n if closed else n-1)[None,:]+n*np.arange(m-1)[:,None];b=a+1 if not closed else a//n*n+(a+1)%n
 f=np.stack([a,b,b+n,a,b+n,a+n],-1).reshape(-1,3)
 if cap and closed:
  ends=[[0,i+1,i] for i in range(1,n-1)]+[[(m-1)*n,(m-1)*n+i,(m-1)*n+i+1] for i in range(1,n-1)]
  f=np.vstack([f,ends])
 if uv is None:uv=np.stack(np.meshgrid(L(0,1,n),L(0,1,m)),-1)
 add(q,f,k,w,uv,rev)
 return q
def loft(rows,k,w,n=32,sub=2,mod=None,powr=1):
 z,xx,yy,rx,ry=smooth(rows,sub).T[:,:,None];a=L(-pi,pi,n+1)[:-1][None,:];sx=np.sign(sin(a))*abs(sin(a))**powr;sy=-np.sign(cos(a))*abs(cos(a))**powr
 x=xx+rx*sx;y=yy+ry*sy;z=z+0*x
 if mod:x,y,z=mod(x,y,z,a)
 q=np.stack([x,y,z],-1);uv=None
 if k=='knee':uv=np.stack((.5+a/pi+0*z,(z-48)/80+.5),-1)
 return grid(q,k,w,uv=uv)
def tube(path,r,k,w,n=10,sub=2,ref=None,ell=1,loop=False,uv=False):
 p=A(path,float)
 if np.ndim(r)==0:r=[r]*len(p)
 pts=smooth(np.c_[p,r],sub);p=pts[:,:3];r=np.maximum(.001,pts[:,3:4])
 d=unit(np.gradient(p,axis=0))
 if ref is None:ref=np.eye(3)[np.abs(d).max(axis=0).argmin()]
 u=unit(cross(d,ref));v=cross(d,u)
 a=L(0,2*pi,n+1)[:-1][None,:,None]
 q=p[:,None,:]+r[:,:,None]*(u[:,None,:]*cos(a)+ell*v[:,None,:]*sin(a))
 return grid(q,k,w,cap=not loop,uv=np.stack([np.broadcast_to((cos(a[:,:,0])+1)/2,q.shape[:2]),np.broadcast_to(L(0,1,len(p))[:,None],q.shape[:2])],-1) if uv else None)
def ring(co,U,V,r,t,k,w,n=40,m=8,start=0,end=2*pi):
 a=L(start,end,n+1)[:,None];tube(A(co)+r*(cos(a)*U+sin(a)*V),t,k,w,m,1,unit(cross(U,V)),loop=(end-start>6.283))
def disk(co,u,v,r,d,k,w,n=36):
 a=L(0,2*pi,n+1)[:-1,None];p=(u*cos(a)+v*sin(a))*r
 grid([A(co)+p*b+unit(cross(u,v))*d*c for b,c in [(.92,-.5),(1,-.36),(1,.36),(.92,.5)]],k,w)
def patch(points,k,w,th=.13,norm=-Y):
 p=A(points);c=p.mean(0);grid([c+(p-c)*a+norm*th*b for a,b in [(.93,-1),(1,-.5),(1,.5),(.93,1)]],k,w,rev=cross(p[1]-p[0],p[2]-p[1])@norm<0)
def save(name):
 import pickle
 with open(out/(name+'.pkl'),'wb') as h:pickle.dump((bones,parts),h,protocol=4)
 print([(k,len(v[0]),len(v[1])) for k,v in parts.items()],len(bones))
def trunk(x,y,z):return W('Hips','Spine',ramp(z,93,108)) if z<109 else W('Spine','Chest',ramp(z,110,124))
def side(s):return '.L' if s>0 else '.R'
def roots():
 bone('Root',None,[0,0,0]);bone('Hips','Root',[0,0,90],[0,0,102]);bone('Spine','Hips',[0,0,102],[0,0,118]);bone('Chest','Spine',[0,0,118],[0,0,137]);bone('Neck','Chest',[0,0,137],[0,0,147]);bone('Head','Neck',[0,0,147],[0,0,166])
 for s in [1,-1]:
  a=side(s);hip=[8*s,0,90];knee=[10.8*s,-2.3,48];ank=[12*s,0,9]
  bone('Thigh'+a,'Hips',hip,knee);bone('Shin'+a,'Thigh'+a,knee,ank);bone('Foot'+a,'Shin'+a,ank,[12*s,-16,4])
  shoulder=[16*s,0,136];el=[28*s,.35,111];wr=[39*s,-3,88]
  bone('Clavicle'+a,'Chest',[4*s,0,136],shoulder);bone('Arm'+a,'Clavicle'+a,shoulder,el);bone('Fore'+a,'Arm'+a,el,wr);bone('Hand'+a,'Fore'+a,wr,[43*s,-4,80])
def body(detail=False):
 global part
 part='Tailor'
 loft([(89,0,0,14,10),(95,0,0,14,9.8),(104,0,0,11.8,8.4),(110,0,0,11.5,8.3),(116,0,-.4,12,9.3),(123,0,-1.4,14.7,11.3),(127,0,-1.4,15.2,11.3),(132,0,0,16,9.6),(136,0,.15,17,7.9),(139,0,0,11,6),(141,0,0,5,4)],'black',trunk,48,3)
 loft([(136,0,0,6.8,5),(139,0,0,5,4.8),(144,0,0,4.2,4.5),(149,0,-.6,4.38,5),(154,0,-1,5.64,6)],'skin',lambda x,y,z:W('Neck','Head',ramp(z,144,150)),36)
 loft([(85,0,.6,16,10.3),(90,0,.8,17,12),(96,0,.2,15.4,10.9),(101,0,0,13.3,9.75),(105,0,0,12.5,9.2)],'blue','Hips',48)
 loft([(99,0,0,14.28,10.45),(103.8,0,0,13.1,9.8)],'ink','Hips',48)
 for s in [1,-1]:
  a=side(s);part='Stride'
  def leg(x,y,z):return W('Shin'+a,'Thigh'+a,ramp(z,42,54))
  loft([(10,12*s,0,3.4,3.6),(19,12*s,.2,3.25,3.55),(27,11.9*s,.55,4.15,4.5),(34,11.8*s,.42,5.13,5.65),(39,11.5*s,-.4,4.98,5.5),(44,11*s,-1.6,4.54,4.7),(48,10.8*s,-2.5,4.92,5),(52,10.6*s,-2.2,4.97,5.4),(57,10*s,-1.7,5.9,6.4),(66,9.5*s,-1.3,7.45,8.3),(77,9*s,-.6,8.19,9.7),(85,8.5*s,0,8,9.7)],'knee',leg,28,3)
  loft([(76,9.25*s,-.4,9,10.9),(79,9.15*s,-.4,9,10.6),(86,8.53*s,.36,9.25,11.9),(92,8*s,.45,8.85,11.6),(97,7*s,0,7.49,10.2)],'blue',lambda x,y,z:W('Thigh'+a,'Hips',ramp(z,81,96)),36,2,powr=.81)
  foot='Foot'+a
  loft([(0,12*s,-5.5,5.86,12.3),(1,12*s,-5.5,6.12,12.55),(3.4,12*s,-5.5,6,12.4),(4,12*s,-5.5,5.87,12.3)],'rubber',foot,40,2,powr=.69)
  loft([(3.5,12*s,-5.5,5.86,12.2),(6,12*s,-5.55,5.85,12.1),(8,12*s,-5.4,5.44,11.85),(10,12*s,-3.5,5.1,9.66),(13,12*s,-.91,4.69,6.7),(16,12*s,0,4.84,5.6),(21,12*s,.2,5.34,5.75),(23,12*s,.3,5.15,5.5)],'canvas',foot,40,2,powr=.79)
  loft([(19,12*s,0,3.7,4.3),(27,11.95*s,.55,4.4,4.76),(28,11.95*s,.5,4.5,4.77)],'sock','Shin'+a)
  part='Tailor';el=A([28*s,.35,111]);dr=A([.433*s,0,-.901]);su=A([16*s,0,136])
  def armw(x,y,z):return W('Fore'+a,'Arm'+a,ramp(z,106,118))
  tube([su+dr*f for f in [-5,-3,0,6,11,15,19,22,24,27,29,31,33]],[1.2,5.4,6.75,6.64,6.22,6.6,6.93,6.24,6.93,6.4,6.1,6.1,6.45],'canvas',armw,24,2,Y)
  tube([el+dr*f for f in [1,1.4,5.6,6]],[6.23,6.82,6.77,6.32],'blue',armw,24,1,Y)
  wr=A([39*s,-3,88])
  tube([el,el+.29*(wr-el),el+.59*(wr-el),wr],[4.39,4.58,3.47,2.69],'skin',armw,24,3,Y)
  if not detail:tube([wr,wr+[3*s,-1,-6],wr+[6*s,-2,-13],wr+[6.5*s,-3,-16]],[2.63,3.35,2.48,.75],'blue','Hand'+a,16,3,Y)
  a0=np.deg2rad([14,18,19,22,20,19,21,34]);ang=a0[:,None]+L(0,1,41)[None,:]*(pi-a0[:,None])
  z,x,y,d=A([[106,16.9,11,.5],[109,17.16,11.5,.4],[115,16,11.9,.3],[122,16.8,13.6,-.6],[127,17.3,13.4,-.77],[133,17,10.4,0],[137,17.8,8.54,.1],[141,8,6,0]]).T[:,:,None]
  q=np.stack([s*x*sin(ang),d-y*cos(ang),z+1.1*sin(ang)-.88*cos(ang)],-1)
  hem=bone('Vent'+a,'Spine',[s*12,0,116],[s*15,0,106])
  def coat(x,y,z):return W('Spine',hem,ramp(z,115,104)*.75) if z<113 else trunk(x,y,z)
  grid(q,'canvas',coat,False,False,s<0)
  grid(q[:2]*[1.01,1.018,1],'peel',coat,False,False,s<0)
  tube(q[:,0],.36,'cream',coat,8,1,X)
  if detail:exec(open('tailor.py',encoding='utf-8-sig').read(),{**globals(),**locals()})
def base():
 global part
 part='Head';loft([(147.5,0,-6,1,2),(151,0,-2,6.8,7.3),(156,0,0,8.65,10.4),(162,0,0,9,10.3),(168,0,.8,7.4,8.5),(170,0,.8,3,4)],'face','Head')
 loft([(146,0,4,9.4,4),(151,0,4,11,7),(162,0,2,10.8,10.1),(167,0,1,8.8,9.1),(170,0,0,5,5),(171,0,0,1,2)],'wave','Head')
 tube([[-9,-4,159],[-5,-9,163],[2,-8,165],[9,-4,161]],[2,3.2,4,2.1],'wave','Head')
 part='Reel';disk([34,-11,99],X,Z,17,4,'milk','Fore.L');disk([34,-13,99],X,Z,15,.5,'blue','Fore.L')
if __name__=='__main__':
 atlas();roots()
 if 'block' in sys.argv:body();base();save('block')
 else:
  body(True)
  for fname in ['fashion','face','props','film']:
   if Path(fname+'.py').exists():exec(Path(fname+'.py').read_text('utf-8-sig'))
  # Flex the collar of each high-top with the shin while keeping the outsole planted.
  for nm in ('Tailor','Stride'):
   vs,fs,us,ws,ms=parts[nm]
   for j,(x,y,z) in enumerate(vs):
    if z>30 or z<8.3:continue
    a=side(x)
    if set(ws[j]).intersection({'Foot'+a,'Shin'+a}):
     ws[j]=W('Foot'+a,'Shin'+a,ramp(z,8.3,22.4))
  save('studio')
