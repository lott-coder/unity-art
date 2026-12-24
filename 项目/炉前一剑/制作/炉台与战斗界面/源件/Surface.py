"""Custom maps for the suspended forge. Offline output only. Unit scale in metres."""
from pathlib import Path
import numpy as np,random as rr,math as m,sys
from PIL import Image,ImageDraw,ImageFilter
dest=Path(sys.argv[1]);rng=np.random.default_rng(115);rr.seed(80)
def rgb(a):return np.uint8(np.clip(a,0,255))
def write(A,n):Image.fromarray(rgb(A)).save(dest/(n+'.png'))
def grain(w,h,x,y=None,cyc=False):
 y=y or x
 a=rng.normal(0,1,(y,x)).astype('float32')
 if cyc:a=np.concatenate([a[:,-2:],a,a[:,:2]],axis=1)
 pad=int(w*2/x) if cyc else 0
 b=Image.fromarray(a).resize((w+pad*2,h),Image.Resampling.BICUBIC)
 return np.asarray(b)[:,pad:pad+w]
def sky():
 w,h=4096,1024
 xx=np.arange(w,dtype='float32')[None,:]/w; alt=45-np.arange(h,dtype='float32')[:,None]/h*69
 angle=xx*2*m.pi-m.pi; shift=angle+.82; az=np.minimum(abs(shift),m.tau-abs(shift)); sun=np.exp(-(az/.73)**2)
 # upper atmosphere
 q=grain(w,h,32,52,True)+.7*grain(w,h,82,220,True)+.33*grain(w,h,175,400,True)+.2*grain(w,h,313,850,True)
 A=np.zeros((h,w,3),dtype='float32')
 H=[-25,0,5,12,22,35,45]
 for j,t in enumerate([[69,160,174,129,77,49,41],[87,139,146,122,91,62,51],[112,156,159,148,129,101,88]]):
  A[:,:,j]=np.interp(alt,H,t)+sun*[79,42,5][j]*np.exp(-((alt-5)/12)**2)
 A+=np.maximum(0,q-.5)[:,:,None]*np.array([7,4,1])
 cloud=np.clip((q+.25*grain(w,h,15,13,True)-.3)*.7,0,1)*np.exp(-((alt-17)/14)**2)
 A-=cloud[:,:,None]*np.array([30,21,16])
 si=np.sqrt((65*az)**2+(alt-8.8)**2)
 A+=np.exp(-(si/6)**2)[:,:,None]*np.array([41,28,8])
 A+=np.clip((1.6-si)*18,0,1)[:,:,None]*np.array([32,55,57])
 for i in range(4):
  rand=lambda n:grain(w,1,n,1,True)
  ridge=np.zeros((1,w),dtype='float32')
  for k in range(16+i*3):
   a=rr.uniform(-m.pi,m.pi);ds=np.minimum(abs(angle-a),m.tau-abs(angle-a))
   ridge=np.maximum(ridge,rr.uniform(5,21)*np.maximum(0,1-(ds/rr.uniform(.14,.55))**1.25)**.7)
  peak=ridg=(ridge*.68+rand(32)*1.55+rand(70)*.85+rand(157)*.46+rand(530)*.26+rand(1450)*.15-(2.9*i)-sun*5.2)
  fog=np.exp(-np.maximum(0,peak-alt)/7); haze=np.exp(-((alt+1.4*i-q*.44)/3.3)**2)
  flank=np.clip(np.gradient(peak,axis=1)*1.5,-1,1)
  for j in range(3):
   base=[[116,108,131],[85,88,114],[62,72,93],[39,53,72]][i][j]
   val=base+sun*[56,25,9][j]*(1-i*.17)+(1-fog)*15+flank*fog*3+q*2.1+haze*(21-i*2)
   A[:,:,j]=np.where(alt<peak,val,A[:,:,j])
 A+=rng.normal(0,.68,(h,w,1));write(A,'Evenfall')
def floor():
 w=h=2048;mid=w/2.; s=mid/8.26
 z,x=np.mgrid[-mid:mid,-mid:mid].astype('float32')/s;z*=-1
 r=np.sqrt(x*x+z*z);ang=np.arctan2(x,z)
 def n(a,b=None):return grain(w,h,a,b)
 gr=n(12)*3.5+n(23)*2.6+n(67,38)*2.5+n(194,89)*3.3+n(354,312)*3.2+n(872)*3.5+n(1913)*3.
 crack=n(21)*.003+n(59)*.002+n(232)*.002+n(940)*.002
 A=np.zeros((w,h,3),dtype='float32');A[:]=[74,87,102]
 rrng=[1.3,2.48,3.65,4.03,5.28,6.47,7.37,7.72,8.22]
 mask=np.ones_like(x)*2;colour=np.zeros_like(x)
 for i,(lower,upper,num) in enumerate(zip([0]+rrng,rrng,[1,10,15,24,21,26,32,36,36])):
  a=(ang+.126*i)*num/(m.pi*2)+crack*1.5;d=(np.abs(np.remainder(a+.5,1.)-.5)*r*m.tau/num if num>1 else np.ones_like(x)*5)
  ring=(r>=lower)&(r<upper); dd=np.minimum(np.abs(upper-r+crack),np.abs(r-lower-crack) if lower else 10.)
  mask[ring]=np.minimum(d,dd)[ring];colour[ring]=rng.uniform(-8,9,num)[np.floor(a[ring]).astype(int)%num]
 v=gr+colour+np.clip(mask/.18,0,1)*5-34*np.exp(-mask/.019)+9*np.exp(-((mask-.024)/.009)**2)-10*((r>3.65)&(r<4.03))-19*(r>7.37)
 A+=v[:,:,None]
 # polished stone, old hammer marks, dark radial joint pockets
 A+=np.maximum(0,n(15)+.32*n(41)-.9)[:,:,None]*np.array([2,5,7])
 A+=np.exp(-((x-2)/3.1)**2-((z-7.6)/2.6)**2)[:,:,None]*np.array([42,15,1])
 I=Image.new("RGBA",(w,h));d=ImageDraw.Draw(I)
 pt=lambda a,r:(mid+s*m.sin(a)*r,mid-s*m.cos(a)*r)
 def poly(a,l,c):d.polygon([pt(a+m.atan2(q,p),m.hypot(p,q)) for q,p in l],c)
 def circ(r,c,t=2):
  rad=s*r;d.ellipse((mid-rad,mid-rad,mid+rad,mid+rad),outline=c,width=t)
 gold='#bc925b'; pale='#e5bc7e';old='#937751';ink='#242835';iron='#59616b'
 for rad,t,c in [(7.98,34,ink),(7.96,11,gold),(7.95,3,pale),(7.81,4,gold),(7.65,4,old),(7.41,2,old),(4.,3,old),(3.91,5,old),(3.75,2,old),(1.29,8,ink),(1.265,5,old),(1.156,3,old),(.38,8,ink),(.37,4,old)]:
  circ(rad,c,t)
 for j in range(144):
  a=j*m.tau/144
  if j%4:
   poly(a,[(-.022,7.48),(.022,7.48),(.035,7.61),(-.035,7.61)],old)
  else:
   poly(a,[(-.14,7.56),(0,7.4),(.14,7.56),(0,7.72)],gold)
   poly(a,[(-.09,7.56),(0,7.46),(.09,7.56),(0,7.67)],ink)
   poly(a,[(-.045,7.56),(0,7.51),(.045,7.56),(0,7.61)],pale)
  if j%18==0:
   for radius,b in [(1.1,.065),(3.835,.055),(7.96,.118)]:
    L=lambda f:[(f*q,radius+f*p) for q,p in [(0,-4),(-3,-1.3),(-2.8,1.2),(0,3),(2.8,1.2),(3,-1.3)]]
    poly(a,L(b*1.16),ink);poly(a,L(b),gold);poly(a,L(b*.73),ink);poly(a,L(b*.43),old)
   poly(a,[(-.027,.48),(-.09,.79),(0,.68),(.09,.79),(.027,.48),(0,.403)],old)
   for q in [-1,1]:
    poly(a,[(q*.24,3.96),(q*.57,3.83),(q*.26,3.72),(q*.34,3.83)],old)
  elif j%3==0:
   for rad in [3.84,8.11]:
    u,v=pt(a,rad)
    for dx,dy,l,c in [(0,0,7,ink),(0,-1,5,iron),(-1,-3,2,pale)]:d.ellipse((u+dx-l,v+dy-l,u+dx+l,v+dy+l),c)
 for j in range(350):
  a=rr.random()*m.tau;rad=rr.uniform(1.2,8.1);u,v=pt(a,rad)
  k=rr.random()*m.tau;vx,vy=m.sin(k),m.cos(k)
  path=[(u,v)]
  for i in range(rr.randint(3,9)):
   dL=rr.uniform(1,12);u+=vx*dL+rr.uniform(-5,5);v+=vy*dL+rr.uniform(-5,5);path.append((u,v))
  d.line(path,(27,27,42,rr.randint(45,124)),width=rr.choice([1,2,3]))
 for j in range(2600):
  a=rr.random()*m.tau;rad=rr.uniform(6.7,8.26);u,v=pt(a,rad)
  d.line((u,v,u+rr.uniform(-4,4),v+rr.uniform(-4,4)),rr.choice([ink,iron,(218,183,133,120)]),rr.randint(1,3))
 Q=np.asarray(I).astype('float32');alpha=Q[:,:,3]/255*np.clip(.88+gr*.016,.18,1)
 A+=(Q[:,:,:3]-A)*alpha[:,:,None];write(A,'QuenchedSlate')
def palette():
 # faceted pigments grouped as 16 columns with 8 controlled lighting steps
 sw=['2a3040','434654','596475','7b8591','221f2b','473039','774640','a25541','be895a','e9ad69','8b3934','243441','334851','414b63','525c72','647088',
 '271e27','6d3b31','ab4e2a','db692c','fd9440','ffcc77','ffd898','dd9862','84614d','927661','556477','6e7884','826056','9e3929','b05d3b','181f2c']
 A=np.empty((1024,1024,3),dtype=np.float32)
 n=grain(1024,1024,73,63)*3+grain(1024,1024,210,180)*2+grain(1024,1024,736,688)*2.8
 for i,c in enumerate(sw):
  color=np.array(list(bytes.fromhex(c)),dtype='float32')
  for j in range(8):
   y=(i//16)*512+64*j;x=(i%16)*64
   A[y:y+64,x:x+64,:]=color*(.52+.096*j)
 A+=n[:,:,None];write(A,'IronPigments')
def furnace():
 w,h=512,512;y,x=np.mgrid[0:h,0:w]/512
 n=grain(w,h,22,7)+.58*grain(w,h,43,19)+.25*grain(w,h,67,43)+.2*grain(w,h,83,129)
 heat=np.clip((y-.23+n*.09)*1.67,0,1)*np.maximum(0,1-((x-.5)*2)**4)
 A=np.zeros((h,w,3))
 for j,k in enumerate([(71,177,240,255,255),(32,45,77,122,193),(40,22,19,26,77)]):
  A[:,:,j]=np.interp(heat,np.arange(5)/4,k)
 write(A*.86,'Firebed')
def aura():
 y,x=np.mgrid[-1:1:256j,-1:1:256j];r=np.sqrt(y*y+x*x)
 A=np.zeros((256,256,4))
 A[:,:,:3]=[255,102,26];A[:,:,3]=np.maximum(0,1-r)**2*85
 write(A,'AshGlow')
if __name__=='__main__':sky();floor();palette();furnace();aura()

