from PIL import Image,ImageDraw,ImageFilter,ImageFont,ImageChops,ImageColor
import os, math, numpy as np,random,aggdraw
from math import cos,sin,pi,atan2,dist
from pathlib import Path
os.chdir(Path(__file__).resolve().parents[1]);root=Path('Paint')
R=random.Random(76); rand=R.uniform; rng=np.random.default_rng(474)
ink='#173340'; fir='#1d5356';jade='#35837a'; celery='#a6c795';gold='#f7c16e';pale='#fff2ca';beige='#f5dfae';wood='#783e2e';red='#b5382b';apricot='#f37751';pink='#ffbc9c';sky='#8eccc7'
def new(w,h,s=2):
 global im,d,S,W,H
 W,H,S=w,h,s
 im=Image.new('RGBA',(int(w*s),int(h*s)));d=ImageDraw.Draw(im)
def pts(p):return [(round(x*S),round(y*S)) for x,y in p]
def poly(p,c):d.polygon(pts(p),fill=c)
def line(p,c,l=1):d.line(pts(p),c,max(1,round(l*S)),joint='curve')
def ellipse(x,y,a,b,c,o=None,w=1):
 d.ellipse(pts([(x-a,y-b),(x+a,y+b)]),fill=c,outline=o,width=max(1,round(w*S)))
def dot(x,y,r,c,o=None,w=1):ellipse(x,y,r,r,c,o,w)
def rect(x,y,w,h,r,c,o=None,l=1):
 d.rounded_rectangle(pts([(x,y),(x+w,y+h)]),round(r*S),c,o,width=round(l*S))
def bez(p,m=24):
 a,b,c,e=np.array(p)
 return [(a*(1-t)**3+3*b*t*(1-t)**2+3*c*t*t*(1-t)+e*t**3).tolist() for t in np.linspace(0,1,m)]
def curve(p,c,w):line(bez(p),c,w)
def loop(x,y,r,n=12,a=0):return [(x+r*cos(i*2*pi/n+a),y+r*sin(i*2*pi/n+a)) for i in range(n)]
def star(x,y,r,c,n=4):
 poly([(x+cos(k*pi/n)*r*(.31 if k%2 else 1),y+sin(k*pi/n)*r*(.31 if k%2 else 1)) for k in range(n*2)],c)
def dash(p,c,w=2,st=6,span=11):
 for a,b in zip(p,p[1:]):
  length=dist(a,b)
  for j in range(int(length/span)):
   f=lambda v:tuple(o+(t-o)*(j*span+v)/length for o,t in zip(a,b))
   line([f(0),f(st)],c,w)
def finish(name,tex=0,drop=0,mat='',output=True):
 global im
 a=im.resize((W,H),Image.Resampling.LANCZOS) if S!=1 else im.copy()
 if tex:
  h,w=H,W
  y,x=np.mgrid[:h,:w]
  noise=lambda f:np.array(Image.fromarray(rng.integers(0,255,(max(2,h//f),max(2,w//f)),dtype='uint8')).resize((w,h)),float)/128-1
  v=rng.normal(0,tex*.63,(h,w))+noise(9)*tex*.6+noise(45)*tex*.85
  if mat=='cloth':v+=tex*(np.sin(.92*x+1.5*y)*.5+np.sin(-2*x+1.2*y)*.45)+np.sin(y/34)*3
  if mat=='wood':v+=tex*(np.sin(y*.54+np.sin(x/36)*.75)+.4*np.sin(y*2+np.sin(x/22)))+7*np.cos(2*pi*y/h)
  if mat=='paper':v+=6*np.cos(x*6.28/w+3)+5*np.sin(y*3.14/h)
  z=np.asarray(a).copy();z[:,:,:3]=(z[:,:,:3]+v[:,:,None]).clip(0,255);a=Image.fromarray(z)
 if drop:
  m=Image.new('RGBA',a.size,(34,17,18,0));m.putalpha(a.getchannel('A').filter(ImageFilter.GaussianBlur(drop)).point(lambda v:v*.62));b=Image.new('RGBA',a.size);b.alpha_composite(m,(0,round(drop*.8)));b.alpha_composite(a);a=b
 if output:a.save(root/(name+'.png'))
 return a
def leaf(x,y,r,w,ang,col,shine,vein):
 f=lambda a,b:(x+r*a*cos(ang)-b*w*sin(ang),y+r*a*sin(ang)+b*w*cos(ang))
 p=bez([f(0,0),f(.2,-.78),f(.69,-.88),f(1,0)],14)
 q=bez([f(1,0),f(.57,.57),f(.36,.85),f(0,0)],14)
 poly(p+q,col);poly(p+[f(.25,0)],shine);line([f(.08,0),f(.8,0)],vein,w*.075)
def bloom(x,y,r,a=0,light=False):
 for i in range(5):
  v=i*2*pi/5+a
  f=lambda u,t:(x+r*(u*cos(v)-t*sin(v)),y+r*(u*sin(v)+t*cos(v)))
  p=bez([f(0,0),f(.12,-.58),f(1.18,-.66),f(.94,0)],14)+bez([f(.94,0),f(1.06,.56),f(.22,.51),f(0,0)],16)
  poly(p,'#f1af93' if light else '#c54031')
  poly([(u,vv-r*.09) for u,vv in p],('#fff7d9' if i%2 else '#ffe6c5') if light else ('#ff8a62' if i%2 else '#f96c52'))
  for j in [-1,0,1]:line([f(.12,0),f(.55,j*.16)],'#ff9375' if light else '#d34737',r*.027)
 dot(x,y,r*.23,'#c63d20')
 for u,v in loop(x,y,r*.32,10,a):
  line([(x,y),(u,v)],gold,r*.035);dot(u,v,r*.052,pale)
 dot(x,y,r*.15,gold);dot(x-r*.04,y-r*.05,r*.066,pale)
def twig(x,y,x2,y2,w):
 p=bez([(x,y),((x+x2)/2,y-9),(x2-32,y2+4),(x2,y2)])
 for j,(a,b) in enumerate(zip(p,p[1:])):
  l=w*(1-j/27);line([a,b],'#523439',l);line([(a[0],a[1]-l*.2),(b[0],b[1]-l*.2)],'#b2744b',l*.35)
def sprig():
 new(620,244)
 for v in [(6,183,288,85,18),(220,94,441,134,9),(278,90,483,42,8),(45,174,179,199,8),(447,45,554,57,5),(491,53,593,24,4),(308,110,373,187,5),(91,153,163,46,8),(172,114,269,27,6)]:twig(*v)
 for x,y,r,v in [(60,180,80,-1.59),(120,110,75,-2.64),(273,91,72,-1.29),(199,124,61,.94),(359,79,79,-.82),(388,85,48,.14),(476,54,55,.62),(549,44,43,-.87),(169,90,58,-1.7),(105,181,48,1.27),(316,115,67,1.45),(387,132,62,.65),(158,181,60,.37),(244,38,42,2.98)]:
  leaf(x,y,r,r*.44,v,fir,jade,'#ddc47b')
 for x,y,r in [(159,72,33),(118,158,46),(198,119,26),(268,89,53),(332,114,26),(381,72,37),(497,52,30),(452,129,16),(368,183,24),(554,52,17),(180,196,21),(598,22,11),(256,30,13),(66,148,16)]:
  bloom(x,y,r,rand(0,6),r in [53,26,24,30,21,11])
 finish('Bough',6,4)
 new(108,108);bloom(54,55,46,-.51);finish('Bloom',4,3)
 new(72,56);leaf(9,44,58,32,-.57,'#ff8669','#ffd6ac','#ed6056');finish('Petal',3)
 new(88,256)
 for j in range(12):
  line([(43,132),(21+j*4,223+R.randrange(16))],[red,'#e16042','#963029',apricot][j%4],4)
 line([(44,0),(44,141)],wood,7);line([(42,0),(42,137)],gold,2)
 for y,r,c in [(64,7,gold),(87,14,jade),(104,7,gold),(126,19,red),(140,16,gold)]:
  dot(44,y,r,c,wood,2);dot(40,y-4,r*.28,pale)
 for i in range(3):line([(26,143+4*i),(61,143+4*i)],gold,3)
 finish('Tassel',5,3)
def fabric():
 new(520,1130)
 def flap(b,c):
  p=[(24+b,0),(496-b,0),(496-b,1008-b),(464-b,1008-b),(436-b,1038-b),(260,1099-b),(84+b,1038-b),(56+b,1008-b),(24+b,1008-b),(24+b,0)];poly(p,c);return p
 for b,c in [(0,wood),(4,gold),(9,'#181f2e'),(14,red),(20,apricot),(22,ink),(27,'#476968'),(29,'#193e48')]:flap(b,c)
 dash(flap(36,'#193e48'),'#d9ab6f',2,7,13)
 for x in [42,478]:
  for j in range(42):
   y=20+j*24;poly([(x,y-9),(x-6,y),(x,y+9),(x+6,y)],'#c24e36');dot(x,y,2,gold)
 for x,y in [(260,1036),(208,1018),(312,1018)]:star(x,y,15 if x==260 else 8,gold)
 finish('Pendant',8,12,'cloth')
 new(1720,916,1)
 for n,c in enumerate(['#341f28','#653326','#d19350',ink,'#265759']):
  b=28+n*5;rect(b,b,1720-2*b,916-2*b,35-n*3,c)
 dash([(60,60),(1660,60),(1660,856),(60,856),(60,60)],gold,2,9,15)
 for j in range(5):
  x=70+j*4;y=70-j*2
  rect(x,y,1720-2*x,916-2*y,19,['#532832','#b47d51','#c49a63','#e9bc7b','#f6e4bf'][j],wood,1)
 for i in range(2):
  a=86+i*774;b=860+i*774
  for x in range(a,b):
   t=(x-a)/774
   if i:t=1-t
   v=int(8*(1-t)**12+54*t**25-5*sin(t*pi))
   line([(x,63+4*sin(t*pi)),(x,850-7*sin(t*pi))],(247-v,228-v,188-v,255),1)
  for j in range(65):
   x=rand(a+25,b-27);y=rand(97,805);line([(x,y),(x+rand(-10,10),y+rand(-4,5))],'#e8cd99',1)
  for x in [a+25,b-25]:
   for y in [90,820]:
    star(x,y,9,'#ae7140')
  for y in [90,820]:line([(a+40,y),(b-40,y)],'#cdaa73',2)
 for j in range(8):
  y=139+j*91
  for x in [846,874]:dot(x,y,6,wood)
  line([(846,y),(874,y)],'#773424',6);line([(846,y-2),(874,y-2)],apricot,2)
 finish('Book',4.3,14)
 for name,w,h in [('Leaf',972,798),('Slip',920,506),('Letter',1240,734)]:
  new(w,h,1)
  for j,c in enumerate([wood,'#c59559',ink,fir,wood,'#d7a976',beige,'#ffedc8']):
   b=24+j*4;rect(b,b,w-2*b,h-2*b,27-j,c)
  b=69;rect(b,b,w-2*b,h-2*b,11,None,'#bb854c',2)
  for x in [b,w-b]:
   for y in [b,h-b]:dot(x,y,14,beige);star(x,y,15,'#b56639')
  finish(name,4,11,'paper')
 new(540,32)
 for a,b in [(1,245),(295,539)]:
  poly([(a,16),((a+b)/2,14),(b,16),((a+b)/2,18)],'#bd8b52')
 for x in [241,299]:star(x,16,5,'#b56738')
 bloom(270,17,14,.52);finish('Rule',3)
 new(530,130)
 for j,c in enumerate(['#391f20','#c87c42','#ffce7c','#8c412b','#9b492e']):
  rect(14+j*4,14+j*4,502-8*j,102-8*j,22-2*j,c)
 for x in [43,487]:dot(x,65,8,wood,gold,2)
 finish('Wood',6,5,'wood')
def buttons():
 for name,col in [('Pine','#245456'),('Vermilion','#a53c29'),('Night','#163544'),('Leaflet','#375e62')]:
  for mode in ['Rest','Focus','Press','Off','Hover']:
   new(320,90)
   k=4 if mode=='Press' else 0
   high=mode in ['Hover','Focus'];c={'Focus':'#9e3525','Hover':'#276967','Press':'#61262a','Off':'#565853'}.get(mode,col)
   for n,cc in enumerate([wood if mode!='Off' else '#454446',pale if high else '#c6985e',c]):
    a=5+n*3;y=a+k
    p=[(a+16,y),(320-a-16,y),(320-a-5,y+13),(320-a,45+k),(320-a-5,76-a+k),(320-a-16,87-a+k),(a+16,87-a+k),(a+5,76-a+k),(a,45+k),(a+5,y+13)]
    poly(p,cc)
   if high:
    for x in [29,291]:star(x,44,12,pale);dot(x,44,3,apricot)
    dash([(44,17),(276,17)],gold,1.7,6,10);dash([(44,70),(276,70)],gold,1.7,6,10)
   elif mode=='Off':line([(20,27),(35,60)],'#bbb09d',3);line([(285,27),(300,60)],'#bbb09d',3)
   elif mode=='Press':
    for x in [25,295]:dot(x,49,5,gold)
   else:
    for x in [24,296]:poly(loop(x,44,5,4),gold)
   finish(name+mode,5,2,'cloth')
 for name,c in [('Ink',ink),('Dark','#102032'),('Blank','#eacfa0'),('Mint','#a9c4ab'),('Health','#e25339'),('Tea','#feaf35'),('Verdure','#77ce90'),('Frost','#79cad8'),('Thin','#b7824f'),('Ivory','#ffefbb')]:
  new(128,48)
  rect(1,1,126,46,12,c)
  if name in ('Health','Tea','Verdure','Frost'):
   line([(12,8),(116,8)],'#ffe4aa',3);line([(14,41),(114,41)],wood,2)
  finish(name,4)
 new(124,56);rect(1,1,122,54,13,'#391e23');rect(2,2,120,49,12,gold);rect(4,4,116,44,10,pale);finish('Key',3)
 new(128,64);rect(1,1,126,62,14,None,red,4);rect(7,7,114,50,10,None,'#ba733c',2);finish('Mark',4)
 new(32,32);rect(0,0,32,32,0,'#ffffff');finish('Wash')
if __name__=='__main__':sprig();fabric();buttons()

