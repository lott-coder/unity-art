from PIL import Image,ImageDraw,ImageFont
from math import *
im=Image.new('RGB',(1560,970),'#fff8e7');d=ImageDraw.Draw(im)
def label(x,y,t,s=19,c='#203653'):
 d.text((x,y),t,c,ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',s))
def rec(a,b,c,e,color):
 d.rectangle((a,b,c,e),color)
def p(x,z):return 433+x*12.8,729-z*12.8
def block(x,z,X,Z,c):d.rectangle((*p(x,Z),*p(X,z)),c)
def path(ls,c,w=6):d.line([p(*q) for q in ls],c,w,'curve')
nav='#27435a';blue='#306e89';r='#d4513b';sand='#ecd7ac';gold='#e5a13e';milk='#fff0c6'
label(42,22,'夕凪站前    /    地面与高路',30);label(539,33,'+Z 北 ↑     10 m',16);d.line((686,46,814,46),nav,3)
block(-22,-10,22,50,sand);block(-22,12,22,24,'#9294a2');block(-28,-15,27,-10,nav)
for i in range(10):block(-3,12.3+i*1.2,3,12.9+i*1.2,'white')
for i in range(10):block(-18.1,12.3+i*1.2,-14.7,12.81+i*1.2,'white')
for a in [(-27,26,-20,50),(-13,28,-5.7,41),(5.7,32,25,42),(-24,49,25,51),(-27,-10,-19,9),(18,-10,26,4)]:
 block(*a,blue)
block(-7,3,-5,5,r);block(-2.6,5.57,2.6,6.43,r)
path([(0,0),(0,46),(-16.4,46),(-16.4,2),(0,2),(0,0)],r)
path([(-3,3),(-3,9),(0,11)],r,3)
path([(0,2),(4.4,8),(20,8),(20,28),(4.4,28),(0,32)],gold,10)
path([(-16.4,27),(-6,4)],milk,2);path([(16.5,18),(-16.4,28)],milk,2)
label(336,874,'架空铁路    /    站口',18,milk)
label(274,263,'后场',18,milk);label(520,216,'商店街   /   东段',18,milk)
label(447,725,'起点  0, 0',16);label(280,659,'塔楼',16);label(491,495,'大路   /   z 12–24',16,milk)
path([(20,18),(16.5,18)],gold,10)
label(181,325,'西巷',15)
label(475,389,'拱门',16)
label(593,438,'观景台',15)
label(290,789,'站前广场',16)
label(43,935,'A  沿金色线展开   •   桥下主街净高 3.60 m    |    B  向北看入口，细线为回望视线',17)
label(905,30,'A     缓坡 · 临街栏杆',24)
for x in [1056,1298]: rec(x,236,x+16,278,nav)
d.line([(875,281),(1040,240),(1330,240),(1495,281)],blue,7)
d.line([(875,270),(1040,229),(1330,229),(1495,270)],gold,3)
d.line([(875,282),(1500,282)],nav,3)
for x,y in [(1150,237),(1355,242),(1090,280)]:
 d.ellipse((x-2,y-16,x+2,y-12),r);rec(x-2,y-12,x+2,y,r)
d.line([(1150,226),(1115,213),(1108,221)],r,2)
label(950,144,'13.6 m   /   +4.08 m     4 × 24 m      13.6 m   /   −4.08 m',17)
label(895,300,'机位高约 2.26 m，后退 4.16 m。平台转角留 4 × 4 m。',17)
label(905,377,'B     四面钟塔与商店街入口',24)
for ox in [963,1060]:
 y=831
 rec(ox-25,y-246,ox+25,y,blue)
 for k in [-18,0,18]:rec(ox+k-2,y-200,ox+k+2,y-15,milk)
 rec(ox-33,y-270,ox+33,y-207,r)
 d.ellipse((ox-25,y-265,ox+25,y-215),milk,nav,2)
 d.line([(ox-12,y-237),(ox,y-240),(ox+8,y-251)],nav,3)
 d.polygon([(ox-38,y-270),(ox,y-303),(ox+38,y-270)],nav)
 rec(ox-2,y-318,ox+2,y-290,gold);rec(ox-32,y-16,ox+32,y,nav)
for x in [1168,1440]:
 rec(x,700,x+15,831,blue);rec(x-4,812,x+19,831,nav)
d.arc((1176,650,1448,778),180,360,r,8)
rec(1200,680,1420,713,nav);label(1250,680,'商  店  街',23,milk)
label(902,869,'塔身 1.9 m · 表盘中心高 9 m · 四面同型',17)
label(902,899,'塔顶 12.6 m · 檐 3 m 方形 · 门柱中距 10.2 m · 梁底 4.5 m',17)
im.save('核验/站前平面.png')
