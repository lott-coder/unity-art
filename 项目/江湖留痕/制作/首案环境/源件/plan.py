from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import math,random
random.seed(10)
out=Path('../预览')
im=Image.new('RGB',(1312,860),'#102032');d=ImageDraw.Draw(im)
def text(x,y,s,c='#f1d5a0',size=18,a='lm'):
 d.text((x,y),s,c,font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',size),anchor=a)
def poly(v,c):d.polygon(v,c)
def box(b,c):d.rectangle(b,c)
def line(v,c,w=2):d.line(v,c,w)
text(35,35,'栖灯渡   /   南向北看     ·     格宽 2 米',size=24)
text(835,35,'南北剖面    x = 3',size=23)
def p(x,z):return (421+x*16,280-z*16)
def rect(x,z,r,k,c):box((*p(x,k),*p(r,z)),c)
rect(-24,-15,24,12,'#16384a')
rect(-21,-7,21,10,'#546670')
rect(-21,-7,-10,2.5,'#837364')
rect(-4,-7,7,5,'#788184')
rect(1.2,-14,4.8,-7,'#956451')
rect(-10,5.35,10,8.9,'#244251')
rect(-10,10,10,12,'#172636')
rect(10,-4.5,20,4.5,'#8d5445')
for x in range(-22,24,2):line([p(x,-15),p(x,12)],'#445465',1)
for z in range(-14,13,2):line([p(-24,z),p(24,z)],'#445465',1)
for x,z,r,k in [(-15,-2,4.7,3.7),(15,0,4.7,4.2)]:
 d.rectangle((*p(x-r,z+k),*p(x+r,z-k)),outline='#e5ce9c',width=2)
for x,z,s in [(-15,-2,'浅滩'),(15,0,'擂台'),(3,-11,'渡'),(0,0,'长街'),(-4,3,'摊市'),(14,7,'茶楼'),(-15,6,'柳岸')]:text(*p(x,z),s,'#fff6d7',17,'mm')
for x,z in [(-7,7),(0,7),(7,7),(1.4,-4.3),(3,-13)]:
 a,b=p(x,z);d.ellipse((a-6,b-6,a+6,b+6),'#ffbc67')
line([p(3,-14),p(3,12)],'#faad6c',1)
for x,z in [(10,4.5),(-10,5.35),(1.25,-7)]:text(*p(x+.2,z+.45),f'{x:g} / {z:g}','white',12)
for b,title in [(247,'北檐  3.62 → 4.18 → 3.64'),(490,'半沉客船    甲板 15.6 × 10 净空')]:
 text(836,b-155,title,size=18)
line([(836,226),(1275,226)],'#398198')
poly([(836,215),(940,215),(1050,215),(1098,204),(1280,204),(1280,225),(940,225),(836,220)],'#837364')
for x in (852,897,936):box((x,209,x+5,240),'#b48556')
box((1126,173,1180,204),'#965c40')
line([(1126,173),(1154,163),(1180,173)],'#9cc7cb',5)
box((1205,135,1267,204),'#895949')
line([(1195,138),(1234,119),(1277,138)],'#74a3af',7)
line([(890,115),(1063,215)],'#ffbd7b',1)
for x,y in ((1050,215),(1154,163)):
 d.ellipse((x-3,y-25,x+3,y-19),'#fff1b8');line([(x,y-19),(x,y)],'#fff1b8',4)
text(845,270,'水位 0  /  桥 0.73  /  长街 0.75  /  北市 1.40',size=15)
poly([(839,430),(890,362),(1216,362),(1280,390),(1287,466),(1240,501),(893,501)],'#654644')
box((931,377,1192,492),'#ac8767')
line([(920,359),(886,322)],'#edaa67',6)
text(1060,431,'群战    y = 1','#2b2332',18,'mm')
for k in [0,1]:
 a=35+k*633;y=796
 box((a,y-244,a+608,y+22),'#243b56')
 for i in range(630):
  x=random.randrange(a,a+598);f=random.randrange(y-110,y+20)
  line([(x,f),(x+random.randrange(1,10),f)],random.choice(['#2b525d','#29465b','#396271']),1)
 for j in reversed(range(2)):
  for n in range(5):
   x=a+66+119*n;Y=y-95-42*j-((37 if n==1 else 0) if k else (46 if n==2 else 0))*j
   box((x-56,Y-41,x+56,Y),'#482e35' if j==0 else '#29354a')
   for i in range(8):box((x-50+i*13,Y-33,x-43+i*13,Y-13),random.choice(['#cd7545','#f7ca80','#653740','#80504a']) if j==0 else '#4b4e62')
   poly([(x-63,Y-42),(x-56,Y-57),(x-45,Y-53),(x-17,Y-67),(x+21,Y-67),(x+45,Y-53),(x+56,Y-57),(x+62,Y-42)],'#101c2d' if j==0 else '#1a2b42')
   line([(x-57,Y-55),(x-34,Y-46),(x+37,Y-46),(x+56,Y-55)],'#41667a',2)
   if not j and n in (1,2,3):d.ellipse((x-4,Y-82,x+4,Y-70),'#ffca70')
 x=a+(369 if k else 302)
 poly([(x-27,y-94),(x+20,y-94),(x+33,y-26),(x-49,y-26)],'#71473e')
 line([(x-35,y-41),(x-35,y-85),(x-9,y-85)],'#1e1e2e',5)
 box((x-22,y-83,x-9,y-66),'#fff5c4')
 for i in range(14):
  q=x-29+random.randrange(-5,5);line([(q,y-23+i*3),(q+random.randrange(6,29),y-23+i*3)],random.choice(['#ecac63','#905850','#de7347']),2)
 text(a+6,y+44,['中轴     远楼与灯重叠','错位     渡口引向三灯，楼阁偏西'][k],size=15)
im.save(out/'plan.png')
