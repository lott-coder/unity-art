from survey import *
from PIL import ImageChops,ImageFilter
import random
from random import uniform as U,choice as C
# pigments in the same order as the colour and relief charts
col='402839 653838 905038 b6693f d49356 ecc081 62403b 374053 963a39 c44d3d f17e49 f2af49 f7d48a fff0cc 298582 184e5a 27364a 365766 467278 698e94 9299a0 b0b6ae c9d8c9 e9f6db 253349 394861 566178 788197 949eaf 536772 7a878d aab5b5 295169 34778d 54afbc 90cfce b4e1e7 daeff0 eef6ff f7f3e7 964749 c47a5e e8a786 ecb7a8 eb6070 f69a96 fcd2ba fff0ce 153f49 255b57 388067 6f975e 9fb868 c7c982 8e6960 593e46 a47c62 c69770 d8b48a e2c99d 82604a ab875d e1b767 678288'.split()
pal=[tuple(bytes.fromhex(x)) for x in col]
O='预览/'
def unpack(p):return np.array(p,float)
def mix(a,b,v):return unpack(a)*(1-v)+unpack(b)*v
def tone(c,k):return tuple(max(0,min(255,int(x*k))) for x in pal[c])
def petal(p,s,fn):
 x,y,z=p
 for i in range(5):
  t=i*tau/5+.31
  fn((x+.47*s*cos(t),y+.47*s*sin(t),z),.49*s,45+i%3)
 fn(p,s*.26,11)
def line(P,c,w,grain=False):
 P=unpack(P)
 drawlist.append(('stroke',P,c,w,grain))
def plate(P,c):drawlist.append(('plate',unpack(P),c,0,0))
def disk(p,r,c):drawlist.append(('spot',unpack([p]),c,r,0))
def ring(p,r,w,c,mode=0,a=0,b=tau,n=64):
 x,y,z=p
 line([(x+r*cos(t),y+(0 if mode else r*sin(t)),z+(r*sin(t) if mode else 0)) for t in np.linspace(a,b,n+1)],c,w)
def wheel():
 for k in (1,-1):
  # double felloe and hand forged shoe
  z=k*.66
  for l in range(16):
   a=l*pi/8;b=a+pi/8
   def P(r,t=a,z=z):return (r*cos(t),2.6+r*sin(t),z)
   for r,w,c in [(3.26,.34,2+l%3),(3.4,.045,5),(2.81,.2,2),(2.72,.035,12)]:
    line([P(r,t) for t in np.linspace(a,b,6)],c,w,True)
   line([P(.43),P(3.48)],3+l%2,.17,True)
   line([P(.8,a+.045),P(2.78,b)],2,.095,True)
   line([P(3.12),P(3.46)],15,.2)
   disk(P(3.29,a,z*1.15),.062,12)
   disk(P(2.82,a,z*1.11),.049,11)
   if k==1:
    for r0,r1,t,u,c in [(3.05,3.56,.1,.08,3),(3.05,3.16,.1,.26,6),(3.16,3.62,.26,.29,4)]:
     plate([P(r0,a+t,-.65),P(r1,a+u,-.65),P(r1,a+u,.65),P(r0,a+t,.65)],c)
     line([P(r1,a+u,-.77),P(r1,a+u,.77)],5,.07)
    for j in (1,-1):
     plate([P(r,a+t,j*.66) for r,t in [(3.05,.09),(3.56,.08),(3.62,.29),(3.16,.26)]],15)
     for f in (0,1,2):line([P(3.24+.106*f,a+.12,j*.68),P(3.29+.11*f,a+.261,j*.68)],18,.035)
   if sin(a)<-.60:
    for j in range(6):
     t=U(a,b);x,y,h=P(U(3.22,3.52),t,z*1.21)
     plate([(x-.065,y,h),(x+.07,y,h),(x+.02,y-U(.13,.57),h)],C([34,35,36]))
  for radius,size,c in [(.68,.2,6),(.62,.1,11),(.42,.23,9),(.32,.087,12)]:
   ring((0,2.6,k*.85),radius,size,c)
  for l in range(8):disk(P(.5,l*pi/4,k*.91),.055,13)
  for j in (1,-1):
   t=k*1.55
   line([(j*1.38,-.8,t),(j*1.38,-.01,t)],26,.66)
   line([(j*1.38,.02,t),(0,2.5,t)],2,.31,True)
   line([(j*1.12,.6,t),(j*.22,.6,t)],6,.26)
   for y in [.06,.16,.26,.36]:line([(j*(1.44-y*.55),y,t-.23),(j*(1.44-y*.55),y,t+.23)],5,.05)
  line([(0,-.55,t),(0,2.34,t)],6,.4,True)
  for c,w,y in [(3,.29,2.12),(4,.21,2.35),(7,.48,2.65),(4,.17,2.95)]:
   line([(-.77,y,t),(.77,y,t)],c,w,True)
  for j in [-.56,.56]:
   line([(j,2.2,t),(j,3.07,t)],15,.11)
   disk((j,3.07,t),.078,11)
  for rad,c in [(.39,16),(.32,11),(.257,1),(.158,4),(.082,12)]:disk((0,2.6,k*(1.96+(1-rad)*.1)),rad,c)
 line([(0,2.6,-1.97),(0,2.6,1.97)],6,.49,True)
 for l in range(18):
  x=U(-4,4);z=U(-2.8,-1.6)
  line([(x,-.86,z),(x+U(.4,2),-.86,z)],C([35,36,37]),U(.016,.07))
def roof(x,z):return 3.26+2.39*(1-abs(z)/3.7)**1.7+.37*(x/4.42)**6
def shop():
 for k in (-1,1):
  for x in (-3.6,-1.2,1.2,3.6):
   z=k*2.6
   for y,w,c in [(.12,.51,26),(.32,.44,28),(.43,.34,11),(2.93,.4,9),(3.13,.72,6),(3.3,.9,4)]:line([(x-.16,y,z),(x+.16,y,z)],c,w*.53)
   line([(x,.3,z),(x,3.53,z)],2,.26,True)
   for s in [-1,1]:
    line([(x,2.04,z),(x+s*.84,3.19,z)],3,.16,True)
    line([(x,2.5,z),(x,3.53,z+k*.85*s)],4,.12)
   for j in range(5):ring((x,2.18+j*.043,z),.171,.033,5,1,n=16)
  for y,c,w in [(3,1,.26),(3.24,9,.19),(3.36,11,.068)]:line([(-4.1,y,2.6*k),(4.1,y,2.6*k)],c,w,True)
  for n in range(12):
   h=3.69*n/12;v=h+.31
   for j in range(8):
    x=-4.4+1.1*j
    plate([(u,roof(u,t)+.02,k*t) for u,t in [(x,h),(x+1.1,h),(x+1.1,v),(x,v)]],C([15,17,18]))
  for x in np.linspace(-4.4,4.4,33):
   line([(x,roof(x,v)+.087,k*v) for v in np.linspace(0,3.7,16)],17,.103)
   disk((x,roof(x,3.7),k*3.7),.087,4)
   if x>2.7 or k>0:line([(x,roof(x,v)+.14,k*v) for v in np.linspace(.2,U(1.1,3.7),9)],37,U(.12,.31))
  for j in [0,.12]:line([(x,roof(x,3.7)-j,k*3.7) for x in np.linspace(-4.43,4.43,32)],11 if j else 1,.1)
  for n in range(10):
   x=-3.53+.78*n;y=3.01-.28*(1-(x/3.6)**2);z=3.1*k
   line([(x-.42,y,z),(x+.42,y,z)],5,.039)
   if n in [4,5] and k<0:continue
   for l in (-1,1):
    plate([(x-.31,y,z),(x+.31,y,z),(x+.3*l,y-.81,z+k*.1),(x,y-.67,z+k*.07)],(9,10,11,14)[n%4])
   petal((x,y-.37,z+k*.13),.17,disk)
   line([(x-.29,y-.67,z+k*.1),(x+.29,y-.67,z+k*.1)],12,.035)
  for z in np.linspace(-2.6,2.6,18):
   x=3.6*k
   line([(x,0,z),(x,1.42,z)],2,.27,True)
   line([(x,1.42,z),(x,2.84,z)],6,.051)
  for y in [1.4,1.73,2.63,2.89]:line([(x,y,-2.6),(x,y,2.6)],3,.12,True)
  for z in [-2.6,0,2.6]:
   line([(x,.3,z),(x,3.4,z)],2,.3,True)
  for x in (-2,2):line([(x,0,-3),(x,.95,-3)],2,.17)
 line([(-4.52,5.74,0),(4.52,5.74,0)],16,.26,True)
 for k in [-1,1]:
  for j in (0,1,2):disk((k*(4.22+j*.17),5.96+j*.107,0),.18-j*.035,11)
  for j in [-1,1]:line([(3.6*k,3.31,2.7*j),(3.6*k,5.61,0)],2,.17)
 line([(-2.38,.89,-3),(2.38,.89,-3)],4,.26,True)
 plate([(-2.38,.94,-3.58),(2.38,.94,-3.58),(2.38,.94,-2.55),(-2.38,.94,-2.55)],4)
 for j in range(5):
  x=1.28+.21*j
  line([(x,.96,-3),(x,1.36,-3)],C([9,11,14]),.17)
  for y in (1.03,1.28):line([(x-.11,y,-3),(x+.11,y,-3)],5,.068)
 for n in range(18):
  x=U(-1.7,.6);z=U(-3.28,-2.7)
  plate([(x,1,z),(x+.4,1,z),(x+.6,1,z-.3)],C([9,11,13,14]))
 for x in np.arange(-3.6,3.7,.27):line([(x,0,-3.56),(x,0,2.84)],3,.23,True)
def pool():
 line([(0,-.18,3.28),(-.47,.84,3.25),(0,1.95,3.2),(.08,3.2,3.25)],6,1.18,True)
 for n in range(4):
  r=4.25-.34*n;y=.135*(n+1)
  for j in range(24):
   a=(j+.47*(n%2))*pi/12
   ring((0,y-.13,0),r-.14,.34,C([25,26,27,29,30]),1,a,a+.253,5)
   ring((0,y+.035,0),r-.17,.045,11,1,a,a+.252,5)
   for t in [a+.05,a+.125,a+.2]:
    line([(u*cos(t),y+.054,u*sin(t)) for u in [r-.27,r-.082]],12 if n==3 else 25,.035)
   if sin(a)>0 or j in (13,16,22):ring((0,y+.09,0),r-.22,U(.06,.21),37,1,a,a+U(.09,.23),5)
 for n in range(29):ring((0,.47,0),.1+n*.099,.115,[32,33,32,33,33][n%5],1)
 for n in range(6):ring((0,.55,0),.5+.433*n,.03,35 if n%2 else 11,1)
 for t in np.linspace(0,tau,12,endpoint=False):
  line([(r*cos(v),.56,r*sin(v)) for r,v in [(1.2,t-.17),(2.63,t),(1.2,t+.17)]],12,.033)
  disk((2.63*cos(t),.56,2.63*sin(t)),.064,13)
 for n in range(3):
  line([(U(-1.9,1.9),.58,U(-1.2,.8)) for j in range(4)],35,.022)
 for k in [-1,1]:
  for n in range(4):
   for j,(a,b) in enumerate(zip([(0,1.9,3),(2*k,.93,2.7),(k*(3+n*.29),.71,1),(k*(3+n*.225),.47,-.61)],[(2*k,.93,2.7),(k*(3+n*.29),.71,1),(k*(3+n*.225),.47,-.61),(k*(2+j1(n)),.05,-2.75+.25*n)])):
    line([a,mix(a,b,.53)+[.2*sin(n),.19,0],b],6 if n%2 else 2,.59-.136*j,True)
  for n in range(5):
   p=(0,1.23,3.21)
   for j in range(5):
    x,y,z=p
    q=(x+k*U(.21,1.35),y+U(.25,1.54),z+U(-.7,.5))
    disk(p,(.396-.071*j),6)
    line([p,q],6 if n%2 else 1,(.76-.154*j),True)
    line([mix(p,q,.33)+[0,.15,0],unpack(q)+[0,.15,0]],37,(.58-.117*j))
    if j>=3:
     u=unpack(q)+[k*.48,.84,-.31];line([q,u],6,.081)
     for l in range(5):petal(u+[U(-.425,.43),U(-.38,.37),0],U(.11,.22),disk)
    p=q
 for n in [1.4,1.6]:ring((0,3.75,2.31),n,.088,11)
 for t in np.linspace(0,tau,32):
  line([(u*cos(t),3.75+u*sin(t),2.31) for u in (1.38,1.6)],12,.046)
def j1(n):return .49*n
def sketch(i):
 global drawlist
 drawlist=[];random.seed(203+i);[wheel,shop,pool][i]()
 return drawlist
def camera(page,center,focus,yaw,pitch,S,crop=None):
 d=ImageDraw.Draw(page)
 A=np.array([[cos(yaw),0,sin(yaw)],[sin(yaw)*sin(pitch),-cos(pitch),-cos(yaw)*sin(pitch)],[-sin(yaw)*cos(pitch),-sin(pitch),cos(yaw)*cos(pitch)]])
 # Camera is at +x for positive yaw. Vertical screen displacement decreases with distance.
 items=[]
 for typ,p,c,w,g in drawlist:
  q=(p-focus)@A.T*S;q[:,:2]+=center
  if typ=='stroke' and len(q)>=5:
   for a,b in zip(q,q[1:]):
    items.append((.5*(a[2]+b[2]),typ,np.array([a[:2],b[:2]]),c,max(1,round(w*S)),g))
  else:items.append((q[:,2].mean(),typ,q[:,:2],c,max(1,round(w*S)),g))
 for dep,typ,ps,c,w,g in sorted(items,key=lambda e:-e[0]):
  pts=[tuple(p) for p in ps];x,y=pts[0];col=pal[c];ink=tone(c,.51)
  if typ=='plate':d.polygon(pts,col,ink,2)
  elif typ=='spot':
   for f,k,p in [(1,.63,0),(.87,.95,-.06),(.64,1.16,-.15)]:
    a=x+p*w;b=y+p*w;r=f*w;d.ellipse((a-r,b-r,a+r,b+r),tone(c,k))
  else:
   for delta,f,k in [(0,1.07,.44),(0,.92,.87),(-.11,.63,1.06),(-.26,.14,1.23)]:
    d.line([(x,y+delta*w) for x,y in pts],tone(c,k),max(1,round(w*f)),joint='curve')
   if g and w>7:
    a,b=ps[0],ps[-1];v=b-a;perp=np.array([v[1],-v[0]])/(np.linalg.norm(v)+.0001)
    for j in range(6):
     h=U(-.41,.41)
     t=U(0,.67)
     d.line([tuple(a+f*v+w*(h+.035*sin(f*13))*perp) for f in np.linspace(t,min(t+U(.1,.7),1),12)],tone(c,U(.69,1.29)),max(1,int(w*.03)))
def landscape(w,h,i):
 random.seed(49+i)
 top=unpack(([82,153,173],[66,143,165],[59,76,126])[i]);bottom=unpack([255,226,172])
 image=Image.fromarray(np.broadcast_to(mix(top,bottom,np.minimum(1,np.arange(h)[:,None,None]/(.67*h))),(h,w,3)).astype('uint8')).copy()
 d=ImageDraw.Draw(image)
 d.ellipse((w*.12,h*.1,w*.12+.21*h,h*.31),pal[13])
 for l in range(4):
  for j in range(22):
   x=U(-.1,1.1)*w;y=(.25+l*.085+U(-.25,.16))*h;u=U(.05,.24)*w
   p=[(x+t*u,y+h*(t*t*.38+abs(t)*.21+U(-.04,.04))) for t in np.linspace(-1,1,15)]
   c=[(193,188,172),(141,168,170),(90,135,148),(48,88,105)][l]
   d.polygon(p+[(x+u,h),(x-u,h)],c)
   d.polygon(p[4:10]+[(x+.18*u,y+h*.16),(x,y+h*.08),(x-.16*u,y+h*.12)],tuple(min(k+53,255) for k in c))
 d.rectangle((0,h*.74,w,h),pal[33 if not i else 31])
 for n in range(200):
  x=U(0,w);y=U(h*.747,h)
  d.line([(x,y),(x+U(7,217),y)],C(pal[34:38]),int(U(1,6)))
 for k in [1,-1]:
  for n in range(41):
   x=w/2+k*U(.31,.56)*w;y=h*U(.71,1.02);s=U(.018,.16)*w
   for z,c in [(0,25),(-.1,28),(-.28,37)]:
    d.ellipse((x-s,y+s*(z-.53),x+s,y+s*(z+.48)),pal[c])
 return image
def words(d,p,t,n,c=16):d.text(p,t,font=ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',n),fill=pal[c])
def make(i):
 sketch(i)
 sheet=Image.new('RGB',(3320,2550),'#f4ecd9');ds=ImageDraw.Draw(sheet)
 title=['埠头  ·  解冻前一夜','山腰  ·  搁下的纸鸢','脊顶  ·  二十八宿'][i]
 words(ds,(75,42),'驮春记     /     '+places[i]+'       '+title,55)
 words(ds,(2350,65),'行脚绘本    ───    雪中器物    0'+str(i+1),34,2)
 im=landscape(2070,1310,i);camera(im,(1035,690),(0,2.65,0),[.58,.69,.45][i],[.25,.32,.59][i],[158,149,117][i]);sheet.paste(im,(70,150))
 for j,(focus,a,b,scale,cap) in enumerate([
 [((0,2.6,-1.55),.51,.31,365,'抱轴铜瓦  /  穿栓与楔木'),((0,-.33,-.66),.38,.17,261,'深木吃水线  /  檐冰挂在外唇')],
 [((3.6,2.64,-2.6),.68,.11,259,'穿枋挑栱  /  交叉绳扣'),((.66,1,-3),.47,.63,240,'裁纸台  /  线轮与手卷')],
 [((0,.56,0),0,1.38,139,'冰下星度  /  石盘刻线与金砂'),((2.91,.64,.96),.64,.42,212,'根抱残阶  /  雪沿背风面压低')]][i]):
  im=Image.new('RGB',(1064,552),'#c4cec6');camera(im,(532,291),focus,a,b,scale);sheet.paste(im,(2182,150+660*j))
  words(ds,(2190,718+660*j),cap,35,1)
 for j,(a,b) in enumerate([(0,0),(pi/2,0),(pi,0),(0,pi/2)]):
  im=Image.new('RGB',(790,755),'#e8e2d3');d=ImageDraw.Draw(im)
  for y in range(45,730,70):d.line([(0,y),(790,y)],'#d8ccbc',2)
  camera(im,(395,404),(0,2.7,0),a,b,57 if i==2 else 70);sheet.paste(im,(65+798*j,1500))
  words(ds,(88+798*j,1522),['正立面','右立面','背立面','俯视'][j],28,7)
 words(ds,(74,2299),['直径 7.24 m    /    16 斗  ×  双排斜撑    /    轴心 2.60    ·    冰线 −0.86    ·    座距 3.10','三开间 7.20 × 5.20 m    /    进深含檐 7.40    ·    木脊 5.65    ·    檐下净空 3.00','四层错缝石台  R 4.25 m    /    池心 −0.07    ·    悬规内径 2.80    ·    杏根沿石缝出水'][i],40)
 for n,c in enumerate([1,2,3,4,5,9,11,12,14,15,17,18,25,26,28,31,32,33,35,37,45,46]):
  ds.rounded_rectangle((78+n*91,2403,155+n*91,2466),9,pal[c])
 words(ds,(2300,2412),'同一构件各面等比    ·    尺寸单位 m',28,6)
 a=np.array(sheet);q=np.random.default_rng(i).normal(0,3.2,size=(2550,3320,1)).astype('int16')
 a=np.clip(a+q,0,255).astype('uint8');image=Image.fromarray(a);image.save(O+names[i]+'_Guide.jpg',quality=95,subsampling=0);image.resize((1162,893)).save(O+names[i]+'_small.jpg',quality=91)
if __name__=='__main__':
 for i in range(3):make(i)
