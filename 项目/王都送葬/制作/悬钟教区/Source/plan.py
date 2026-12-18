from PIL import Image, ImageDraw, ImageFont
import re, pathlib
src=pathlib.Path('D:/やりたい放題/类魂游戏/Assets/Procession/Runtime/Parish.cs').read_text('utf-8-sig')
floors=[[float(x) for x in re.findall(r'-?[\d.]+',l.split('PathKind')[0])] for l in re.findall('new Floor\\((.*?)\\)',src)]
print(floors)
im=Image.new('RGB',(1560,1090),'#19232c');d=ImageDraw.Draw(im)
def label(x,y,t,size=18,c='#ead5a3'):d.text((x,y),t,font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',size),fill=c)
label(30,18,'悬钟教区     /     放倒的钟楼',32)
label(33,75,'A    俯视     +Z 朝上      10 px / m',17)
for i,(l,r,n,f,y,*k) in enumerate(floors):
 x0=263+10*l;x1=263+10*r;y0=730-10*f;y1=730-10*n
 if i<11 or i==13:d.rectangle((x0,y0,x1,y1),['#374858','#526a79','#718797','#483f41'][int(y/4) if i!=10 else 3],'#c0d7da')
 else:d.rectangle((x0,y0,x1,y1),None,'#eca051',width=3)
 if i in (2,5,10):d.line((x0,y1,x1,y0),'#e0b270',2)
for x,z in ((-15,-21),(-15,-10),(-15,3.7),(15,-2),(-6,-6)):
 for side in [-29,29]:
  u,v=263+x*10+side,730-z*10;d.rectangle((u-4,v-16,u+4,v+16),'#f1e6c7')
for x,z in ((-15,-25),(15,-7),(0,55)):
 u,v=263+x*10,730-z*10;d.ellipse((u-6,v-6,u+6,v+6),'#ffe59a')
d.line([(113,1030),(113,640),(423,640),(423,785),(270,785),(270,180)],'#ffd180',3)
d.line((113,1030,263,110),'#9ce1f7',1)
d.rectangle((233,569,257,591),'#ca6862')
for x,y,s in [(183,125,'王陵    +8'),(322,362,'塔桥  36 m'),(25,540,'裂钟落位  ◀    (−1.8,15)'),(143,618,'钟室  +4'),(200,814,'绞盘庭  +8'),(466,901,'绞桥'),(135,996,'起点   ±0'),(24,756,'下街')]:label(x,y,s,16)
label(550,32,'B    纵剖     X = 0      +Z 朝右     /     立塔与倾覆包络',22)
def rect(x,y,w,h,clr):d.rectangle((865+x*10,530-y*10,865+(x+w)*10,530-(y-h)*10),clr)
for z,w,y in ((-34,12,0),(-16,21,8),(6,6,4),(48,14,8)):rect(z,y,w,11,'#4e697c')
rect(5,8,43,.55,'#f8b569');rect(11.95,44,.6,36,'#c4dce3');rect(5.2,44,.6,36,'#768792')
for y in (8,17,26,35,44):rect(5.2,y,7,.65,'#93abba')
for z in (12,21,30,39,48):rect(z,14.8,.6,6.8,'#a37843')
d.arc((625,-270,1345,450),270,360,'#d3aa71',2)
for z,y in ((10.6,11),(15,9.4)):rect(z-1,y+1,2,2,'#d56453')
label(575,300,'塔冠  +44\n\n裂钟从 11 m 转到 9.4 m\n通道在钟的右侧')
label(1100,466,'桥面  +8       下街穿越层  +4')
label(551,566,'C    构件正交     /     立面、侧面、背面、横剖',23)
for i in range(3):
 x=580+154*i
 for k in range(5):
  y=643+k*94;d.rectangle((x,y,x+85,y+6),'#849298')
  if k<4:
   d.line([(x+5,y+63),(x+13,y+33),(x+42,y+8),(x+72,y+33),(x+81,y+63)],'#c7a466',3)
 for j in [0,79]:d.rectangle((x+j,641,x+j+6,1025),'#9dabb1')
 if i==1:d.line((x+85,645,x+85,1018),'#eda04b',4)
 for dy in range(27):
  r=8+(dy/27)**3*6;cx=x+[23,63,63][i];d.line((cx-r,978+dy,cx+r,978+dy),'#b16d53',1)
label(1040,647,'钟室剖切  /  桥态  Z = 15 m')
d.rectangle((1044,899,1444,923),'#b2854f')
for x in (1044,1417):d.rectangle((x,561+165,x+27,899),'#77909a')
d.polygon([(1071,775),(1195,785),(1195,881),(1071,895)],'#b66955')
d.rectangle((1287,809,1319,899),'#cbdadb')
label(1214,930,'1.8 m 骑士   右侧通行',17)
label(1039,995,'金色为落定走面     红色为裂钟     冷白为拱脚',17)
im.save('Review/Section.png')
