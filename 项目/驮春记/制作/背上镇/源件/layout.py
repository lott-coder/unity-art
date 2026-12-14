from PIL import Image,ImageDraw,ImageFont
from math import *
I=Image.new('RGB',(1800,1140),'#f9efd9');d=ImageDraw.Draw(I)
ink='#303850';fur='#344659';blue='#52747d';white='#fff4df';red='#ce5342';gold='#efac45';mint='#46a697'
def t(x,y,s,n=22,c=ink):d.text((x,y),s,c,ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',n))
def oval(x,y,a,b,c):d.ellipse((x-a,y-b,x+a,y+b),c)
def line(p,c=ink,w=3):d.line(p,c,w,joint='curve')
def poly(p,c):d.polygon(p,c)
t(40,20,'驮春记    /    满满与背上镇      01',38); t(45,82,'厚耳、短鼻、云眉与绣鞍      ·      初醒时头先抬，前足后撑，镇面保持水平',21)
def beast(x,y,S,a=0,p=0):
 def u(w,h,z):
  return x+(w*cos(a)-z*sin(a))*S,y-(h*cos(p)-(w*sin(a)+z*cos(a))*sin(p))*S
 def e(w,h,z,r,b,k,c):oval(*u(w,h,z),sqrt((r*cos(a))**2+(k*sin(a))**2)*S,b*S,c)
 def l(points,c,w):line([u(*v) for v in points],c,max(1,int(w*S)))
 def face():
  for s in [-1,1]:
   e(s*7,1,15,3,5,2,white);e(s*7,1,15,2.65,4.6,1.8,ink);e(s*7,1.2,16,1.9,3.6,.8,red)
  e(0,-8,16.5,9,7.3,9,fur)
  if cos(a)>.3:
   for s in [-1,1]:
    e(s*5.5,-9,22,3.1,3.6,2,blue)
    e(s*5.3,-7,23.4,1.35,1.5,.65,ink);e(s*5.3,-7.3,23.7,.85,.7,.38,gold);e(s*5.6,-6.5,24,.4,.4,.2,white)
    l([(s*3,-5.5,24),(s*5,-4.5,23),(s*6.7,-5,22)],white,.8)
   for j in range(5):
    q=2*pi*j/5;e(1.2*sin(q),-4+cos(q),24,.65,.65,.5,red)
  else:e(6,-7,23,1,1,1,ink)
  l([(0,-9,23),(0,-9,25),(0,-11,27),(0,-12,27)],blue,5)
  e(0,-12,27,2.3,1.45,1.75,'#c87f65')
  if a<2:
   for s in [-1,1]:e(s*.9,-12,28,.48,.4,.3,ink)
 if a>2:face()
 for s in [-1,1]:
  for j in [-10,10]:e(s*9,-13,j,3.5,4,4,ink)
 e(0,-9,-1,14,8.4,19,fur);e(0,-6,-1,14,5.4,18,blue)
 for h,c in [(-4,red),(-3.2,gold),(-1.9,mint),(-.7,ink)]:
  poly([u(w,h,z) for w,z in path],c);l([(w,h,z) for w,z in path+[path[0]]],c,.8)
 if a<2:face()
 for w,z in [(-4,-11),(9,-3),(-9,-4)]:
  X,Y=u(w,0,z);r=2.5*S;d.rectangle((X-r,Y-1.25*r,X+r,Y),'#b5734c');poly([(X-1.3*r,Y-r),(X,Y-2.3*r),(X+1.3*r,Y-r)],red)
 l([(0,0,0),(-.4,3,0),(1,6,1)],ink,.9)
 for w,h,z in [(-3,5,0),(2,5,-1),(0,7,2)]:l([(0,2,0),(w,h,z)],ink,.38);e(w,h,z,2.35,1.45,2,'#ed897c')
path=[(-8,-15),(8,-15),(13,-10),(13,9),(8,14),(3,14),(3,18),(-3,18),(-3,14),(-8,14),(-13,9),(-13,-10)]
beast(409,310,16,.84,.26)
t(78,660,'青黛长绒   /   朱红耳里   /   蜜糖瞳   /   老杏五瓣结')
for j,a in enumerate([0,pi/2,pi]):
 X=[250,722,1190][j];beast(X,860,10,a);t(X-47,1062,['正  +Z','侧  +X','后  −Z'][j])
line([(52,1030),(1500,1030)],'#bd9371',2)
t(935,34,'背鞍平面   ↑ +Z      1 格 = 2 m',27)
def f(x,z):return (1350+x*15,380-z*15)
poly([f(*q) for q in path],'#a7bbb4')
for i in range(-6,7):line([f(2*i,-10),f(2*i,9)],'#b8d1c9',1)
for i in range(-5,5):line([f(-13,2*i),f(13,2*i)],'#b8d1c9',1)
for road in [[(0,-9),(0,-5),(-3,-1),(-3,3),(0,7),(0,17)],[(0,-5),(3,-1),(3,3),(0,7)],[(-8,-4),(8,-4)],[(-3,3),(-8,8)]]:line([f(*v) for v in road],white,29)
for w,z,r,b,name in [(-4,-11,3.4,2.5,'小屋'),(-9,-4,2.3,2.5,'茶'),(9,-3,2,3,'鸢'),(-8,8,3,3,'星'),(0,.6,1.35,1.35,'杏'),(-1.8,-.6,.8,.8,'备'),(0,16,2.4,1.4,'出发')]:
 X,Y=f(w,z);oval(X,Y,r*15,b*15,red if name in ('杏','出发') else ink);t(X-10*len(name),Y-14,name,19,white)
for s in [-1,1]:oval(*f(7*s,15),44,31,fur);t(*f(7*s+.65,16),'耳',19,white)
t(952,635,'纵剖   A—A     满满伏卧，鞍面 0，谷底 −17 m')
for z in [-8,4,16]:line([(722-z*10,858),(722-z*10,840)],gold,6)
t(1490,820,'鞍面    0');t(1490,989,'脚底    −17')
I.resize((1350,855)).save('../预览/设定.png')
