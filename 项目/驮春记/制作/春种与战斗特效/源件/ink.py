from PIL import Image, ImageDraw, ImageFilter, ImageFont
from pathlib import Path
from math import *
import numpy as np,sys,random
T=Path(sys.argv[1]); out=T/'Assets/SpringFX/Paint'
proof=Path(__file__).parent.parent/'预览'
rng=random.Random(904)
np.random.seed(66)
def point(x,y,a,r,w=0):return (x+sin(a)*r+cos(a)*w,y-cos(a)*r+sin(a)*w)
def leaf(d,x,y,a,L,W,bloom=False,light=0):
 def pt(t,f=0):
  h=sin(t*pi)**(.59 if bloom else .91)
  z=(.53+t*.86) if bloom else 1
  return point(x,y,a,L*t,W*(f*h*z+.17*t*t))
 if bloom:cols=['#af4546','#e98673','#ffc3a7','#ffe2c2','#fff7e0','#fffbee']
 else: cols=['#103f44','#207569','#50a577','#99d27c','#f7ee94','#fffcba']
 P=lambda u,v:[pt(i/55,u)for i in range(56)]+[pt(i/55,v)for i in range(55,-1,-1)]
 d.polygon(P(-1,1),cols[0])
 for f,g,idx in [(-.96,.966,1),(-.92,.58,2),(-.8,.13,3),(-.61,-.4,4),(.62,.73,2)]:
  d.polygon(P(f,g),cols[min(5,idx+light)])
 for k in range(21):
  j=rng.uniform(-.9,.9); b=rng.uniform(0,.45); e=rng.uniform(.5,1)
  d.line([pt(b+(e-b)*i/12,j) for i in range(13)],cols[rng.choice([2,3,4])],max(1,int(W*.024)))
 if bloom:
  for j in range(11):
   f=rng.uniform(-.92,.92); b=rng.uniform(.12,.57)
   d.line([pt(t/10*b,f)for t in range(11)],cols[1],max(1,int(W*.018)))
 else:
  for j in range(1,7):
   for f in (-.84,.84):d.line([pt(j*.108,0),pt(j*.108+.185,f)],cols[3],max(1,int(W*.022)))
  d.line([pt(i/20)for i in range(21)],cols[4],max(1,int(W*.04)))
def bloom(d,x,y,r,a=0,light=0):
 for j in range(5):
  b=a+2*pi*j/5
  leaf(d,*point(x,y,b,r*.02),b,r*rng.uniform(.89,1),r*.392,True,light)
 d.ellipse((x-r*.184,y-r*.184,x+r*.184,y+r*.184),'#e86d47')
 for j in range(17):
  k=j*2.4; u,v=point(x,y,k,r*rng.uniform(.12,.35));q=r*.035
  d.line((x,y,u,v),'#fff3a3',max(1,int(q*.45)))
  d.ellipse((u-q,v-q,u+q,v+q),'#ffe386','#dc7d28',max(1,int(q*.19)))
def snow(d,x,y,r,col):
 for j in range(6):
  a=j*pi/3;P=lambda h,w=0:point(x,y,a,r*h,r*w)
  d.polygon([P(0,-.02),P(.7,-.042),P(1),P(.7,.042),P(0,.02)],col)
  for n in (1,-1):
   d.polygon([P(.32),P(.62,n*.25),P(.49,n*.06),P(.51)],col)
def crack(d,x,y,L,n,col1,col2):
 for i in range(n):
  a=i*2*pi/n+rng.uniform(-.13,.13);H=L*rng.uniform(.72,1)
  P=lambda h,w=0:point(x,y,a,H*h,H*w)
  path=[P(0),P(.21,.04),P(.38,-.09),P(.48,-.04),P(.74,-.16),P(.81,-.1),P(.99,-.17)]
  for f,c in ((.065 if L==227 else .034,col1),(.032 if L==227 else .014,col2)):
   for k in range(6):d.line(path[k:k+2],c,max(1,int(H*f*(1-k*.13))))
   d.line([path[2],P(.52,.12),P(.65,.09),P(.8,.25)],c,max(1,int(H*f*.61)))
def age(im,amount=8):
 a=np.array(im).astype('float32'); h,w=a.shape[:2]
 n=np.random.randn(h,w)*.45
 for z,l in [(33,.4),(9,.32),(3,.25)]:n+=np.array(Image.fromarray(np.random.randn(h//z,w//z).astype('float32')).resize((w,h),Image.Resampling.BICUBIC))*l
 a[:,:,:3]+=amount*n[:,:,None]
 return Image.fromarray(np.uint8(a.clip(0,255)))
def concept():
 sheet=Image.new('RGBA',(2800,1560),'#f6ead4'); d=ImageDraw.Draw(sheet)
 def txt(x,y,s,size=34,c='#4b302f'):d.text((x,y),s,c,font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',size))
 txt(96,50,'驮春记    /    从一枚杏核到满山花',61)
 txt(100,153,'花枝定稿    ·    斜抬枝梢，三次侧分。背光面留红褐皮与包芽，迎光面露浅金木纹。五瓣杏花中心收朱砂，花药越过瓣根。',31)
 d.line((98,219,2700,219),'#ba8261',3)
 for i in range(3):
  X=170+i*896;Y=818
  A=[[(0,0),(122,-52),(231,-143),(345,-158),(486,-262),(638,-255)],[(0,0),(83,-52),(45,-143),(102,-158),(31,-262),(122,-255)],[(0,0),(-122,-52),(-231,-143),(-345,-158),(-486,-262),(-638,-255)]][i]
  if i==1:X+=317
  if i==2:X+=673
  def p(q):return X+q[0],Y+q[1]
  s=[1,.54,-1][i];branches=[A,[A[2],(A[2][0]+20*s,-281),(A[2][0]-45*s,-394)],[A[4],(A[4][0]+46*s,-374),(A[4][0]+155*s,-462)],[A[3],(A[3][0]+83*s,-99),(A[3][0]+187*s,-120)]]
  for k,B in enumerate(branches):
   for j in range(len(B)-1):
    x,y=p(B[j]);u,v=p(B[j+1]);r=(34 if not k else 16)*(1-j/len(B))
    for h,w,col in [(0,1,'#48252c'),(-.18,.76,'#804335'),(-.41,.43,'#af6446'),(-.62,.09,'#ffd281'),(-.04,.08,'#603736')]:
     d.line((x,y+h*r,u,v+h*r*.65),col,int(2*r*w)+1)
    d.ellipse((x-r*.55,y-r*.95,x+r*.81,y+r*.45),'#693332')
    d.arc((x-r*.58,y-r*.94,x+r*.72,y+r*.47),183,325,'#e6a155',max(2,int(r*.11)))
  for j,q in enumerate([A[1],A[2],A[3],A[4],branches[1][1],A[5],branches[3][1]]):
   x,y=p(q); leaf(d,x,y,(-.5 if j%2 else 1.99)*s,134 if i!=1 else 100,35)
  for j,q in enumerate([A[2],A[4],A[5],branches[1][2],branches[2][2],branches[3][2]]):
   x,y=p(q);r=[102,134,77,93,62,72][j]
   if i==0 or (i==2 and j%2==1) or (i==1 and j%2==0): bloom(d,x,y,r,j*.41,j%2)
   else:
    for n in range(3):leaf(d,x,y,(n-1)*.41-.25,r*.9,r*.32,True)
    for n in range(3):leaf(d,x,y,(n-1)*.58,r*.4,r*.117)
  txt(140+888*i,909,['正面    /    六簇，近柄留白','侧面    /    叶背转向，花托外翘','背面    /    副枝与红萼'][i])
 d.line((98,1005,2700,1005),'#ba8261',2)
 bloom(d,295,1260,187,.3);leaf(d,624,1391,.89,406,93);leaf(d,1024,1370,.95,349,134,True)
 txt(1520,1100,'托种    /    延续青禾原稿的细肋、裂缝和一双嫩叶',37)
 txt(1520,1192,'落地后由花托向上拢紧，杏核留在枝心。',34)
 txt(1520,1262,'回线用青绿双绣边，敌首保留菱形花印。',34)
 txt(1520,1332,'霜沿用断线、咬齿与反白三拍。',34)
 age(sheet,4).convert('RGB').save(proof/'杏枝设定.jpg',quality=95)
def motifs():
 im=Image.new('RGBA',(2048,2048))
 for i in range(16):
  a=Image.new('RGBA',(512,512));d=ImageDraw.Draw(a)
  if i==0:bloom(d,256,256,233,.15)
  if i==1:leaf(d,245,476,.02,439,152,True)
  if i==2:leaf(d,228,475,.012,438,104)
  if i==3:
   for k in range(4):d.polygon([point(256,256,k*pi/2,z,w) for z,w in [(0,-63),(47,-43),(242,0),(47,43),(0,63)]],'#ffeaa0')
   d.ellipse((215,215,297,297),'#fff9d8')
  if i==4:
   for q,c in [(238,'#153038'),(210,'#3cffc4'),(188,'#07554e'),(138,'#20b599')]:d.polygon([(256,256+q),(256-q*.81,244),(256,256-q),(256+q*.81,244)],c)
   bloom(d,256,232,111,.05,1)
   d.polygon([(226,363),(256,405),(286,363)],'#ffec92')
  if i==5:crack(d,256,256,227,8,'#0d1d49','#b7f6ff')
  if i==6:
   d.polygon([(154,462),(80,209),(299,32),(429,318),(284,423)],'#2f5072')
   d.polygon([(160,446),(93,210),(293,47),(371,279)],'#6db6d1')
   d.polygon([(160,446),(292,45),(415,312),(283,413)],'#afecef')
   d.polygon([(93,210),(293,47),(213,275)],'#f6ffed')
   d.polygon([(283,413),(213,275),(413,313)],'#5a89ad')
   d.line([(159,446),(212,275),(412,315)],'#fffdec',11)
  if i==7:snow(d,256,256,236,'#e6fdff')
  if i==8:
   y,x=np.mgrid[-1:1:512j,-1:1:512j];z=(1-np.sqrt(x*x+y*y)).clip(0,1)**2.65
   a=Image.new('RGBA',(512,512),'white');a.putalpha(Image.fromarray(np.uint8(255*z)))
  if i==9:
   for k in range(150):
    y=rng.gauss(260,57);x=rng.randrange(12,100);e=rng.randrange(349,502)
    d.line([(v,y+20*sin(v*.012+k*.02))for v in range(x,e)],(255,252,237,int(255*exp(-((y-245)/95)**2))),rng.randrange(1,8))
  if i==10:
   for j in range(3):
    x=114+j*142
    d.polygon([(x-58,431),(x-28,305),(x+48,102+j*27),(x+10,337)],'#fff4d2')
  if i==11:
   d.rectangle((0,0,511,511),'#fffdfa')
  if i>=12:
   cs=[('#64313a','#c26935'),('#cf394b','#ffebd2'),('#196962','#ade269'),('#f38744','#fff0a4')][i-12]
   for v in range(512):
    u=v/512;f=u if i!=12 else .47+.14*cos(v*.087)
    d.line((0,v,512,v),tuple(round(int(cs[0][j:j+2],16)*f+int(cs[1][j:j+2],16)*(1-f))for j in (1,3,5)))
   under=a.copy()
   for j in range(940):
    x=rng.randrange(512);y=rng.randrange(512);z=rng.randrange(40,468)
    c=rng.choice(['#ffeeb9','#230e24','#592827'])
    over=ImageDraw.Draw(a)
    if j<240:over.line([(x+7*sin(h*.017+j)+2*cos(h*.131),h)for h in range(y,min(511,y+z),3)],c,rng.choice([1,1,2,3]))
   a=Image.blend(a,Image.new('RGBA',(512,512),cs[1]),.12)
   a=Image.blend(under,a.filter(ImageFilter.GaussianBlur(1.7)),.67 if i==12 else .24)
  im.paste(age(a,8 if i<12 else 13),((i%4)*512,(i//4)*512))
 im.save(out/'Apricot.png')
if __name__=='__main__':
 concept();motifs()

def ground():
 a=Image.new('RGBA',(1536,1536));d=ImageDraw.Draw(a)
 def circ(r,b,s=0,fill=None):
  d.ellipse((768-r,768-r,768+r,768+r),fill,b,s)
 circ(767,(67,41,24,183),20,(255,163,63,40))
 circ(758,(255,194,79,231),13);circ(739,(255,242,176,197),4)
 for j in range(16):
  q=2*pi*j/16
  def p(t,w):return point(768,768,q+t,w)
  for k in range(9):
   d.line([p(.02+k*.043+v*.022,712)for v in (0,1)],(117,69,32,160),6)
   d.line([p(.02+k*.043+v*.022,714)for v in (0,1)],(255,228,151,238),4)
  if j%2==0:
   for s in (1,-1):
    d.line([p(s*i*.006,679-25*sin(i*.08))for i in range(37)],(124,81,31,180),6)
    for k in range(3):leaf(d,*p(s*(k+.16)*.049,664),q+s*(.93+.58*k),54-k*7,14-k)
   bloom(d,*p(0,682),53,q)
  else:
   for i in range(3):leaf(d,*p(0,703),q+pi+(i-1)*.71,36 if i!=1 else 61,10,True)
 for j in range(49):
  q=rng.random()*2*pi;z=rng.uniform(126,613)
  leaf(d,*point(768,768,q,z),q+rng.random(),rng.uniform(22,52),rng.uniform(7,14),True)
 for j in range(5):
  A=j*2*pi/5
  def f(i,s):return point(768,768,A,154+360*sin(i*pi/140),s*128*sin(i*pi/70))
  d.polygon([f(i,1)for i in range(71)]+[f(i,-1)for i in range(70,-1,-1)],(255,199,66,35))
  for s in (1,-1):d.line([f(i,s)for i in range(71)],(255,222,124,84),5)
 age(a).save(out/'Warm.png')
 for st,key in enumerate(['Route','Track','Lock','Strike']):
  ink,edge,bri,base=[
  ('#12393dfe','#49e5adfb','#f5ffd7ff','#06986850'),
  ('#471e36fa','#ff992eff','#fff4a4ff','#a93c2974'),
  ('#4b0e34ff','#ff3946ff','#fff6caff','#bb144692'),
  ('#421839ff','#fffadfff','#fffdedff','#6edfffbc')][st]
  def lane():
   a=Image.new('RGBA',(384,1024),base);d=ImageDraw.Draw(a)
   for sign in (1,-1):
    def p(x,y):return ((384 if sign<0 else 0)+x*sign,y)
    def box(x,y,g,h,c):d.rectangle((p(x,y),p(g,h)) if sign>0 else (p(g,y),p(x,h)),c)
    box(0,0,22,1024,ink)
    for k in range(8):
     y=128*k
     box(4,y,16,y+(86 if st==1 else 128),edge)
     if st!=1:box(8,y,13,y+128,bri)
     if st==0:
      d.line([p(31,y),p(31,y+73)],bri,3)
      d.line([p(42,y),p(42,y+73)],ink,2)
     else:
      d.polygon([p(17,y),p(54,y+66),p(17,y+43)],ink)
      d.polygon([p(14,y),p(48,y+56),p(14,y+33)],edge)
      if st>1:d.polygon([p(14,y),p(29,y+19),p(14,y+17)],bri)
   if st==0:
    d.rectangle((184,0,200,1024),ink)
    d.rectangle((188,0,196,1024),edge)
   for k in range(3):
    v=k*342+118
    if st==0:
     for s in (1,-1):
      d.polygon([(192,v-35),(192+s*67,v+33),(192+s*18,v+16),(192,v+39)],ink)
      d.polygon([(192,v-23),(192+s*48,v+22),(192+s*12,v+4),(192,v+21)],'#ffeb9a')
    else:
     for offset in ([0,48]if st==2 else [0]):
      y=v+offset
      for w,h,c in [(88,54,ink),(76,36,edge),(55,15,bri)]:
       d.polygon([(192,y-h),(192+w,y+47),(192,y+6-h*.36),(192-w,y+47)],c)
    if st==3:crack(d,192,v+173,145,6,ink,bri)
   return a
  age(lane()).save(out/(key+'Band.png'))
  def disk(kind):
   a=Image.new('RGBA',(1024,1024),base);d=ImageDraw.Draw(a)
   def p(q,r,w=0):return point(512,512,q,r,w)
   def ring(r,col,w,n=1,ratio=1):
    for j in range(n):
     d.arc((512-r,512-r,512+r,512+r),j*360/n,(j+ratio)*360/n,col,w)
   cap=kind=='Cap'
   ring(518,ink,60 if cap else 38)
   ring(504,edge,34 if cap else 19,24,.66 if st==1 else 1)
   if st!=1:ring(499,bri,11 if cap else 7)
   ring(440 if cap else 467,bri,6,36,.56)
   if st>0:
    for j in range(24):
     q=j*pi/12
     for r,w,l,c in [(462,31,63,ink),(467,22,55,edge),(468,9,35,bri)]:
      if cap:r-=29
      if j%2:l*=.55
      d.polygon([p(q,r,w),p(q,r-l),p(q,r,-w)],c)
   if kind=='Ice':
    ring(343,ink,16,4,.73);ring(338,bri,6,4,.73)
    snow(d,512,512,309,ink);snow(d,512,512,272,bri)
   if kind=='Shock':
    for r in [187,318]:
     ring(r,ink,11,9,.85); ring(r-2,edge,6,9,.85)
    crack(d,512,512,418,13,ink,bri if st==3 else edge)
   if st==3:crack(d,512,512,451,10,ink,bri)
   return a
  for kind in (['Cap']if not st else ['Cap','Ice','Shock']):age(disk(kind)).save(out/(key+kind+'.png'))
  if st:
   a=Image.new('RGBA',(1024,512),base);d=ImageDraw.Draw(a)
   for j in range(8):
    x=j*128+64
    for k in range(4):
     y=90+108*k
     d.polygon([(x-48,y-24),(x,y+17),(x+48,y-24),(x,y+39)],ink if k>1 else '#80274942')
    if st==3:crack(d,x,156,81,5,ink,bri)
   d.rectangle((0,456,1024,511),ink)
   for j in range(8):
    x=j*128
    d.rectangle((x,467,x+(75 if st==1 else 128),504),edge)
    d.polygon([(x,462),(x+64,296),(x+128,462)],ink)
    d.polygon([(x+15,466),(x+64,323),(x+113,466)],edge)
    d.polygon([(x+48,454),(x+64,366),(x+80,454)],bri)
    if st!=1:d.line((x,486,x+128,486),bri,9)
   age(a).save(out/(key+'Haven.png'))
if __name__=='__main__':ground()
