import numpy as np,cv2,math,os
from PIL import Image,ImageDraw
from pathlib import Path
os.chdir(Path(__file__).resolve().parent.parent)
path=Path('Paint');path.mkdir(exist_ok=True)
np.random.seed(693)
rand=np.random.uniform
clip=lambda a:np.clip(a,0,1)
def S(a):
 a=clip(a);return a*a*(3-2*a)
def mix(a,b,x):return a+(b-a)*x
def noise(h,w,n,m=0):
 n=max(2,int(n));m=max(2,int(m or n*w/h))
 a=np.random.standard_normal((n,m)).astype('f')
 return cv2.remap(a,np.arange(w,dtype='f')[None,:].repeat(h,0)*(m/w),np.arange(h,dtype='f')[:,None].repeat(w,1)*(n/h),cv2.INTER_CUBIC,borderMode=cv2.BORDER_WRAP)
def pack(a):return np.clip(a,0,255).astype('uint8')
def save(name,a):Image.fromarray(pack(a)).save(path/(name+'.png'),compress_level=3)
def col(a):return np.array(a,'f')
def gray(a):return a[:,:,None]
def material(name,n,base,gloss,style):
 a=lambda n1,m=0: noise(n,n,n1,m)
 h,w=np.indices((n,n),dtype='f')/n
 low=a(4)+.5*a(10);mid=a(26)+.7*a(52);grain=a(n/6)+.62*a(n/2)+.4*a(n)
 pits=clip((-grain+mid*.23-1.72)*1.8)
 color=col(base)*gray(1+.103*low+.076*mid+.058*grain-.21*pits)
 elev=.8*low+.3*mid+.155*grain-.39*pits
 smooth=gloss-.036*mid-.035*low+.038*grain
 if style in ['paver','wall','plank']:
  dx,dy={'paver':(4,6),'wall':(4,9),'plank':(12,2)}[style]
  y=(h+.0012*mid+.0005*grain+.0013*low)*dy
  x=(w+.0013*a(6)+.0009*a(46)+.00045*grain)*dx+np.floor(y)%2*.5
  if style=='plank':x=w*dx;y=h*dy+(np.floor(x)%3)*.33
  if style!='plank':
   heights=rand(-.11,.11,(dy,dx)).astype('f')
   j=np.floor(y).astype('i')%dy
   x+=np.take([.06,.23,-.09],j%3)
   x+=heights[j,np.rint(x).astype('i')%dx]*clip(2-abs(x-np.rint(x))*5)
  i,j=np.floor(x).astype('i')%dx,np.floor(y).astype('i')%dy
  cell=rand(.82,1.2,(dy,dx)).astype('f')[j,i]
  u,v=abs(x-np.rint(x))/dx,abs(y-np.rint(y))/dy
  d=np.minimum(u,v)-.0006*abs(grain)-.00072*abs(mid)-.00095*clip(.007/(u+v+.0001))
  joint=S((d-.00015)/.004)
  rim=S((d-.001)/.002)*(1-S((d-.004)/.004))
  wet=S((.56-low*.68-mid*.23-cell*.55)*2)
  scratch=np.zeros_like(d)
  for k in range(64):
   q=np.random.randint(0,n,2);head=rand(0,6.28)
   for l in range(np.random.randint(4,19)):
    z=q+np.int32(n*rand(.002,.011)*np.array([math.sin(head),math.cos(head)]))
    for b in [-n,0,n]:
     for c in [-n,0,n]:cv2.line(scratch,tuple(q+[b,c]),tuple(z+[b,c]),rand(.38,1),np.random.randint(1,4),cv2.LINE_AA)
    q=z;head+=rand(-.79,.79)
  if style=='plank':
   fl=a(10,350)+.6*a(8,170);color*=gray(1+fl*.12);elev+=fl*.155
  color*=gray((.48+.52*joint)*cell+.14*rim-.09*wet-.38*scratch)
  color+=gray((1-joint)*.25*mid)*col([21,15,6])
  elev=elev*.69+joint*3.15+rim*.37+cell-.7*scratch
  smooth+=.125*wet*joint-.2*(1-joint)-.1*scratch
 if style in ['bronze','gilt','black']:
  ox=S((a(4)*.58+mid*.52+grain*.16+a(11,96)*.23+.28*low+.16)*1.26)
  if style=='bronze':color=mix(color,col([55,101,94])*gray(1+mid*.11+grain*.07),gray(ox))
  elif style=='gilt':color=mix(color,col([95,57,27])*gray(1+grain*.09),gray(ox*.74))
  else:color=mix(color,col([91,62,46])*gray(1+grain*.07),gray(ox*.44))
  elev=elev*.52+.45*ox;smooth-=.18*ox
 if style=='dress':
  thread=.017*np.sin((h+w)*6.283185*184)+.04*np.sin((h-w)*6.283185*150)
  color*=gray(1+thread*2.4+.09*a(14,147));elev=elev*.49+thread
 if style=='slate':
  vein=S((.074-abs(.78*low+.51*a(9)+.2*mid+.08*grain))*17)
  color+=gray(vein)*col([25,20,13]);elev=elev*.68-vein*.16
 if style=='waves':
  wave=a(100,19)*.53+a(32,9)+grain*.18;elev+=wave*1.66;color*=gray(.94+.1*wave)
 strength=.56 if style not in ['bronze','gilt','black'] else .33
 gx=(np.roll(elev,1,1)-np.roll(elev,-1,1))*strength
 gy=(np.roll(elev,-1,0)-np.roll(elev,1,0))*strength
 normal=np.stack([gx,gy,np.ones_like(gx)],2)
 normal/=np.linalg.norm(normal,axis=2,keepdims=True)
 save(name,np.dstack([color,clip(smooth)*255]));save(name+'_N',127.5+normal*127.5);print(name,flush=True)
def sky():
 h=1536;w=h*2;y,x=np.indices((h,w),dtype='f');lat=(.5-y/h)*np.pi;az=(x/w-.5)*np.pi*2
 n=sum(noise(h,w,3*2**i)*(.62**i) for i in range(9))
 vx=np.sin(az)*np.cos(lat);vy=np.sin(lat);vz=np.cos(az)*np.cos(lat)
 v=col([.245,.414,.881]);v/=np.linalg.norm(v)
 dist=np.sqrt((vx-v[0])**2+(vy-v[1])**2+(vz-v[2])**2)
 billow=n+.57*noise(h,w,13)+.27*noise(h,w,35)
 cloud=S((billow+.63)*.93)
 lining=clip(cv2.GaussianBlur(cloud,(0,0),12)-cloud)
 base=mix(col([175,176,178]),col([38,56,83]),gray(S((vy+.03)*1.7)))
 sky=mix(base,col([30,36,52])+gray(clip(.57-billow*.175))*col([69,76,95]),gray(cloud*.88))
 halo=np.exp(-dist*2.8)
 sky+=gray(halo*(1-.82*cloud))*col([222,153,79])
 sky+=gray(lining*(.25+2.25*halo))*col([181,157,112])
 ring=dist-.085
 sky+=gray((np.exp(-abs(ring)*26)*.98+np.exp(-abs(ring)*195)*1.4)*(1-.36*cloud))*col([255,171,78])
 sky=mix(sky,col([31,31,40])+gray(n)*6+gray(np.exp(-abs(ring)*236))*col([237,142,73]),gray(S(-ring*540)))
 sky=mix(col([118,133,152]),sky,gray(S((vy+.135)*5.6)))
 sky=mix(sky,col([28,40,52]),gray(S((-vy-.095)*4)))
 sky=mix(sky,col([57,66,81]),gray(S((vy-.77)*4.6)))
 save('Eclipse',sky)
if __name__=='__main__':
 for data in [('Floor',2048,[114,118,124],.46,'paver'),('Wall',1024,[96,95,99],.255,'wall'),('Pale',1024,[151,150,146],.29,'slate'),('Gold',512,[192,147,84],.57,'gilt'),('Bell',1024,[139,98,62],.53,'bronze'),('Iron',512,[68,69,76],.51,'black'),('Dock',1024,[101,78,67],.37,'plank'),('Red',512,[109,29,35],.19,'dress'),('Sea',1024,[43,56,69],.64,'waves')]:material(*data)
 sky()
