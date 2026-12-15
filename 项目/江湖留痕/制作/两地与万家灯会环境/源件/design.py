from PIL import Image,ImageDraw,ImageFont
from math import *
im=Image.new('RGB',(1300,765),'#142739');d=ImageDraw.Draw(im)
def title(x,y,n,size=17,c='#f7d3a2'):
 d.text((x,y),n,font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',size),fill=c,anchor='mm')
land='#607960';wood='#b48559';walk='#ffd782';alt='#85e2df'
for i,t in enumerate(['雁回岭     山风递信','听潮埠     唱给谁听']):
 x=326+648*i;z=307
 title(x,39,t,25)
 def p(a,b):return(x+a*13,z-b*13)
 def rect(x,z,X,Z,c):d.rectangle((*p(x,Z),*p(X,z)),fill=c,outline='#c6c69f')
 def route(r,c=walk):d.line([p(*v) for v in r],fill=c,width=4,joint='curve')
 rect(-23,-13,23,17,'#235462')
 if not i:
  rect(-20,-11,-5,8,land);rect(5,-4,21,17,land);rect(-4,8,5,17,land)
  rect(-5,5,5,8,wood);rect(-2.25,1,2.25,5,'#7da294')
  for a in [-5,2.6]:rect(a,-2,a+2.4,1,wood)
  for a in [-9.4,-13.5,-17.7]:rect(a-1.7,.9,a+1.7,4.1,'#944537')
  route([(-11,-9),(-6.5,-2),(-6.5,6.5),(1,6.5),(6,11),(17,11)])
  route([(-17.7,2.5),(-9.4,2.5),(-6.5,0),(6,0)],alt)
  route([(-5,-8),(0,-8),(0,6)],'#9fcfff')
  for a,b,m in [(-14,5.9,'铃塔'),(-15,-8,'山道'),(11,15.4,'废驿 · 回信架'),(12,8.8,'护送净区'),(10,-.6,'断桥'),(-.4,-5,'溪')]:title(*p(a,b),m,15)
  coords=[(-20,.8),(-17.7,6.3),(-13.5,4.9),(-9.4,3.5),(-6,2.45),(-2,0),(2,0),(5,2.45),(21,2.45)]
 else:
  rect(-19,-12,-5,-5,wood);rect(-18,-5,-3,5,'#946548');rect(-3,-1.6,3,1.6,wood);rect(3,-5,18,5,'#966653')
  rect(-14,5,-8,8,wood);rect(-12,8,-3,12,'#9d4937');rect(8,5,15,8,wood);rect(3,8,19,14,'#9d4937')
  route([(-12,-10),(-12,0),(11,0),(11,11)]);route([(-11,2),(-11,10),(5,10)],alt)
  route([(-5,-8),(0,-8),(9,-5)],'#9fcfff')
  for a,b,m in [(-10,-3,'水擂'),(-7.4,13.5,'桅楼'),(11,-3,'东浮台'),(11,15.5,'戏船'),(0,3,'浮桥'),(5,-10,'浅水')]:title(*p(a,b),m)
  coords=[(-19,1),(-14,1),(-11,2.3),(-9,3.6),(-3,3.6),(-2.9,0),(2.9,0),(3,2.6),(19,2.6)]
 title(x,503,'北 ↑     横向 13 px / 米    金色普通路    青色借风    蓝色掠水',14)
 for (a,h),(b,k) in zip(coords,coords[1:]):
  d.line([(x+a*13,665-19*h),(x+b*13,665-19*k)],fill=walk,width=3)
  if h>0:title(x+a*13,647-19*h,str(h),13)
 d.line((x-279,665,x+279,665),fill=alt,width=2)
 title(x,709,['铃塔与两岸展开   /   东向西逐层登高','桅楼至戏船展开   /   两平台间隔六米'][i],16)
im.save('../预览/Routes.png')
