from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import json,random,math,numpy as np
from math import *
im=Image.new('RGB',(2048,4096),'#fff6df')
d=ImageDraw.Draw(im);random.seed(841)
c='#fff0ca';red='#e5482c';nav='#172e4a';jade='#086769';gold='#ffbc4a';wine='#9f243b';blue='#16579a'
coords={}
def cell(k,x,y,w,h,bg):
 d.rectangle((x,y,x+w-1,y+h-1),bg)
 l,t,r,b=(x+5)/2048,1-(y+5)/4096,(x+w-5)/2048,1-(y+h-5)/4096
 coords[k]=[(2+l,b),(2+l,t),(2+r,t),(2+r,b)]
def text(x,y,txt,size,col=c,w=500,font='msyhbd.ttc'):
 f=ImageFont.truetype('C:/Windows/Fonts/'+font,size)
 if f.getlength(txt)>w:f=ImageFont.truetype('C:/Windows/Fonts/'+font,round(size*w/f.getlength(txt)))
 d.text((x,y),txt,col,f,anchor='mm')
for i,(s,t,bg,fg) in enumerate([('欢迎光临','O P E N',jade,c),('出  口','E X I T',jade,c),('站 台    01','P L A T F O R M',blue,c),('候 车 室','W A I T I N G',nav,c),('海 风 商 店 街','M A R K E T',red,c),('西  巷','W E S T   L A N E',nav,c),('北  口','N O R T H',gold,nav),('钟 下 会 客 厅','C L O C K   L O D G E',nav,gold),('夕 凪   01','Y U N A G I',jade,c),('东 线   快 车','E A S T B O U N D',red,c),('请在黄线内候车','PLEASE STAND BACK',gold,nav),('请勿入内','STAFF ONLY',wine,c),('东 山 隧 道','EAST  HILL   /   4.2 m',jade,c),('西 湾 隧 道','WEST  BAY   /   4.2 m',jade,c),('站 内 案 内','I N F O R M A T I O N',nav,c),('夜 间 售 票','T I C K E T S',wine,c)]):
 x=i%4*512;y=i//4*150;cell('dir'+str(i),x,y,512,150,bg)
 d.rectangle((x+11,y+10,x+500,y+138),outline=fg,width=2)
 text(x+256,y+57,s,66,fg,469);text(x+256,y+111,t,21,fg,459,'arialbd.ttf')
menus=[('猫町新书','夜行日记','海风与夏天','环线旅行'),('山野烘焙','盐面包','黄油吐司','柚子卷'),('一番拉面','豚骨拉面','溏心蛋','海苔叉烧'),('汽水俱乐部','蓝柑冰沙','葡萄苏打','海盐柠檬'),('橙花屋','洋桔梗','小雏菊','向日葵'),('青空写真','人像摄影','胶片冲扫','证件快照'),('LOOP 24','便当','三明治','现磨咖啡'),('F I K A','拿铁','冷萃','焦糖布丁'),('白鸥旅店','大堂接待','寄存行李','客房咨询'),('暮色唱片','黑胶专区','试听精选','旧碟交换'),('日落剧场','花火之夜','夏日小岛','云上公路'),('汽修工房','胎压检查','单车快修','清洗养护')]
for i,ss in enumerate(menus):
 x=i%4*512;y=600+i//4*320;bg=[nav,wine,jade,blue][i%4]
 cell('menu'+str(i),x,y,512,320,bg);d.rectangle((x+15,y+15,x+496,y+304),outline=gold,width=4)
 text(x+256,y+63,ss[0],56,gold)
 d.line((x+33,y+110,x+478,y+110),gold,3)
 for j,strg in enumerate(ss[1:]):
  yy=y+151+j*53;text(x+79,yy,'0'+str(j+1),28,gold,font='arialbd.ttf');text(x+262,yy,strg,36)
  d.ellipse((x+433,yy-6,x+445,yy+6),c)
cell('sea',0,1560,1024,488,'#75c7d4')
for i in range(230):
 v=i/230;d.line((0,1561+i,1023,1561+i),fill=(round(53+200*v),round(143+70*v),round(198-33*v)))
d.ellipse((631,1591,901,1861),fill='#fff4ac')
for i in range(32):
 x=random.randrange(0,964);y=random.randrange(1600,1780);d.line((x,y,x+random.randrange(23,167),y),fill=c,width=random.randrange(1,5))
for i in range(3):
 pts=[(j*32,1755+45*i+35*sin(j*.54+i)+random.randrange(-13,14)) for j in range(33)]
 d.polygon([(0,1920),*pts,(1024,1920)],fill=['#797db7','#4f749d','#245276'][i])
d.rectangle((0,1852,1023,2047),'#2475a6')
for i in range(84):
 x=random.randrange(0,950);y=random.randrange(1854,2048);d.line((x,y,x+random.randrange(9,78),y),fill=random.choice(['#52b5bc','#fee2a1','#8ccdd1']),width=3)
for x,y,sc in [(847,1940,1),(580,1889,.4),(659,1892,.6)]:
 d.polygon([(x-56*sc,y),(x+59*sc,y),(x+36*sc,y+sc*14),(x-42*sc,y+sc*14)],nav)
 d.polygon([(x,y-sc*134),(x,y-6*sc),(x-50*sc,y-6*sc)],c)
 d.polygon([(x+6*sc,y-87*sc),(x+6*sc,y-6*sc),(x+54*sc,y-6*sc)],red)
text(288,1778,'夕 凪 海 岸',66,c)
text(290,1830,'Y U N A G I    /    S E A S I D E',22,c,font='arialbd.ttf')
cell('depart',1024,1560,1024,488,'#102538')
text(1200,1618,'东线时刻表',49,gold);text(1740,1622,'WEEKDAY   /   01',37,c,font='arialbd.ttf')
for i,txt in enumerate(['东 山 口','朝 凪 湾','空    港','横    岬','海 风 岛']):
 y=1697+i*70
 d.line((1050,y-35,2024,y-35),'#326275',3)
 text(1200,y,'每小时',34,c);text(1390,y,' %02d 分'%(i*12+4),39,gold);text(1610,y,['区间','特快'][i%2],38,['#50dda7','#fa8357'][i%2]);text(1870,y,txt,41,c)
def petal(x,y,w,h,fill):
 d.ellipse((x-w,y-h,x+w,y+h),fill)
def rect(x,y,w,h,fill):
 d.rounded_rectangle((x-w/2,y-h/2,x+w/2,y+h/2),min(w/6,h/6),fill)
def line(x,y,X,Y,fill,w=5):d.line((x,y,X,Y),fill,w)
for j,(title,en) in enumerate([('初夏柠檬','CITRUS CLUB'),('海盐奶盖','SODA FLOAT'),('有机青柑','LOCAL FRUIT'),('海岸日出','SUNRISE'),('现磨咖啡','DAILY BREW'),('一刻闲暇','MILK COFFEE'),('午后三点','FIKA TIME'),('焦糖拿铁','ESPRESSO'),('轻装旅行','CHECK IN'),('海边度假','SEASIDE'),('一夜好梦','STAY WITH US'),('海风吹过','THE BAY'),('安全骑行','SAFETY FIRST'),('快速检修','TUNE UP'),('公路之旅','ON THE ROAD'),('单车修理','PIT STOP'),('本地牧场','FRESH MILK'),('手作便当','TAKE AWAY'),('热饮上市','HOT DRINKS'),('秋日特惠','AUTUMN SALE')]):
 x=j%5*408;y=2048+j//5*512
 bg,fg=[(jade,c),(wine,gold),('#eb9e39',nav),(nav,c),('#b04827',c)][j%5]
 cell('ad'+str(j),x,y,408,512,bg);x+=204;y+=219
 d.rectangle((x-191,y-206,x+191,y+279),outline=fg,width=4)
 petal(x,y,154,154,['#f0c578','#ff9233','#1d757a','#72b6bb'][j%4])
 if j<4 or j>=16:
  rect(x,y+26,136,189,c);rect(x,y+8,114,108,jade);line(x+29,y+26,x+57,y-143,red,14)
  for i in range(4):petal(x-36+i*24,y+12+12*(i%2),9,9,c)
  petal(x-66,y-49,46,46,red);petal(x-66,y-49,40,40,gold)
  for i in range(8):line(x-66,y-49,x-66+39*cos(i*pi/4),y-49+39*sin(i*pi/4),c,4)
 elif j<8:
  petal(x,y+92,131,24,nav)
  petal(x+76,y+13,53,53,c);petal(x+76,y+13,31,31,nav)
  rect(x-17,y+32,154,117,c);petal(x-17,y-24,77,25,c);petal(x-17,y-24,65,18,'#722e26')
  for i in range(3):line(x-63+i*39,y-61,x-43+i*39,y-112,c,9)
  petal(x-17,y+37,23,31,red)
 elif j<12:
  petal(x+71,y-67,50,50,gold)
  for i in range(6):line(x-120,y+50+10*i,x+120,y+50+10*i,c,4)
  d.polygon([(x-103,y+1),(x-48,y-102),(x-48,y+5)],c)
  d.polygon([(x-40,y-56),(x+15,y+4),(x-40,y+4)],red)
  d.polygon([(x-126,y+13),(x+53,y+13),(x+30,y+38),(x-100,y+38)],nav)
 else:
  for u in [x-94,x+94]:petal(u,y+43,61,61,nav);petal(u,y+43,52,52,c)
  for u,v,r,t2 in [(-94,43,-36,-36),(-36,-36,21,44),(21,44,64,-41),(64,-41,-36,-36),(64,-41,94,43),(21,44,-94,43),(64,-41,50,-84),(-36,-36,-52,-64)]:line(x+u,y+v,x+r,y+t2,red,12)
  line(x-76,y-67,x-16,y-67,nav,13);line(x+32,y-87,x+82,y-87,nav,11)
 text(x,y+197,title,56,fg,332);text(x,y+247,en,25,fg,345,'arialbd.ttf')
im.save('源件/InteriorPrint.png');json.dump(coords,open('源件/inside.json','w'))
