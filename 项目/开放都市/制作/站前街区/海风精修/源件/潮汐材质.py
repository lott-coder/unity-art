# Physical channel sheets for the street shader, all spatial measurements in metres.
import numpy as np,math,random
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter
rng=np.random.default_rng(317)
random.seed(311)
N=2048
v,u=np.mgrid[:N,:N].astype('f')/N
def noise(k,l=None):
 layer=rng.standard_normal((k,l or k),dtype='f')
 from scipy.ndimage import map_coordinates
 return map_coordinates(layer,[v*k,u*(l or k)],order=3,mode='grid-wrap')
def byte(x):return np.clip(x,0,255).astype('B')
def step(t):return np.clip(t,0,1)
def rid(x):return abs((x+.5)%1-.5)
def pix(im):return np.array(im)
# Mill-cut paving setts, four widths with polished outer edge and small mineral flecks
cloud=noise(12)*.6+noise(43)*.45+noise(146)*.28
fine=noise(640)+noise(1600)*.82
detail=cloud*4+fine*2.8+noise(840,140)*1.3
slate=129+detail+noise(4)*6
xx=u*12;yy=v*16;row=yy.astype('i')
length=np.array([.75,1.5,1.2,1,1.5,1,1.2,.75]*2)[row]
shift=rng.random(16)[row]
x=xx/length+shift;y=yy
stone=rng.normal(0,7.5,(16,18)).astype('f')[row,x.astype(int)]
dx=(rid(x)*length*171);dy=rid(y)*128
mask=np.minimum(dx,dy)+fine*.215+cloud*.44
slate+=stone-59*step(2.08-mask)+17*step(3.65-mask)*step(mask-1.36)*np.sign((x%1-.5)*np.where(dx<dy,1,0)+(y%1-.5)*np.where(dx<dy,0,1))
slate+=np.maximum(0,noise(490)-1.69)*23
plaster=127+cloud*6+fine*3.9+noise(88,32)*2.1+noise(9,157)*2.3+noise(58)*1.17
plaster-=step((noise(880)-1.89)*2)*27
asphalt=126+cloud*6.8+fine*8.8+noise(569)*6+noise(135)*3.1+np.maximum(0,noise(825)-1.71)*28
# Ash veneer with longitudinal splits and exposed cathedrals
f=v+noise(7,4)*.012+noise(33,8)*.004+noise(75,6)*.002+noise(192,22)*.00052
wood=123+np.sin(f*78*math.tau)*6+noise(72,5)*6+np.sin(f*260*math.tau)*3.2+noise(450,22)*4.7+noise(180,11)*4.6+fine*2.5+cloud*3.5
wood-=np.clip(np.sin(57*math.tau*f)-.73,0,.28)*32
for i in range(15):
 x=random.random();y=random.random();d=np.sqrt(rid(u-x)**2+rid(v-y)**2*9)
 wood+=np.exp(-d*36)*np.sin(d*659)*23-52*step(1-d*95)
Image.fromarray(byte(np.stack([slate,plaster,wood,asphalt],axis=2))).save('源件/Breakwater.png',compress_level=2)
# A 16 by 16 sheet. Coloured edges carry padding for mip levels.
S=2048;A=Image.new('RGBA',(S,S),(245,239,205,255));d=ImageDraw.Draw(A)
fg='#fff1c9';nav='#203553';mint='#087476';red='#ab3942'; gold='#ffbe52'
palette=[nav,'#5d4553','#125976','#0d7476','#94413a','#cd6252','#da8941','#22624a','#517c83','#a56773','#785133','#2b5773']
def txt(x,y,s,h,c=fg,ft='msyhbd.ttc'):
 d.text((x,y),s,c,anchor='mm',font=ImageFont.truetype('C:/Windows/Fonts/'+ft,h))
titles=['潮 汐','今 夏','山 海','岬 角','夜 行','海 岸','画 集','鲸 歌','候 鸟','潮 声','旅行记','来 信','花 期','蓝 调','四 季','旧 梦']
for j in range(32):
 x=j%16*128;y=j//16*512
 b=palette[(j//4+j//12)%12] if j%4!=3 else '#dec997';tc=fg if j%4!=3 else nav
 d.rectangle((x,y,x+127,y+511),b)
 for i in range(4):
  d.line((x+8+i*4,y+5,x+8+i*4,y+503),fill=(12,18,24,85),width=2)
 d.line((x+108,y+4,x+108,y+507),fill=tc,width=2)
 for q in [31,40,392,466,474]:
  d.rectangle((x+7,y+q,x+120,y+q+3),gold if j%3 else tc)
 if j%4==1:d.rectangle((x+21,y+61,x+99,y+299),fg);tc=nav
 for k,c in enumerate(titles[j%16].replace(' ','')):
  txt(x+62,y+108+63*k,c,48,tc)
 d.ellipse((x+42,y+300,x+81,y+339),fill=gold)
 d.polygon([(x+17,y+368),(x+63,y+318),(x+80,y+343),(x+94,y+330),(x+111,y+368)],fill=fg)
 txt(x+62,y+435,'%02d'%(j%4+1),42,fg if j%4!=3 else nav,'georgiab.ttf')
for i in range(32):
 x=i%8*256;y=1024+i//8*256;b=palette[i%len(palette)]
 d.rectangle((x,y,x+255,y+255),fill=b)
 d.rectangle((x+11,y+11,x+244,y+244),outline=fg,width=3)
 xx=x+128;yy=y+107
 if i<8:
  d.ellipse((xx-74,yy-74,xx+74,yy+74),fill=['#f5b032','#e57567','#94bb44','#e89252'][i%4],outline=fg,width=6)
  for j in range(8):
   t=j*math.pi/4+.1*i
   d.line((xx,yy,xx+64*math.cos(t),yy+64*math.sin(t)),fg,5)
  txt(xx,y+211,['柠 檬','红 柚','青 柑','鲜 橙'][i%4],29)
 elif i<16:
  d.rectangle((x+29,y+31,x+228,y+176),fg)
  d.ellipse((xx-57,yy-56,xx+57,yy+58),fill=b)
  for j in range(6):d.arc((x+44,y+63+j*9,x+212,y+109+j*9),5,175,fill=gold,width=4)
  txt(xx,y+207,['小麦','牛乳','米香','咖啡','海盐','冰茶','清柚','焙茶'][i%8],33)
 elif i<24:
  for j in range(13):d.ellipse((x+24+j*6,y+22+j*6,x+232-j*6,y+223-j*6),fill=nav,outline='#5e7789',width=2)
  d.ellipse((x+92,y+86,x+164,y+158),fill=gold)
  txt(xx,y+217,'SIDE  '+str(i%4+1),24,fg,'arialbd.ttf')
 else:
  d.rectangle((x+22,y+32,x+231,y+197),fill=fg)
  for q in range(7):d.rectangle((x+32,y+47+q*21,x+random.randrange(150,218),y+52+q*21),fill=nav if q else red)
  txt(xx,y+218,'YUNAGI',18,fg,'arialbd.ttf')
A.putalpha(255)
A.convert('RGB').save('源件/Workshop.png')
# The leaf alpha carries cutouts, RGB stores underside shade and the tip mask.
L=Image.new('RGBA',(2048,2048),(140,141,97,0));d=ImageDraw.Draw(L)
for i in range(4):
 x=i%2*1024+512;y=i//2*1024+1000
 for j in range(17):
  r=random.uniform(-1.04,1.04)
  u=x+math.sin(r)*random.uniform(160,402)
  v=y-math.cos(r)*random.uniform(510,869)
  d.line((x,y,u,v),fill=(43,49,20,255),width=6)
  for k in range(4):
   t=.44+.16*k
   a=x+(u-x)*t;b=y+(v-y)*t
   for side in [-1,1]:
    angle=r+side*random.uniform(.47,1.34);R=random.uniform(62,157);ang=random.uniform(.24,.61)
    col=random.randint(118,231)
    def pt(da,sz):return (a+math.sin(angle+da)*R*sz,b-math.cos(angle+da)*R*sz)
    pts=[pt(0,0),pt(-ang,.58),pt(-ang*.66,.96),pt(0,.81 if i%2==0 else 1.34),pt(ang*.6,1),pt(ang,.58)]
    d.polygon(pts,(col,int(t*232),random.randrange(48,218),255))
    d.line((a,b,*pt(0,.74)),(min(255,col+20),216,127,255),width=3)
for i in range(2):
 for k in [0,1010]:d.rectangle((i*1024+k,0,i*1024+k+14,2048),fill=(135,141,129,0));d.rectangle((0,i*1024+k,2048,i*1024+k+14),fill=(135,141,129,0))
L.resize((1024,1024),Image.Resampling.LANCZOS).save('源件/Ginkgo.png')

