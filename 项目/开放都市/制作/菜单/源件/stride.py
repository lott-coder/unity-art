"""Cen Ye. Source pixels, y down. Bind thigh, shin, sock and trainer in their own planes.
Bake contact cels, leaving arms, ribbons and torso free to move between exposures."""
from ink import *
import numpy as np, cv2
from scipy.interpolate import PchipInterpolator as spline
tmp=Path(os.environ['TEMP'])/'cy-living-1224';tmp.mkdir(exist_ok=True)
work=here/'待机';work.mkdir(exist_ok=True)
st=Image.open('原画/Stroll.png').convert('RGBA')
def cut(im,d):
 layer=im.copy()
 mask=render(svg(*im.size,path(d,'white')),2).getchannel('A').resize(im.size,Image.Resampling.LANCZOS)
 layer.putalpha(Image.fromarray(np.round(np.array(layer.getchannel('A'))*np.array(mask,dtype=float)/255).astype('uint8')))
 return layer
def layer(d,fill='#292440',stroke='#191632',sw=3):return path(d,fill,f'stroke="{stroke}" stroke-width="{sw}"')
def fill(sketch,im):return Image.alpha_composite(render(svg(*im.size,sketch)),im)
def pieces():
 # Return the reverse side of the seat and fold beneath the cargo panel.
 back=cut(st,'M10 939L406 931L458 823L463 851L475 914L487 947L521 1032L488 1120L353 1318L278 1334L182 1280L124 1024Z')
 back=fill(layer('M439 902Q442 819 471 779L582 770Q639 795 611 888L535 1022Q511 1080 460 1124L389 1098L427 946Z')+
 path('M585 823L544 964L440 1052L517 956Z','#201c38')+path('M547 797L548 866L505 981L530 859Z','#f9f8fc')+
 path('M549 902L486 1062L531 975Z','#39314b')+
 layer('M232 1292L268 1310L224 1386L180 1363Z','#fffefb'),back)
 front=cut(st,'M459 816L496 777L526 768L580 766L628 782L642 806L724 965L833 1357L678 1409L539 1114L527 1045L475 914Z')
 front=fill(layer('M469 876Q444 787 485 759L609 761Q662 785 630 907L668 1022L550 1128L512 1003Z')+
 path('M469 806Q454 848 489 934L487 828Z','#39334d')+layer('M704 1387L756 1367L798 1440L741 1467Z','#fffefb'),front)
 # A separate toe rocker. Original side view, with the cuff behind the tongue.
 trainer=cut(st,'M685 1442L724 1430L755 1443L779 1422L780 1406L805 1364L928 1369L981 1419L958 1536H692Z')
 trainer=fill(layer('M733 1442L780 1402L824 1450L747 1475Z','#fffefb','#201c36',2),trainer)
 top=cut(st,'M230 0H876V740L653 808Q558 731 439 804L345 748L219 687Z')
 top=fill(layer('M439 788Q520 729 649 784L647 805Q544 756 442 808Z','#f7f6fa'),top)
 top.save(work/'Jacket.png')
 for n,im in zip(('Far','Cargo','Trainer'),(back,front,trainer)):im.save(work/(n+'.png'))
 return front,back,trainer
def curve(xx,yy):
 p=spline(xx,yy)
 return lambda t:float(p(t))
# heel strike, loading, mid stance, toe roll, toe off, pass, coast and next contact
angle=curve([0,.075,.38,.45,.535,.615,.69,.81,.934,1],[-17,0,0,4,16,34,37,14,-10,-17])
rise=curve([0,.58,.64,.706,.795,.9,.974,1],[0,0,19,36,39,27,9,0])
forward=curve([.55,.61,.683,.77,.867,.951,1],[-237.5,-271,-249,-101,128,235,230])
def seat(t):
 t=t%1
 return np.array([539-7*sin(t*tau+.5),817+15*cos(t*tau*2-.95)+2*sin(t*tau)])
def mat(x):
 c,s=cos(x),sin(x);return np.array([[c,-s],[s,c]])
origin=np.array([764,1436])
def rig(t,far):
 phase=(t+.5*far)%1
 hip=seat(t)+np.array([14-39*far,0])
 phi=angle(phase)
 # Contact measured against actual outsole pixels. The toe rocker moves the
 # ankle around the loaded part of the sole, not around the heel.
 R=mat(radians(phi+18))
 depth=np.max(R[1]@sole)
 pivot=143 if phi>=0 else -53
 x=230-850*phase if phase<.55 else forward(phase)
 ankle=np.array([539+x+pivot*(1-cos(radians(phi)))+99*sin(radians(phi)),1526-10*far-depth-rise(phase)])
 v=ankle-hip
 L=np.linalg.norm(v);a=306;b=329
 along=(L*L+a*a-b*b)/(2*L)
 knee=hip+along*v/L+sqrt(700*np.logaddexp(0,(a*a-along*along)/700))*np.array([v[1],-v[0]])/L
 return hip,knee,ankle,R
def bind(im):
 a=np.array(im).astype('float32')/255
 a[:,:,:3]*=a[:,:,3:]
 return a
def setup():
 global sole,boots,pants
 f,b,s=pieces()
 y,x=np.where(np.array(s.getchannel('A'))>145)
 sole=np.stack((x,y))-origin[:,None]
 boots=bind(s);pants=[bind(f),bind(b)]
 for a in pants:
  r=a[:,:,0]>a[:,:,2]*1.18
  a[r,:3]=a[:,:,3:][r]*[.15,.132,.23]
def orientation(v):return atan2(v[1],v[0])
def draw(t,far,X,Y):
 h,k,a,r=rig(t,far)
 H,K,A=(np.array(q) for q in ([(494,812),(404,1076),(218,1360)] if far else [(551,822),(625,1110),(764,1436)]))
 def project(R,s,x,y):return R[0,0]*x+R[0,1]*y+s[0],R[1,0]*x+R[1,1]*y+s[1]
 def bone(B,V):
  # Preserve transverse width even when the far leg turns into profile.
  u=V/np.linalg.norm(V);w=B/np.linalg.norm(B)
  return np.outer(B,V)/np.dot(V,V)+np.outer(w[::-1]*[1,-1],u[::-1]*[1,-1])*(1.09 if far else 1)
 def tex(im,x,y):return cv2.remap(im,x.astype('f'),y.astype('f'),cv2.INTER_LINEAR)
 x,y=X-k[0],Y-k[1]
 u,v=project(bone(H-K,h-k),K,x,y)
 p,q=project(bone(A-K,a-k),K,x,y)
 n=(a-h)/np.linalg.norm(a-h)
 d=x*n[0]+y*n[1]
 f=np.clip(.5+d/215,0,1);f=f*f*(3-2*f)
 c=orientation(h-k)-orientation(H-K)
 delta=(orientation(a-k)-orientation(A-K)-c+pi)%tau-pi
 fix=1+(.48*delta**2)*f*(1-f)
 leg=tex(pants[far],K[0]+(u-K[0]+(p-u)*f)*fix,K[1]+(v-K[1]+(q-v)*f)*fix)
 # Suppress the far extension of the binding at the waistband.
 leg*=np.clip((Y-h[1]+66)/4,0,1)[:,:,None]
 u,v=project(r.T/(1-.044*far),origin,X-a[0],Y-a[1])
 shoe=tex(boots,u,v)
 ink=shoe+leg*(1-shoe[:,:,3:])
 if far:ink[:,:,:3]*=[.79,.78,.88]
 return ink
def cel(t):
 Y,X=np.mgrid[0:800,0:1024].astype('f');Y+=748
 far=draw(t,1,X,Y);near=draw(t,0,X,Y)
 # Seat under the ribbed hem
 h=seat(t);x=(X-h[0])/99;y=(Y-h[1]-17)/94
 base=np.clip((1-x*x-y*y)*38,0,1)[:,:,None]
 far=base*np.array([.15,.135,.238,1],dtype='f')+far*(1-base)
 pic=near+far*(1-near[:,:,3:])
 pic=cv2.resize(pic,(512,384),interpolation=cv2.INTER_AREA)
 pic[:,:,:3]/=np.maximum(.0001,pic[:,:,3:])
 return Image.fromarray(np.clip(pic*255+.5,0,255).astype('uint8'))
def bake():
 setup()
 sh=Image.new('RGB',(6*334,4*366),'#aca2ba')
 atlas=Image.new('RGBA',(4096,3072))
 for i in range(64):
  t=i/64
  c=cel(t)
  atlas.paste(c,(i%8*512,i//8*384))
  if i%4==0:
   h=seat(t)
   b=Image.new('RGBA',(1024,900),'#c4b2ac');b.alpha_composite(c.resize((1024,800)),(0,108))
   b.alpha_composite(Image.open(work/'Jacket.png'),(round(h[0]-539),round(h[1]-817)-640))
   sh.paste(b.resize((416,366)).crop((45,0,379,366)),(i//4%4*334,i//16*366))
 atlas.save(tmp/'Crossing.png',compress_level=2)
 sh.crop((0,0,1336,1464)).save(tmp/'walk.png')
if __name__=='__main__':bake()
