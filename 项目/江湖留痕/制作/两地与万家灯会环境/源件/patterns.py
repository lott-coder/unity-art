"""栖灯渡 · 24 px/m 画材。所有字纹逐笔绘入，图集每格保留四像素扩边。"""
import numpy as np, random,math
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter
from pathlib import Path
import json
N=120; W=1024
random.seed(729);np.random.seed(450)
r=random.randrange;u=random.uniform;pick=random.choice
dest=Path('Paint');dest.mkdir(exist_ok=True)
sheet=Image.new("RGBA",(W,W));key={}
def noise(w,s):
 a=gaussian_filter(np.random.randn(N,N),w,mode='wrap')
 return a*s/a.std()
def begin(col=(255,255,255,255)):
 global g,d
 g=Image.new("RGBA",(N,N),col);d=ImageDraw.Draw(g)
def add(name,f=0):
 p=len(key);key[name]=p
 a=np.asarray(g).astype(float)
 if f:a[:,:,:3]+=(noise(.28,f)+noise(2,f)+noise(8,f))[:,:,None]
 a=np.pad(np.uint8(a.clip(0,255)),((4,4),(4,4),(0,0)),'edge')
 sheet.paste(Image.fromarray(a),(p%8*128,p//8*128))
def k(q):q=int(max(0,min(q,255)));return(q,q,q,255)
def h(x,y,x1,y1,q):d.line((x,y,x1,y1),k(q))
begin();add("silk")
for nam,dy,dx in [('slate',12,32),('stone',15,23),('plank',8,62),('beam',30,139),('brick',8,16),('char',10,36)]:
 begin(k(123 if nam in ['slate','stone'] else 91))
 for i in range(120//dy):
  y=i*dy;x=-r(1,45)
  while x<N:
   w=int(dx*u(.65,1.3));v=r(160,213)
   if nam in ['plank','beam','char']:
    d.rectangle((x,y,x+w-2,y+dy-2),k(v))
    for j in range(w*dy//10):
     xx=x+r(w);yy=y+r(dy-1);h(xx,yy,min(xx+r(1,15),x+w-1),yy,v+r(-30,13))
    if nam=='plank':
     d.point((x+2,y+2),k(80));d.point((x+2,y+5),k(80))
    if nam=='char':
     for j in range(5):
      xx=x+r(w);yy=y+r(dy)
      d.line((xx,yy,xx+4,yy,xx+6,yy+2,xx+11,yy+2),k(46),1)
   else:
    d.rounded_rectangle((x,y,x+w-2,y+dy-2),r(1,4),k(v))
    for j in range(w*dy//19):
     xx=x+r(2,w-2);yy=y+r(1,dy-1);h(xx,yy,xx+r(1,5),yy,v+r(-20,20))
    if r(6)==0 and nam!='slate':
     xx=x+w//2;d.line((xx,y,xx-3,y+4,xx+1,y+4,xx-1,y+6),k(120))
   h(x+1,y+dy-2,x+w-4,y+dy-2,v-28);h(x+1,y,x+w-4,y,v+33)
   x+=w
 add(nam,5 if nam!='char' else 13)
begin(k(68))
for x in range(0,120,8):
 for y in range(-8,120,10):
  v=r(135,184)
  d.rectangle((x,y,x+7,y+8),k(v))
  for i,a in enumerate([12,50,21,-21,-31,-22,-5,-65]):h(x+i,y,x+i,y+8,v+a)
  h(x,y+8,x+2,y+8,v+60);h(x+3,y+7,x+5,y+7,v+35)
  d.point((x+1,y+1),k(v+75))
add('tile',4)
for name in ['earth','sand','lime','moss','coal']:
 begin(k(178))
 for i in range(650 if name!='lime' else 120):
  x=r(N);y=r(N);v=r(100,220);w=r(1,7)
  h(x,y,x+w,y,v);h(x,y+1,x+w//2,y+1,v-12)
  if name=='sand' and i%14==0:
   d.ellipse((x,y,x+w+1,y+2),k(95));h(x+1,y,x+w-1,y,225)
 add(name,7 if name=='sand' else 8 if name=='lime' else 12)
begin(k(164))
for i in range(0,120,4):
 h(0,i,120,i,102)
 for j in range((i//4%2)*6,120,12):h(j,i,j,i+4,119)
add('reed',6)
begin()
for x in range(0,120,10):
 for y in range(0,120,20):
  d.rectangle((x,y,x+9,y+19),k(r(175,245)),k(24))
  for n in [3,5,15,17]:h(x,y+n,x+10,y+n,30)
  h(x+5,y,x+5,y+5,38);h(x+5,y+15,x+5,y+20,38)
add('window',7)
begin(k(166))
for j in (2,6,10,109,113,117):h(0,j,120,j,227)
for j in range(0,120,12):
 d.polygon([(j,2),(j+6,9),(j+12,2)],k(246));d.polygon([(j,118),(j+6,111),(j+12,118)],k(240))
 h(j,12,j,108,140)
add("cloth",4)
for gname in ['lamp','name']:
 begin(k(242))
 for i in range(0,120,8):h(0,i,119,i,201)
 for i in [0,3,5,115,117,119]:h(0,i,119,i,109)
 if gname=='name':
  for x in [6,113]:h(x,4,x,115,156)
  def ink(coords,w=5):d.line(coords,fill=k(17),width=w,joint='curve')
  ink([28,12,39,18]);ink([21,25,32,31]);ink([35,34,26,51],6)
  ink([46,17,44,29]);ink([46,21,90,19,85,27])
  ink([66,10,64,28,57,43,42,52],6);ink([69,27,68,47,72,51,91,50,93,41],5)
  ink([28,64,27,95]);ink([27,66,47,64,46,93,28,94]);ink([26,79,46,78],4)
  ink([55,66,90,63,86,75,77,73]);ink([70,65,66,73,54,80],4)
  ink([56,82,56,97]);ink([56,84,86,82,85,95,56,95])
  for i in range(4):ink([31+i*18,100,24+i*22,109])
  d.rectangle((96,88,106,102),(174,28,17,255))
 add(gname,2)
glyphs={'tea':[[4,7,27,6],[10,3,11,10],[22,2,20,10],[16,9,10,15,3,18],[15,11,22,15,29,16],[8,20,23,19],[16,16,16,29],[11,23,5,28],[21,23,27,27]],'wine':[[5,4,10,7],[3,12,8,14],[9,17,4,27],[12,5,29,4],[13,10,13,29],[12,11,28,10,27,28,13,28],[18,5,18,15,14,19],[23,5,23,17,27,17],[13,22,26,21]],'crossing':[[3,5,8,8],[2,12,7,14],[8,17,3,28],[17,2,21,5],[29,6,13,7,12,19,9,27],[13,12,29,11],[18,8,18,16,24,16,24,8],[14,20,26,19,21,25,13,29],[16,20,21,25,29,28]],'martial':[[8,4,15,4],[4,11,28,10],[19,2,20,14,23,22,28,28,29,21],[23,3,27,6],[8,17,8,25],[13,11,13,24],[13,17,18,16],[3,27,20,23]]}
for name,seq in glyphs.items():
 begin((0,0,0,0))
 for c in seq:
  d.line([i*3.5+3 for i in c],fill='white',width=9,joint='curve')
  d.polygon([(c[-2]*3.5-3,c[-1]*3.5+3),(c[-2]*3.5+10,c[-1]*3.5),(c[-2]*3.5+3,c[-1]*3.5+7)],'white')
 add(name)
for j in range(3):
 begin((0,0,0,0))
 for i in range(125):
  a=u(0,math.tau);b=u(0,1)**.5*44;X=60+math.sin(a)*b;Y=60+math.cos(a)*b
  v=int(150+(60-Y)*1.05+u(-25,26))
  for z in range(46):
   x=round(X+u(-9,9));y=round(Y+u(-7,8));w=r(1,6)
   d.polygon([(x-w,y),(x,y-2),(x+w,y-1),(x,y+1)],k(v+r(-20,35)))
 add('leaf'+str(j),6)
for name in ['willow','marsh','bamboo']:
 begin((0,0,0,0))
 for i in range(14):
  x=r(7,110);y=0 if name=='willow' else 120;m=r(25,112);dx=u(-15,15)
  path=[(round(x+dx*(j/m)**2),y+j*(1 if name=='willow' else -1)) for j in range(m)]
  d.line(path,k(113),2)
  for j in range(3,len(path),4 if name=='willow' else 9):
   a,b=path[j];q=pick([-1,1]);s=4 if name=='willow' else 9
   d.polygon([(a,b),(a+s*q,b-1),(a+s*q*2,b+s*(1 if name=='willow' else -1)),(a+2*q,b+3)],k(r(135,235)))
  if name=='marsh':d.line(path[-13:],k(230),4)
 add(name)
begin((0,0,0,0))
for R in (37,41,48,54):d.ellipse((60-R,60-R,60+R,60+R),outline='white',width=2)
for a in range(0,360,45):
 for i in [43,45,47]:d.arc((60-i,60-i,60+i,60+i),a,a+31,'white',1)
add('round')
begin((0,0,0,0))
for y in range(N):
 for x in range(N):
  l=math.hypot(x-59.5,y-59.5)/59.5;v=max(0,1-l)**3;d.point((x,y),(255,255,255,int(v*255)))
add('glow')
begin((0,0,0,0))
for i in range(660):
 x=r(120);y=r(10,119)
 if r(120)>y:continue
 h(x,y,x+r(1,9),y,r(62,161))
add('ash')
begin((0,0,0,0))
for i in range(10):
 x=i*12;y=r(75,120);d.polygon([(x,0),(x+12,0),(x+12,y-15),(x+7,y-7),(x+4,y-21),(x,y)],k(r(146,212)))
add("torn",10)
for j in range(3):
 begin((0,0,0,0))
 for i in range(235):
  x=r(2,117);y=r(2,111)
  if y>15+22*math.sin(x*.12)+u(0,55):continue
  d.line((x,y,x+2,y+5),k(82))
  for z in range(r(3,7)):
   a=x+r(-3,4);b=y+r(-2,6)
   d.polygon([(a-3,b),(a,b-3),(a+3,b-1),(a+1,b+3)],k(r(100,244)))
 add('vine'+str(j),3)
begin((0,0,0,0))
for i in range(48):
 x=r(N);y=r(N)
 d.line((x,y,x+r(1,13),y),k(r(129,225)),r(1,3))
add('fleck')
# New hand-drawn plates
def mark(path,width=6,c=29):
 d.line(path,k(c),width=width,joint='curve')
 for a in [0,len(path)-2]:
  X=path[a];Y=path[a+1]
  d.polygon([(X-4,Y),(X+width,Y-5),(X+1,Y+4)],k(c))
begin(k(247))
for j in range(0,120,8):h(0,j,119,j,222)
for j in [3,7,112,116]:h(j,0,j,119,146)
for a in [[23,28,22,77],[43,14,43,60,39,84,23,104],[56,26,98,21,96,93],[54,63,92,58],[50,99,96,91]]:mark(a,8)
d.rectangle((75,99,89,114),(178,15,16,255));mark([80,101,80,110,86,107],2,198)
add('home',2)
begin(k(224));d.rectangle((3,4,117,116),outline=k(123),width=3)
for a in [[3,10,58,65,117,10],[2,113,48,57],[72,57,117,113]]:mark(a,3,125)
d.ellipse((48,50,72,77),(184,46,25,255));d.ellipse((53,55,68,72),outline=(255,157,65),width=2)
add('letter',3)
for label,paths in [('little',[[52,6,51,36,43,34],[37,16,28,28],[66,17,76,26],[32,51,74,50],[50,44,49,57],[38,62,61,61,66,86,30,90],[41,66,37,83],[34,74,56,74],[41,83,59,83],[48,92,27,101],[57,93,73,100]]),('child',[[41,9,38,34,29,44],[66,9,65,37,83,35],[38,55,68,55,67,72,36,74,37,55],[51,74,49,93,31,105],[61,73,62,101,79,101,82,95]]),('spring',[[55,9,53,33,45,32],[38,15,28,29],[66,15,78,28],[33,51,79,50],[37,60,75,59],[29,69,84,67],[57,45,50,66,30,82],[62,67,82,78],[42,79,67,79,67,103,43,103,43,79],[44,91,66,91]])]:
 begin(k(246))
 for x in [6,10,108,112]:h(x,0,x,119,153)
 for path in paths:mark(path,4,33)
 add(label,3)
begin((0,0,0,0))
for a in [[8,15,46,12,39,55],[16,25,12,62,49,60,43,96,31,89],[4,81,35,73],[54,12,109,10,88,28,57,41],[60,16,83,32,111,41],[57,54,107,53],[82,43,82,110],[58,77,106,75]]:mark(a,7,255)
add('post')
begin(k(180))
for y in range(0,120,20):
 for x in range(0,120,30):
  for a in [12,8,4]:d.arc((x-a+14,y-a+7,x+a+14,y+a+7),0,180,k(239),2)
  d.point((x+14,y+5),k(255))
for j in (1,4,115,118):h(0,j,119,j,248)
add('wave')
begin(k(174))
for i in range(120):
 for y in range(120):
  d.point((i,y),k(162+math.sin(i*.276)*27+math.sin(i*.04)*14+u(-6,6)))
for i in [5,10,103,111]:h(0,i,119,i,237)
for j in range(8):
 d.polygon([(j*15,105),(j*15+8,111),(j*15+15,105)],k(230))
add('curtain')
begin(k(156))
for j in range(50):
 x=r(120);y=r(120)
 for i in range(6):h(x,y+i*2,x+r(4,28),y+i*2+r(-1,1),r(107,188))
add('cliff',10)
begin((0,0,0,0))
for j in range(9):
 for i in range(42):
  a=i*.023;X=59+int((i-r(8))*math.sin(j*math.tau/9));Y=60+int((i-r(13))*math.cos(j*math.tau/9))
  d.ellipse((X-5,Y-4,X+5,Y+5),k(145+i*2))
d.ellipse((43,43,77,77),k(126));d.ellipse((51,51,69,69),k(255))
add('bloom',3)
begin((0,0,0,0))
for j in range(30):
 x=r(0,120);y=r(20,95)
 for i in range(5):
  a=x+r(-6,6);b=y+r(-8,8)
  h(a,b,a+r(1,15),b,r(60,198))
add('lost')
# A household name handwritten on each of the two sides of the pass.
for label,strokes in {
 'seven':[[24,78,94,67],[45,52,46,99,50,104,84,102,89,91]],
 'stoneName':[[22,55,98,53],[56,55,45,72,21,86],[45,75,45,105],[44,75,89,73,87,102,46,103]],
 'river':[[27,55,38,61],[20,70,33,75],[34,84,23,105],[49,59,89,57],[68,60,67,99],[39,101,99,98]],
 'bean':[[23,54,96,53],[36,64,39,79,82,77,83,63,36,64],[40,85,48,94],[80,83,69,96],[22,102,97,99]],
 'rain':[[20,55,98,53],[28,67,27,105],[28,66,92,63,91,104,83,101],[60,55,59,102],[38,74,46,78],[72,73,81,77],[37,88,46,93],[70,86,79,90]],
 'boat':[[61,48,50,59],[33,104,44,88,45,60,84,58,82,106,72,102],[58,67,67,73],[24,82,98,79],[55,89,65,94]],
 'mountain':[[61,50,60,95],[25,68,26,98,94,95],[95,66,94,102]],
 'moon':[[26,106,38,90,38,56,86,53,85,105,74,101],[38,70,84,68],[39,85,83,83]]}.items():
 begin(k(247))
 for x in [6,10,108,112]:h(x,0,x,119,153)
 for path in [[58,6,57,39,48,35],[38,16,21,32],[78,15,95,27]]+strokes:
  d.line(path,k(29),width=5,joint='curve')
  X,Y=path[0:2];d.polygon([(X-3,Y),(X+3,Y-2),(X+3,Y+2)],k(34))
 add(label,3)
sheet.save(dest/'Wuzhen.png')
(dest/'atlas.json').write_text(json.dumps(key))
