from PIL import Image,ImageFont,ImageDraw,ImageFilter
import numpy as np,random,json,math
from math import *
random.seed(89);np.random.seed(21)
pick=random.choice;R=random.uniform
im=Image.new('RGB',(2048,2048),'white');d=ImageDraw.Draw(im)
nav='#173853';blue='#22587c';t='#007e81';sun='#ffac2d';c='#fff4cb';red='#dc392e';m='#aa2945'
def txt(x,y,s,n,col=c,face='msyhbd.ttc',w=999):
 f=ImageFont.truetype('C:/Windows/Fonts/'+face,n)
 if f.getlength(s)>w:f=ImageFont.truetype('C:/Windows/Fonts/'+face,round(n*w/f.getlength(s)))
 d.text((x,y),s,col,font=f,anchor='mm')
signs={}
def cell(key,x,y,w,h,fill):
 d.rectangle((x,y,x+w-1,y+h-1),fill);i,j=(x+4)/2048,1-(y+h-4)/2048;k,l=(x+w-4)/2048,1-(y+4)/2048
 signs[key]=[(i,j),(i,l),(k,l),(k,j)]
stores=[('海 风 商 店 街','U M I K A Z E     •     M A R K E T',red,c),('夕 凪 站    北口','YUNAGI    /    NORTH   EXIT',nav,c),('汽 水 俱 乐 部','S O D A    C L U B    /    1 9 8 8',t,c),('猫 町 书 房','BOOKS   •   MUSIC   •   PRINT',c,nav),('山野面包店','T H E    S U N R I S E    B A K E R Y','#bc4723',c),('一 番 拉 面','RAMEN    /    OPEN    17 – 23',red,c),('橙   花   屋','F L O W E R S    &    G R E E N S','#12695b',c),('青空照相馆','S T U D I O    A O Z O R A',blue,c),('LOOP  24','LOCAL   MARKET    •    24 H',c,t),('日 落 剧 场','S U N D O W N    C I N E M A',m,c),('白 鸥 旅 店','H O T E L    S E A G U L L',nav,c),('东 线   02','EAST  LINE     /     LOCAL',t,c),('FIKA','R O A S T E R S      &     M I L K','#fff4cc','#844126'),('汽 修 工 房','R E P A I R     &    S E R V I C E',blue,c),('前 方 施 工','ROAD   CLOSED    /    200 m',sun,nav),('暮 色 唱 片','S T E R E O     •     R E C O R D S',nav,'#ffb441')]
for i,(a,b,bg,fg) in enumerate(stores):
 x=i%4*512;y=i//4*144;cell(str(i),x,y,512,144,bg)
 d.rectangle((x+11,y+10,x+500,y+133),outline=fg,width=2)
 txt(x+256,y+55,a,69,fg,'msyhbd.ttc' if i%3!=1 else 'simhei.ttf',459);txt(x+256,y+108,b,20,fg,'arialbd.ttf',453)
for i,a in enumerate(['汽水','书房','面包','拉面','鲜花','写真','旅店','唱片','影院','咖啡','北口','海风']):
 x=i*106;y=578;fg=c;cell('v'+str(i),x,y,106,286,[red,nav,t,m,blue][i%5])
 txt(x+53,y+66,a[0],76,fg);txt(x+53,y+166,a[1],76,fg)
 d.line((x+20,y+223,x+86,y+223),sun,5)
 txt(x+53,y+252,'1 F' if i%3 else '2 F',21,fg,'arialbd.ttf')
def rect(x,y,w,h,col):d.rectangle((x,y,x+w,y+h),col)
for i in range(4):
 x=1280+i*192;y=576
 cell('post'+str(i),x,y,192,288,[sun,nav,t,m][i]);d.ellipse((x+30,y+35,x+162,y+167),fill=[red,sun,c,'#f89169'][i])
 for j in range(9):
  k=y+121+j*7;d.polygon([(x+12,k),(x+89,k-20),(x+154,k-8),(x+181,k+10),(x+148,k),(x+93,k-15)],nav if i%2==0 else red)
 txt(x+96,y+210,['夏日祭','夜 行','海边市集','日落放映'][i],36,c,w=164)
 txt(x+96,y+253,['08 / 17','17 : 45','SUN  10AM','FILM  05'][i],21,c,'arialbd.ttf')
for i in range(8):
 x=i%4*512;y=864+i//4*440
 cell('w'+str(i),x,y,512,440,nav)
 for j in range(435):
  a=j/434
  b1,b2=[((59,97,140),(211,142,117)),((31,45,77),(90,161,176)),((240,141,76),(255,224,150)),((59,65,98),(64,116,139))][i%4]
  rect(x+5,y+3+j,501,1,tuple(int(p*(1-a)+q*a) for p,q in zip(b1,b2)))
 if i<4:
  for j in range(7):
   a=R(0,395);b=R(175,326)
   rect(x+a+5,y+b,103,430-b,['#334064','#484162','#d87952','#3e6382'][i])
   for k in range(3):
    rect(x+a+12+k*32,y+b+17,19,27,pick([c,sun,'#728ab0']))
  for a in (21,74):d.polygon([(x+a,y+4),(x+a+19,y+4),(x+a+260,y+433),(x+a+194,y+433)],['#7893af','#526f8d','#ffe8b3','#54869e'][i])
  for a in [4,237,493]:rect(x+a,y,13,435,nav)
  rect(x,y+98,510,15,nav)
 else:
  for k in range(4):
   z=y+130+k*85
   for j in range(14):
    h=R(25,64);u=x+14+j*35
    rect(u,z-h,27,h,pick([sun,red,c,t,m,'#ffa686','#d6a27b','#6f7c91']))
    rect(u,z-h*.78,27,h*.25,c)
   rect(x,z,505,16,'#553546');rect(x,z,505,5,'#fba761')
  for a in (23,180,341):rect(x+a,y+15,138,12,'#fff7bd')
  rect(x+244,y,16,439,nav)
  for j in range(92):rect(x+R(0,497),y+R(45,425),7,3,c)
cell('clock',0,1744,302,302,nav)
for k,v in [(4,sun),(10,nav),(20,c),(30,'#ffdb97'),(32,c)]:d.ellipse((k,1744+k,302-k,2046-k),v)
for j in range(60):
 a=j*pi/30;ll=92 if j%5==0 else 107
 d.line((151+sin(a)*ll,1895-cos(a)*ll,151+sin(a)*117,1895-cos(a)*117),nav,7 if j%5==0 else 2)
cell('duct',306,1744,302,302,'#d3c4b8')
for k in range(11,139,5):d.ellipse((306+k,1744+k,608-k,2046-k),outline='#50485a',width=4)
for j in range(10,300,18):rect(306+j,1746,3,295,'#ddd2c3')
cell('grate',610,1744,302,302,'#49445a')
for j in range(10,300,18):rect(612,1744+j,294,8,'#ada197')
cell('map',915,1744,440,302,c)
for i in range(6):
 p=[(931,1795+i*32),(1024,1795+i*32),(1100,1876+i*24),(1330,1876+i*24)]
 d.line(p,[red,t,sun,m,blue,nav][i],8)
 for x,y in p:d.ellipse((x-8,y-8,x+8,y+8),c,nav,3)
txt(1135,1766,'城 际 线 路    /    R A I L W A Y',20,nav)
cell('shutter',1358,1744,468,302,'#7b7a87')
for k in range(0,295,15):rect(1360,1744+k,463,6,'#a39a9e')
txt(1590,1880,'海   风',70,nav)
im.save('源件/Shopprint.png');json.dump(signs,open('源件/uv.json','w'))
base=np.ones((1024,1024,3))*244
for j in range(8):
 for i in range(8):
  a=j*128;b=i*128;base[a:a+128,b:b+128]+=R(-14,10)
  base[a:a+3,b:b+128]*=.69;base[a:a+128,b:b+3]*=.78;base[a+3:a+6,b+4:b+122]=255
base+=np.random.randn(1024,1024,1)*5
Image.fromarray(np.clip(base,0,255).astype('uint8')).save('源件/Pavers.png')
# panorama: coloured cloud banks and wisps across a cylindrical azimuth
w,h=4096,1024
x,y=np.meshgrid(np.arange(w)/w,np.arange(h)/h)
lon=x*tau;el=(.5-y)*pi
dist=np.arccos(np.clip(cos(.382)*np.cos(lon-atan2(-.54,-.775))*np.cos(el)+np.sin(el)*sin(.382),-1,1))
def noise(f,g):
 a=np.random.randint(0,256,(g,f),dtype=np.uint8);a[:,-1]=a[:,0]
 return np.asarray(Image.fromarray(a).resize((w,h),Image.Resampling.BICUBIC))/255
cloud=sum(noise(f,f//2)*k for f,k in [(24,.36),(48,.25),(112,.18),(248,.11),(562,.06),(1296,.04)])
cloud+=.07*np.sin(el*18+lon*2)-.18*np.clip(el-.48,0,1)
sky=np.stack([np.interp(el,[-.1,.04,.22,.53,.95,1.6],v) for v in [[255,255,255,140,69,36],[167,209,157,125,109,65],[144,138,132,171,174,123]]],2)
for cut,col in [(.53,[192,116,151]),(.556,[255,176,145]),(.6,[255,209,158]),(.65,[255,225,174])]:
 blend=np.clip((cloud-cut)*140,0,1)[:,:,None]
 sky=sky*(1-blend*.84)+np.array(col)*blend*.84
# Four skies share the same cloud outlines. Store top row dawn/noon and bottom row sunset/night.
def horizon(palette,edges):
 sky=np.stack([np.interp(el,[-.1,.04,.22,.53,.95,1.6],v) for v in zip(*palette)],2)
 for cut,col in zip([.53,.556,.6,.65],edges):
  blend=np.clip((cloud-cut)*140,0,1)[:,:,None]
  sky=sky*(1-blend*.84)+np.array(col)*blend*.84
 return sky
def layer(sky):
 sky+=np.random.randn(h,w,1)*.86
 return Image.fromarray(sky.clip(0,255).astype('uint8')).resize((2048,1024),Image.Resampling.LANCZOS)
atlas=Image.new('RGB',(4096,2048))
atlas.paste(layer(sky),(0,1024))
atlas.paste(layer(horizon([(228,163,185),(255,223,188),(242,191,198),(137,163,203),(86,137,201),(68,92,164)],[(176,151,191),(249,185,169),(255,215,193),(255,235,198)])),(0,0))
atlas.paste(layer(horizon([(197,235,244),(185,235,250),(94,188,242),(46,146,228),(35,108,205),(30,78,182)],[(145,203,245),(206,233,255),(249,255,255),(255,255,254)])),(2048,0))
night=layer(horizon([(101,83,136),(78,81,141),(38,51,114),(20,30,81),(9,17,62),(6,11,41)],[(52,59,112),(38,48,99),(29,41,93),(28,37,81)]))
stars=ImageDraw.Draw(night)
for j in range(2400):
 u=random.randrange(2048);v=random.randrange(478)
 col=pick([(148,189,244),(255,245,214),(145,140,220),(86,129,189)])
 if j%17:stars.point((u,v),col)
 else:
  stars.line((u-1,v,u+1,v),col)
  stars.line((u,v-2,u,v+2),col)
atlas.paste(night,(2048,1024));atlas.save('源件/Apricot.png')
# Optical profile: sunrise through sunset, daylight, disc, lunar light
q=np.linspace(0,1,1024)
prof=np.stack([np.exp(-q*3.9),np.exp(-q*13),np.clip((.052-q)*425,0,1),np.clip((.035-q)*450,0,1)],1)
Image.fromarray(np.repeat((prof*255).astype(np.uint8)[None],8,0)).save('源件/DiscProfile.png')
lamps=[]
def lamp(x,y,z,reach,power,col,kind):
 lamps.append([x,y,z,reach,power,col,kind])
for x,z in [(-3.58,11),(-11.71,25),(7.57,25),(10.11,11)]:lamp(x,5.38,z,8.5,2.15,'ffbb69','Street')
for z in [7,13,23,29]:lamp(20.9,7.61,z,6,1.23,'ffdf94','Bridge')
for x in [-6,-2,2,6]:lamp(x,3.48,-7.84,5.5,1.42,'ffe8b0','Platform')
for x,z in [(-16.55,27.55),(-16.55,36.64)]:lamp(x,3.12,z,5.8,1.4,'ffa04a','Lane')
for x in [-4,4]:lamp(x,4.32,27,7.8,1.77,'ff813d','Arcade')
for x in [-3.9,3.9]:
 for z in [31.4,37.6]:lamp(x,2.69,z,4.6,1.31,'ffbe7c','Window')
for x in [-8,0,8]:lamp(x,2.82,47.47,5,1.52,'ffab62','Theatre')
lamp(-6,7.22,4,9,1.2,'ffcc7b','Dial')
json.dump(lamps,open('源件/lamps.json','w'))
# Irradiance channels: amber, cool reflected shop light, overhead deck
z,x=np.meshgrid(np.linspace(52,-12,1024),np.linspace(-32,32,1024),indexing='ij')
out=np.zeros((1024,1024,3))
def pool(x0,z0,a,b,k,hue=0):
 rr=((x-x0)/a)**2+((z-z0)/b)**2
 out[:,:,hue]+=k*(np.maximum(1.-rr,0.)**2)
for u,y,v,r,power,clr,zone in lamps:
 pool(u,v,r*.7,r*.72,.52+power*.19,2 if zone=='Bridge' else 0)
for u,v,a,b in [(-9,27,6,3.6),(12,31.5,9,3.6),(-4.9,35,3.7,8),(4.9,35,3.7,8),(-6,48,12,3.5),(8,48,11,4),(-18,32,3,3),(-19,0,4.3,12),(18,-3,5,8),(-9,-8,3,3),(0,-6,8,5),(9,43.5,3,3)]:
 pool(u,v,a,b,.92,1)
pool(0,6,6,3,.62);pool(-6,4,4,4,.68);pool(0,18,5,7,.42,1)
for z0 in [8,28]:
 pool(10,z0,8,2.8,.71,2);pool(4,z0,3.6,3.35,.68)
pool(16.8,18,5,6,.61,2)
Image.fromarray(np.uint8(np.clip(out,0,1)*255)).save('源件/LampPools.png')
