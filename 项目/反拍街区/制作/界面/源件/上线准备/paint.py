from PIL import Image, ImageDraw
from pathlib import Path
import sys, math, random
out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
W,H=1200,480
names=['Alley','Station','Harbor','Overpass','ColdCourt','DockRing','MirrorStudio','AerialTheater','Market','Ridge','Sail','Surf','Depot','Bloom']
dark=(10,16,38,255);sky=(23,45,69,255);cyan=(37,246,237,255);cream=(255,246,223,255);gold=(255,188,100,255);pink=(255,128,160,255)
def line(d,pts,c,w=7):d.line(pts,fill=c,width=w,joint='curve')
def shape(i):
 im=Image.new('RGBA',(W,H),dark);d=ImageDraw.Draw(im);day=i>=8
 d.polygon([(0,0),(1200,0),(1200,240),(0,320)],fill=(30,64,78,255) if day else sky)
 d.ellipse((450,-100,800,250),fill=(255,202,103,255) if day else (33,172,179,255))
 random.seed(i+51)
 for x in range(0,1200,85):
  h=random.randrange(55,160);d.rectangle((x,292-h,x+68,306),fill=(22,43,60,255),outline=(67,115,125,255),width=3)
  for xx in range(x+12,x+60,19):
   for yy in range(306-h+12,290,24):d.rectangle((xx,yy,xx+6,yy+8),fill=(245,199,98,255) if (xx+yy)%3==0 else (60,110,119,255))
 d.polygon([(0,465),(1200,465),(823,279),(390,279)],fill=(12,26,45,255));line(d,[(0,465),(390,279),(823,279),(1200,465)],cyan,5)
 for k in range(6):line(d,[(k*240-100,480),(570+(k-2)*30,285)],(46,99,104,255),3)
 if i==0:
  d.polygon([(60,80),(360,140),(360,385),(60,435)],fill=(20,34,55,255),outline=cyan,width=9);line(d,[(105,310),(170,210),(208,300),(263,206),(310,302)],cyan,20);d.rectangle((270,80,328,142),fill=gold)
 elif i==1:
  d.polygon([(530,124),(1090,180),(1050,340),(530,310)],fill=(225,233,188,255),outline=cream,width=12);d.polygon([(610,150),(960,188),(946,233),(610,218)],fill=dark);line(d,[(470,430),(830,285),(1140,423)],gold,12);d.rectangle((188,80,346,203),outline=gold,width=11)
 elif i==2 or i==5:
  line(d,[(125,370),(125,100),(380,100),(460,190)],cyan,13);line(d,[(370,101),(370,300)],gold,7);d.rectangle((280,285,530,365),fill=(31,100,112,255),outline=cyan,width=8);line(d,[(45,420),(1100,420)],cyan,11)
 elif i==3 or i==12:
  line(d,[(30,370),(325,248),(700,245),(1160,105)],cream,24);line(d,[(30,399),(325,278),(700,275),(1160,135)],cyan,7)
  for x,y in [(320,278),(620,274),(900,211)]:line(d,[(x,y),(x,450)],cream,9)
  if i==12:d.polygon([(710,154),(1060,80),(1140,266),(765,266)],fill=(45,72,85,255),outline=gold,width=10)
 elif i==4:
  d.polygon([(160,350),(320,210),(850,210),(1040,350),(870,440),(300,440)],outline=cyan,width=10);d.ellipse((510,265,710,365),outline=cream,width=7);line(d,[(600,210),(600,440)],cream,7)
 elif i==6:
  for x in range(220,1010,170):d.polygon([(x,350),(x+55,120),(x+112,300)],fill=(79,51,81,255),outline=pink,width=8)
 elif i==7:
  d.polygon([(180,355),(270,170),(930,170),(1020,355)],fill=(65,40,65,255),outline=pink,width=10)
  for x in [270,430,590,750,910]:line(d,[(x,170),(600,355)],gold,5)
  line(d,[(130,354),(1080,354)],cream,13)
 elif i==8:
  for x in [70,420,760]:d.polygon([(x,150),(x+260,150),(x+310,230),(x-20,230)],fill=(255,188,100,255),outline=cream,width=7);line(d,[(x,230),(x,370)],cream,8)
 elif i==9:
  for x,y in [(310,195),(620,155),(925,188)]:
   line(d,[(x,y),(x,400)],cream,9)
   for ang in [0,120,240]:
    a=math.radians(ang);line(d,[(x,y),(x+math.cos(a)*130,y+math.sin(a)*130)],cream,17)
   d.ellipse((x-15,y-15,x+15,y+15),fill=gold)
 elif i==10:
  for x in [280,610,880]:d.polygon([(x,330),(x,90),(x+150,300)],fill=cream,outline=gold,width=7);line(d,[(x-80,335),(x+175,335)],cyan,9)
 elif i==11:
  line(d,[(150,165),(150,310),(940,310),(940,415)],cyan,38);line(d,[(150,165),(150,310),(940,310),(940,415)],cream,12);d.ellipse((440,260,590,350),outline=gold,width=10)
 elif i==13:
  for x,y in [(260,275),(520,220),(800,280)]:
   line(d,[(x,y),(x,y+140)],cream,8);d.ellipse((x-48,y-48,x+48,y+48),fill=gold,outline=cream,width=7);d.ellipse((x-15,y-15,x+15,y+15),fill=dark)
  for x in [350,650,980]:d.polygon([(x,180),(x+80,120),(x+140,185),(x+50,225)],fill=(79,178,186,255),outline=cream,width=7)
 # poster edge, not a blocking panel
 d.polygon([(0,0),(W,0),(W,18),(0,47)],fill=cream);d.polygon([(0,H-28),(W,H-52),(W,H),(0,H)],fill=cyan if i%2==0 else gold)
 im.save(out/('RouteScene'+names[i]+'.png'))
for i in range(len(names)):shape(i)
