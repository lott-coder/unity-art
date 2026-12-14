from survey import *
from scipy.ndimage import gaussian_filter
from preview import temp
import random
rng=np.random.default_rng(4392)
def paint(i,side):
 r=Route(i);w=512 if side else 1024;h=1024 if side else 4096
 zlo,zhi=(54,85) if side else (r.lo,r.hi)
 def noise(a,b):
  p=Image.fromarray(rng.normal(size=(a,b)).astype('f'))
  return np.asarray(p.resize((w,h),Image.Resampling.BICUBIC))
 z=np.linspace(zhi,zlo,h,dtype='f')[:,None];s=np.linspace(-1,1,w,dtype='f')[None,:]
 x,d,y=np.array([(r.branch(v) if side else r.at(v)) for v in z[:,0]],'f').T[:,:,None]
 m=noise(h//96,14);k=noise(h//36,34);g=noise(h//13,74);dust=noise(h//4,311)
 large=m*.42+k*.23+g*.13+dust*.076
 off=s*d
 bend=.28*np.sin(z*1.09)+.36*np.sin(z*.381)
 u=abs(off-bend)
 infield=np.minimum.reduce([np.abs(z-v) for v in [34,89,143]]) if not side else z*0+100
 width=(1.24 if side else 1.97)+.31*np.sin(.64*z)+.1*np.sin(1.512*z)+np.exp(-(infield/7.71)**2)*d*.53
 def S(v):
  v=np.clip(v,0,1);return (v*v*(3-2*v))[...,None]
 def blend(a,b,t):
  if isinstance(b,str):b=np.array(list(bytes.fromhex(b)),dtype='f')
  return a+(b-a)*S(t)
 # lichen, packed earth, burned stone, melt and windward snow
 bed=['55696d','777461','455370'][i];moss=['617364','968450','677485'][i]
 base=blend(0,bed,np.ones_like(u))
 base=blend(base,moss,large*1.2+.3)
 base=blend(base,['a99d82','af8858','7c8994'][i],1.18-.43*(u-width)-large*.62)
 base=blend(base,['c5a581','c7a269','9ba5ad'][i],.61-(u-width)*.61-large*.86)
 base=blend(base,['b69b78','c59865','919dad'][i],(width-u-.66)*.8+large)
 # split ends of wheel ruts, low contrast
 for rut in [-.835,.856]:
  base=blend(base,['81685b','996542','797f87'][i],np.exp(-((off-bend*.32-rut+.093*large)/.143)**2)*(.231+.171*k))
 snow=S((abs(s)-.694)*3.2+large*.71+.33*np.cos(z*.52+np.sin(6*s))+(i==2)*.192-.21*np.exp(-(infield/7.)**2))[:,:,0]
 base=blend(base,'99bdc0',snow*1.6)
 base=blend(base,'d5e3e0',snow*1.42-.29+g*.089)
 if not side:
  for j,zc in enumerate((34,89,143)):
   xc,_,_=r.at(zc);a=np.arctan2(z-zc,off+x-xc);rad=np.hypot(off+x-xc,z-zc)
   R=7.81 if j<2 else 11.26
   if i==2:
    cut=(abs(np.sin(12*a))<.043)&(abs(rad-R)<.61)
    ridge=np.minimum.reduce([abs(rad-R),abs(rad-R+.43),abs(rad-3.14),abs(rad-1.89-.61*np.sin(a*5))])
    base=blend(base,'314361',(.081-ridge)*13*(.43+.24*g)+.38*cut)
    base=blend(base,'cdaf74',(.064-abs(rad-R+.31))*16*(.63+.19*k))
   if i==0:
    l=abs(rad-R+sin(j)*.39*np.cos(4*a)+.652*large)
    base=blend(base,'7796a0',(.68-l)*.89)
   if i==1 and j==2:
    grain=np.sin((off+x)*19.64)
    base=blend(base,'a87151',(R-rad)*.432+(grain*.062))
    base=blend(base,'77503b',((grain-.93)*11)*S((R+1-rad)*1.1)[:,:,0]*.74)
    base=blend(base,'6f4444',(.162-abs(rad-R+.15))*5)
    base=blend(base,'dab96d',(.088-abs(rad-R+.46))*8)
 flick=noise(h//6,124);fleck=noise(h//17,94)
 tint=.053*m+.041*k+.025*g+.026*flick+.018*dust+.037*noise(h,w)+.016*np.floor(fleck*1.57)
 pic=Image.fromarray(np.clip(base*(1+tint[...,None]),0,255).astype('uint8'))
 dr=ImageDraw.Draw(pic,'RGBA')
 for j in range(h*4):
  iy=random.randrange(h);ix=random.randrange(w);s1=random.uniform(1,6.7);c=random.choice([(241,219,162,36),(244,255,211,26),(49,40,55,37),(38,49,62,21)])
  dr.polygon([(ix-2*s1,iy),(ix,iy-s1*.48),(ix+s1,iy-.33*s1),(ix+2.1*s1,iy+.2*s1),(ix-s1,iy+.4*s1)],c)
 pic.save(temp/(names[i]+('Spur' if side else 'Path')+'.png'),compress_level=3)
if __name__=='__main__':
 random.seed(97)
 for i in range(3):
  for s in [0,1]:paint(i,s)
