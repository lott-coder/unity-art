"""Lacquer, vitreous enamel and copper engraving. tints in sRGB."""
import math,random
from pathlib import Path
from PIL import Image,ImageDraw,ImageFilter,ImageChops
import numpy as np
from math import cos,sin,pi
dst=Path('Paint');dst.mkdir(exist_ok=True)
palette='10132a 21284c 374773 6378a2 fff0c9 dac49f c88545 ffd474 b92e26 f0482c 712133 942f35 452537 804235 b5633a e4a153 246073 34909a 8fd8cf bdcfed 3a325f 9a6690 e4836b 1a3e58 85fcff eaffff ffd888 fff5cc ff6945 608599 c3baf1 724639'.split()
INK,BLUE,STEEL,PERI,BONE,OCHRE,COPPER,GOLD,RED,SCARLET,WINE,RUBY,WOOD,TEAK,AMBER,HONEY,SEA,JADE,MINT,ICE,VIOLET,MAUVE,CORAL,DEEP,LED,WHITE,LAMP,HOT,EMBER,GLASS,FOG,BRASS=['#'+s for s in palette]
rng=np.random.default_rng(702);random.seed(501)
sheet=Image.new('RGB',(2048,2048),INK)
y,x=np.mgrid[0:256,0:256]/255
def rgb(h):return np.array(bytes.fromhex(h.lstrip('#')).hex() and list(bytes.fromhex(h.lstrip('#'))))
for i,h in enumerate(palette):
    v=rng.normal(size=(256,256))*1.8
    st=np.sin(y*200+np.sin(x*9)*2+np.sin(y*52+x*5))*1.1
    v+=st+np.sin((x+y*.25)*60)*.38
    if i in (12,13,14,15):
        v+=np.sin(440*x+np.cos(26*x+y*3)*13+np.cos(y*8+x*5)+3*np.sin(y*5))*6+3*np.sin(x*80+y)
    gr=.77+.28*(1-y)+.08*np.sin(x*3.13)+.05*(np.sin(x*6+y*8)>.88)
    if i in (6,7,31,5):gr+=.19*(np.sin(5*x+10*y)>.51)+.06*np.sin(x*13+y*7)
    if i in range(24,29):gr=.92+.15*np.sin(pi*x)*np.sin(pi*y)
    c=gr[:,:,None]*rgb(h)+v[:,:,None]+(y[:,:,None]**2*np.array((0,2,11)))
    sheet.paste(Image.fromarray(np.uint8(np.clip(c,0,255))),((i%8)*256,i//8*256))
S=3
def start(c):
    global d,im
    im=Image.new('RGB',(512*S,512*S),c);d=ImageDraw.Draw(im)
def done(i):
    tile=im.resize((496,496),Image.Resampling.LANCZOS)
    sheet.paste(Image.fromarray(np.pad(np.asarray(tile),((8,8),(8,8),(0,0)),mode='edge')), (i%4*512,1024+i//4*512))
def xy(p):return tuple(int(round(k*S)) for k in p)
def line(p,c,w=2):d.line([xy(k) for k in p],fill=c,width=w*S,joint='curve')
def poly(p,c):d.polygon([xy(k) for k in p],fill=c)
def rect(p,c,w=0,r=0):d.rounded_rectangle(xy(p),radius=S*r,outline=c,width=w*S,fill=None if w else c)
def dot(x,y,r,c,w=0):d.ellipse(xy((x-r,y-r,x+r,y+r)),fill=None if w else c,outline=c,width=w*S)
def polar(a,r,x=256,y=256):return x+r*sin(a),y-r*cos(a)
def star(x,y,r,c):
    poly([polar(i*pi/4,r if i%2==0 else r*.23,x,y) for i in range(8)],c)
def crest(x,y,t):
    for a in range(-6,7):
        line([polar(a*.23,r*t,x,y) for r in (54,78 if a%2 else 93)],HONEY,3)
    dot(x,y,46*t,SCARLET);dot(x,y,39*t,GOLD,3)
    for s in (-1,1):
        for j in range(3):
            poly([(x+s*a*t,y+b*t) for a,b in [(7,16+19*j),(68,16+19*j),(196-31*j,-36+38*j),(166-28*j,2+38*j),(58,29+19*j),(20,29+19*j)]],GOLD if j!=1 else BONE)
    poly([(x-24*t,y+4*t),(x,y+61*t),(x+24*t,y+4*t)],BLUE)
    star(x,y,23*t,HOT)
def border(c):
    for s in [9,17]:rect((s,s,512-s,512-s),c,3 if s==9 else 1,26)
    for a in (34,478):
        for b in (34,478):dot(a,b,7,c);dot(a,b,3,INK)
start(WINE);border(GOLD)
for i in range(0,512,12):line([(18,i),(120,i-72)],RED,1);line([(390,i+72),(494,i)],RED,1)
dot(256,256,182,RUBY);dot(256,256,162,COPPER,2);dot(256,256,148,GOLD,5);crest(256,255,1.17)
for i in (-1,1):
    for j in (0,1,2):line([(160+j*28,256+i*(195+j*12)),(352-j*28,256+i*(195+j*12))],GOLD,3)
done(0)
start(BLUE)
for r,c in [(252,GOLD),(244,TEAK),(240,BONE),(185,COPPER),(182,BONE),(145,TEAK),(143,OCHRE),(138,BLUE),(92,STEEL),(90,BLUE)]:dot(256,256,r,c)
for i in range(60):
    a=i*pi/30
    line([polar(a,235),polar(a,193 if i%5==0 else 217)],WINE if i%5==0 else TEAK,8 if i%5==0 else 3)
    line([polar(a,134),polar(a,114 if i%5==0 else 128)],GOLD,2)
    if i%5==0:
        dot(*polar(a,165),10 if i%15==0 else 6,RED)
        line([polar(a,86),polar(a,64)],HONEY,2)
crest(256,256,.48)
done(1)
start(BONE)
rect((0,0,512,103),WINE);rect((0,411,512,512),WINE)
border(COPPER);rect((20,107,490,406),TEAK,3)
for x in range(48,387,12):line([(x,379),(x+56,316)],OCHRE,1)
for x in range(56,340,37):star(x,56,11,GOLD)
rect((346,25,488,87),GOLD,3,10);crest(198,233,.84)
for j in range(26):rect((397,131+10*j,478,134+10*j+j%4),INK)
for j in range(16):dot(371,118+j*18,4,TEAK)
for n in range(4):line([(64+n*24,430),(86+n*24,451),(64+n*24,472)],GOLD,5)
line([(176,451),(462,451)],GOLD,3);star(454,451,17,HOT)
done(2)
start(BLUE)
for r,c,w in [(252,COPPER,6),(238,GOLD,2),(215,JADE,4),(165,GOLD,3),(125,HONEY,1),(85,LED,4),(76,JADE,3)]:dot(256,256,r,c,w)
for i in range(96):
    a=i*pi/48
    line([polar(a,232),polar(a,194 if i%8==0 else 222)],MINT,2)
    if i%12==0:
        poly([polar(a+b,r) for b,r in [(-.22,96),(0,213),(.22,96),(0,115)]],GOLD if i%24==0 else MINT)
        poly([polar(a+b,r) for b,r in [(-.22,96),(0,213),(0,115)]],COPPER if i%24==0 else JADE)
star(256,256,64,WHITE);done(3)
start(SEA)
for j in range(-1,8):
    for i in range(-1,5):
        x=i*128+64*(j%2)
        for k in range(6):dot(x,70+j*76,66-10*k,SEA if not k else MINT,0 if k==0 else 3)
done(4)
start(DEEP);border(HONEY)
for i in range(40,480,24):
    line([(i,24),(i,481)],SEA,1);line([(24,i),(488,i)],SEA,1)
for i in range(8):dot(338,195,28*i,JADE,1)
route=[(63,410),(124,350),(162,350),(249,263),(249,167),(334,82)]
for shift in [8,-8]:line([(x+shift,y) for x,y in route],MINT,4)
for i,(x,y) in enumerate(route):
    dot(x,y,18,BLUE);dot(x,y,17,LAMP,3);dot(x,y,10,SCARLET if i==0 else BONE)
    line([(x+22,y),(x+59,y)],HONEY,2)
    for j in range(3):line([(x+36+6*j,y-7),(x+36+6*j,y-12)],LAMP,2)
crest(379,390,.42);done(5)
start(INK)
for i in range(18):
    a=i*pi/9
    poly([polar(a+b,r) for b,r in [(0,66),(.28,70),(.82,209),(.71,228),(.46,223)]],STEEL)
    line([polar(a,66),polar(a+.46,223)],MINT,4)
for r in (56,72,155,205,232,241):dot(256,256,r,GOLD if r!=155 else JADE,6)
dot(256,256,50,RED);star(256,256,38,HOT);done(6)
start(BLUE);border(COPPER)
for i in range(6):
    a=i*pi/3;poly([polar(a+b,r) for b,r in [(-.42,116),(0,200),(.42,116),(0,144)]],GOLD)
    dot(*polar(a,214),8,LED)
dot(256,256,112,SCARLET);dot(256,256,101,WINE,6)
for j in range(7):line([(147,260+j*14),(365,260+j*14)],BLUE,4+j)
star(256,212,46,HOT);done(7)
sheet.save(dst/'NX_Enamel.png')
e=sheet.point(lambda x:x*.40)
e.paste(sheet.crop((0,768,1280,1024)),(0,768))
e.save(dst/'NX_Incandescence.png')
sheet.resize((680,680)).save('Review/Enamel.jpg',quality=95)
