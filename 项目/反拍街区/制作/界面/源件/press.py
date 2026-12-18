"""原始印版，几何以设计像素编排，字体和手绘分开，输出单件供原生 UGUI。"""
from PIL import Image,ImageDraw,ImageFont,ImageColor,ImageChops,ImageFilter
from pathlib import Path
from math import *
import random as rd, numpy as np,sys
base=Path(__file__).parent
dest=Path(sys.argv[1]); art=dest/'Art'; family=dest/'Type'/'BackbeatSans.ttf'
INK='#070918'; K='#111426'; K2='#222841'; P='#fff6df'; L='#dcff14'; C='#25f6ed'; R='#ff453e'; V='#a488ff'; G='#9faaca'
def rgba(c):
 return ImageColor.getcolor(c,'RGBA') if isinstance(c,str) else c
def doc(w,h,s=2,b=None):
 global im,D,W,H,S
 W,H,S=w,h,s
 im=Image.new('RGBA',(w*s,h*s),b);D=ImageDraw.Draw(im)
def pt(coords):return [round(x*S) for x in coords]
def poly(c,*q):D.polygon(pt(q),fill=c)
def rect(c,*q):D.rectangle(pt(q),fill=c)
def el(c,x,y,r,h=None):
 h=r if h is None else h;D.ellipse(pt((x-r,y-h,x+r,y+h)),fill=c)
def path(c,w,*q):D.line(pt(q),fill=c,width=round(S*w),joint='curve')
def arc(c,w,x,y,r,a=0,b=360):
 D.arc(pt((x-r,y-r,x+r,y+r)),a,b,fill=c,width=round(w*S))
def typeat(c,x,y,size,t,cn=False,a='mm',w=0,st=INK):
 D.text(pt((x,y)),t,font=ImageFont.truetype(str(family if cn else base/'Anton.ttf'),int(size*S)),fill=c,anchor=a,stroke_width=int(w*S),stroke_fill=st)
def star(c,x,y,n,r,q,angle=-90):
 v=[]
 for j in range(n*2):
  a=radians(j*180/n+angle);t=[r,q][j%2];v.extend((x+t*cos(a),y+t*sin(a)))
 poly(c,*v)
def check(c,x,y,w,h,num):
 for j in range(h):
  for i in range(num):
   if (j+i)%2==0:rect(c,x+w*i,y+w*j,x+w*i+w,y+w*j+w)
def spots(c,x,y,dx,dy,n,m,frac=0.15):
 for j in range(m):
  for i in range(n):
   el(c,x+dx*(i+0.5*(j%2)),y+dy*j,dx*(frac+(0.04-frac)*(i/n)))
def spray(c,x,y,rx,ry,count=80,rad=5):
 for j in range(count):
  rr=rd.uniform(.14,1)**2*rad
  el(c,rd.gauss(x,rx*.45),rd.gauss(y,ry*.45),rr,rr*rd.uniform(.5,1.4))
def brush(c,x,y,w,h,slope=0,fray=.08):
 def Y(t):return y+slope*t
 for i in range(100):
  a,b=rd.uniform(-fray,fray)*w,rd.uniform(1-fray,1+fray)*w
  j=rd.uniform(0,h);q=rd.uniform(-.05,.05)*h
  path(c,rd.uniform(.007,.048)*h,x+a,Y(a)+j,x+w*.33,Y(.33*w)+j+q,x+b,Y(b)+j)
 poly(c,x+w*.08,Y(w*.08)+h*.02,x+w*.95,Y(w*.95),x+w*.92,Y(w*.92)+h,x+w*.02,Y(w*.02)+h)
def bar(c,x,y,h,w):
 for i in range(52):
  a,b=rd.uniform(x,x+w),rd.choice([1,2,4]);rect(c,a,y,a+b,y+h)
def save(name,grain=0):
 out=im.resize((W,H),Image.Resampling.LANCZOS) if S!=1 else im
 if grain:
  a=np.array(out);n=np.random.default_rng(208).normal(0,grain,(H,W,1))
  a[:,:,:3]=np.clip(a[:,:,:3]+n,0,255);out=Image.fromarray(a)
 out.save(art/(name+'.png'))
def needle():
 doc(190,214)
 for col,w in [(INK,34),(P,21),(INK,6)]:
  path(col,w,150,39,132,124,53,171,31,181)
 el(INK,150,39,36);el(P,150,39,28);el(INK,150,39,20);el(C,150,39,10)
 poly(INK,4,173,50,143,77,183,32,207,10,195)
 poly(L,13,175,49,153,63,180,28,198)
 path(INK,5,31,168,46,189);el(P,15,194,6)
 save('Needle')
def record(i):
 doc(450,450,3);x=y=225; t=['#121628',C,'#46bbff','#95a4ff',L,'#ffbd30','#f5f879','#ff745b','#fa74b3','#c998ff'][i]
 el(INK,x,y,224);arc(P,4,x,y,219);arc('#242b43',6,x,y,212)
 for r in range(115,208,5):arc('#333650',1.4,x,y,r)
 for k in (0,180):
  for f,c in [(-13,K2),(-7,'#414965'),(-4,'#777c91'),(0,'#34394e'),(7,'#20273e'),(18,'#424861')]:
   for r in range(116,209,3):
    arc(c,1.9,x,y,r,k+f+35,k+f+40)
  arc(t,4,x,y,212,88+k,155+k);arc(P,3,x,y,207,110+k,129+k)
  arc(t,2,x,y,167,k+95,k+122)
 if i==0:
  el(C,x,y,116);el(INK,x,y,108);el(L,x,y,86);el(INK,x,y,16)
  for a in [0,120,240]:
   arc(L,10,x,y,198,a+1,a+26);arc(C,3,x,y,186,a+10,a+50)
  save('Platter');return
 el(INK,x,y,154);el(t,x,y,146);arc(P,4,x,y,150)
 arc(INK,3,x,y,134)
 for k in range(0,360,20):arc(INK,5,x,y,140,k,k+4)
 spots(INK,132,166,9,9,19,14,.20)
 # labels each have an individual silhouette
 if i==1:
  for j in [0,66]:
   el(INK,193+j,226,66);arc(P,6,193+j,226,55);el(t,193+j,226,28);el(INK,193+j,226,9)
  star(P,226,201,6,63,19,10);star(INK,226,201,6,37,11,10)
 elif i==2:
  for j in range(3):path(INK,14,118+j*12,302-j*49,327-j*12,302-j*49)
  for c,w in [(P,34),(INK,18)]:path(c,w,158,292,266,182,228,181,291,157,281,219,266,182)
 elif i==3:
  for j in [0,83]:
   poly(INK,118+j,226,235+j,153,219+j,293)
   poly(P,148+j,224,214+j,184,207+j,264)
  path(INK,10,166,143,210,126,256,128,294,152)
 elif i==4:
  poly(INK,130,264,224,120,322,227,275,220,277,271,218,281,210,229)
  poly(P,177,225,225,158,272,199,247,200,250,251,235,253,227,201)
  path(INK,16,186,298,288,284);path(INK,9,170,323,272,309)
 elif i==5:
  for c,w in [(INK,38),(P,9)]:
   path(c,w,143,278,291,250,167,232,283,204,167,182,286,160)
  path(INK,23,162,314,306,282);star(INK,143,158,4,35,12)
 elif i==6:
  poly(INK,128,201,149,168,199,196,244,197,327,160,304,229,258,258,161,259)
  path(P,12,139,196,172,225,207,226,288,204)
  for j in range(3):path(INK,10,172+j*7,272+j*20,285-j*21,272+j*20)
  star(INK,245,157,4,43,10)
 elif i==7:
  poly(INK,127,193,160,193,207,158,207,294,160,259,127,259)
  path(INK,13,245,152,227,208,256,214,219,302)
  for x0 in [266,298]:
   path(INK,15,x0,169,x0+25,215,x0,273)
 elif i==8:
  for j in range(3):
   a=j*120
   arc(INK,39,225,225,93,a,a+87)
   q=radians(a)
   poly(INK,*[u for dx,dy in [(62,9),(119,12),(119,-73)] for u in (225+cos(q)*dx-sin(q)*dy,225+sin(q)*dx+cos(q)*dy)])
  el(INK,x,y,37);el(P,x,y,21);el(INK,x,y,9)
 elif i==9:
  for j in range(3):
   path(INK,21,122+j*61,264,166+j*61,177)
  poly(INK,237,123,158,239,221,231,195,329,297,197,238,209,279,125)
  poly(P,248,146,193,223,236,215,220,285,272,212,225,222)
 typeat(P,224,399,15,'BB   /   0'+str(i)+'     •     STEREO',w=3)
 save('Disc%02d'%i,3)
def skies():
 doc(1920,1080,1,INK)
 for y in range(1080):
  u=sin(y*pi/1080);path((int(13+10*u),int(14+10*u),int(32+20*u)),1,0,y,1920,y)
 for j in range(120):
  a=rd.uniform(0,2*pi);rr=rd.uniform(520,960);dx,dy=cos(a),sin(a)
  poly('#1b1c36',1350+dx*rr,500+dy*rr,1350+dx*1800,500+dy*1800,1350+cos(a+.024)*1700,500+sin(a+.024)*1700)
 for j in range(50):
  x=rd.randrange(-150,1910);h=rd.randrange(620,970);w=rd.randrange(50,180)
  rect('#0a0c1b',x,h,x+w,1080);rect('#0a0c1b',x+w*.55,h-24,x+w*.9,h)
  if j%4==0:path('#0a0c1b',3,x+25,h,x+25,h-92,x+34,h-25)
  for y in range(h+11,1050,25):
   for t in range(x+9,x+w-12,18):
    if rd.random()<.36:rect('#282843',t,y,t+7,y+10)
 for j in range(0,1920,130):
  for i in range(0,1080,130):
   path('#28283e',1,j-4,i,j+4,i);path('#28283e',1,j,i-4,j,i+4)
 spots('#30314d',1,0,15,15,34,25,.32);spots('#30314d',1760,622,13,13,15,30,.35)
 brush('#1b1c35',-110,937,2160,102,-.03)
 for z in range(0,1920,14):path('#343753',2,z,1046,z,1046+(20 if z%70==0 else 6))
 for j in (29,1889):
  for i in (30,1050):
   arc('#74708d',1,j,i,10);path('#74708d',1,j-15,i,j+15,i);path('#74708d',1,j,i-15,j,i+15)
 save('Night',3)
def baseplates():
 for name,c in [('Sulfur',L),('Foil',P),('Signal',C),('Fire',R),('Marker',INK)]:
  doc(512,100);brush(c,25,9,465,82,-.006,.043);spray(c,455,78,55,18,28,3)
  for i in range(12):
   x=rd.uniform(50,500);path((0,0,0,0),1,x-30,rd.choice([11,81]),x+3,rd.choice([11,81]) if i<2 else 80)
  save(name,2)
 for st,c in [('Off','#373952'),('Hover',C),('On',L),('Press',P),('Lock','#24263c')]:
  doc(480,105)
  poly(INK,11,15,479,0,447,101,0,103)
  poly(c,31,10,474,0,439,89,8,102)
  poly(K if st!='Press' else '#394059',37,15,464,7,430,83,22,94)
  if st=='Lock':poly(INK,36,15,460,7,431,82,29,94)
  for j in range(3):poly(c,394+j*16,72,412+j*16,16,422+j*16,16,404+j*16,72)
  save('Switch'+st)
 doc(560,123)
 brush(L,67,93,389,12,-.028,.057)
 path(L,7,56,23,496,8,459,101,29,113,56,23)
 poly(INK,4,31,84,66,5,105);poly(L,3,41,69,66,3,95,16,70)
 poly(P,18,56,39,67,20,77)
 spray(L,450,99,50,15,39,4)
 save('Current')
 doc(520,660)
 poly(INK,17,16,518,0,510,647,1,660)
 poly('#60627b',9,13,509,3,497,638,1,647)
 poly(K,16,19,502,9,491,630,8,639)
 poly('#282a45',16,19,502,9,496,355,12,363)
 el('#16162b',253,196,160)
 spots('#424361',20,160,10,10,17,19,.36)
 path('#5b5b79',2,42,500,469,500)
 check('#6e708f',398,32,12,2,7)
 bar('#63657e',51,598,17,116)
 path('#606381',2,191,606,385,606);star(P,460,599,4,12,3)
 save('Sleeve',2)
 doc(520,660)
 path(L,10,12,16,507,6,496,636,6,644,12,16)
 brush(L,34,620,450,18,-.016,.075)
 poly(L,12,15,151,11,11,112)
 poly(INK,32,31,76,39,31,63)
 poly(L,493,638,392,639,497,549)
 spray(L,437,615,69,27,34,6)
 save('Picked')
 doc(512,200)
 poly(INK,10,10,512,0,501,190,0,200)
 poly('#484966',18,9,508,5,497,180,7,195)
 poly(K,24,14,503,12,492,175,14,189)
 spots(K2,30,37,8,8,18,18,.3)
 save('Board')
 doc(256,28)
 poly(P,6,1,255,1,251,27,1,27);save('Ramp')
 doc(64,64,1,INK);save('Stock')
 doc(284,48)
 for j in range(15):
  h=rd.randint(10,47)
  for t in range(0,h,8):rect(L,5+j*18,47-t-5,17+j*18,47-t)
 save('Meter')
if __name__=='__main__':
 rd.seed(543)
 for i in range(10):record(i)
 needle();skies();baseplates()
