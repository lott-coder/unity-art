from PIL import Image, ImageDraw, ImageFont
from math import *
from fleet_design import *
S=3
canvas=Image.new('RGB',(1024*S,1024*S),'white');d=ImageDraw.Draw(canvas)
def poly(v,c):d.polygon([(int(x*S),int(y*S)) for x,y in v],'#'+c)
def ell(x,y,w,h,c):d.ellipse(tuple(int(a*S) for a in [x-w/2,y-h/2,x+w/2,y+h/2]),'#'+c)
def rect(x,y,w,h,c,r=0):d.rounded_rectangle((x*S,y*S,(x+w)*S,(y+h)*S),radius=r*S,fill='#'+c)
def label(x,y,word,sz,c,font='msyhbd.ttc',anchor='mm'):
 d.text((x*S,y*S),word,font=ImageFont.truetype('C:/Windows/Fonts/'+font,sz*S),fill='#'+c,anchor=anchor)
def mark(x,y,k):
 def form(points,c):poly([(x+u*k,y+v*k) for u,v in points],c)
 ell(x,y,248*k,248*k,'eeb042')
 for j in range(3):
  dy=37*j;form([(-175+30*j,-51+dy),(-64,-51+dy),(-49,-22+dy),(-148+30*j,-22+dy)],'fff9db')
 form([(-68,-37),(-1,-75),(68,-37),(68,41),(0,82),(-68,41)],'23455b')
 form([(-55,-36),(0,-65),(54,-36),(0,-5)],'fff5ce')
 form([(-59,-28),(-5,3),(-5,68),(-59,36)],'fffdf2')
 form([(59,-28),(5,3),(5,68),(59,36)],'f58348')
 form([(-35,-48),(19,-17),(19,14),(34,6),(34,-25),(-21,-56)],'316173')
mark(191,175,1.04)
label(661,138,'つばさ便',141,'254458')
label(665,260,'T S U B A S A    /    E X P R E S S',34,'357380','arialbd.ttf')
rect(14,344,995,3,'407784')
# cab navy identity band, night crest
rect(0,370,1024,130,'203957')
for u in [48,974]:
 for i in range(-1,2):
  for j in range(3):
   if (i+j)%2:rect(u+17*i,408+17*j,17,17,'ffcf73')
ell(175,435,106,106,'ffdf97');ell(175,435,96,96,'203957')
for i in range(3):poly([(139+i*6,410+i*19),(205,410+i*19),(196,422+i*19),(151+i*6,422+i*19)],'ffdf97')
label(393,431,'夕 凪 交 通',65,'fff1cb')
label(757,436,'NAGI   TAXI',50,'ffdf97','arialbd.ttf')
rect(0,508,444,88,'ffefbc')
label(224,550,'T  A  X  I',78,'233753','arialbd.ttf')
rect(450,508,569,88,'ffefbc')
label(729,548,'夕 凪',69,'274058')
for j,num in enumerate(['37-02','15-28','62-11','88-56','10-52','27-19','32-09','20-14','11-05','95-10','43-26','50-18']):
 x=(j%6)*170;y=602+(j//6)*80
 bg,fg=('245755','fff9da') if 4<=j<8 else ('fff5d7','375158') if j<4 else ('ffce67','333647')
 rect(x,y,170,80,bg);rect(x+4,y+4,162,72,fg,6);rect(x+6,y+6,158,68,bg,5)
 label(x+88,y+16,'夕凪   '+str(302+j),16,fg)
 label(x+94,y+47,num,44,fg,'arialbd.ttf')
 label(x+19,y+48,'みせゆあ'[j%4],18,fg)
 for i in (17,153):ell(x+i,y+14,6,6,'748687')
# portraits in 256 x 244 islands, eye and hair silhouettes on head curvature 
for j in range(3):
 x=256*j;skin=['f4bd94','e0a37d','edb282'][j];hc=['482c32','23253a','50363d'][j]
 def path(v,c):poly([(x+u,764+y) for u,y in v],c)
 rect(x,764,256,256,skin)
 path([(0,0),(256,0),(256,230),(213,167),(221,111),(195,85),(211,117),(156,94),(94,116),(100,96),(39,143),(32,209),(0,244)],'d3826b')
 path([(0,0),(256,0),(256,192),(231,205),(213,124),(185,86),(202,113),(166,96),(166,107),(122,88),(73,119),(94,90),(36,136),(25,205),(0,168)],hc)
 for s in [-1,1]:
  o=x+128+53*s
  ell(o,910,54,24,'fff1d9');ell(o,909,25,26,'48353b');ell(o,907,16,21,'211b2a');ell(o-4,904,6,6,'fff9e9')
  poly([(o-31,908),(o-22,897),(o+17,896),(o+31,903),(o+19,903),(o-16,903)],'33222d')
  poly([(o-31,887+s*3),(o-12,881),(o+26,883-s*4),(o+23,878-s*4),(o-3,875),(o-26,880)],hc)
  if j==1:
   d.rounded_rectangle(((o-35)*S,891*S,(o+34)*S,929*S),radius=S*9,outline='#312433',width=S*4)
   rect(x+110,905,36,4,'352634')
 path([(128,159),(121,177),(134,178)],'c5745d');path([(107,195),(119,196),(149,193),(134,199),(117,199)],'884536')
# compact logo
rect(775,780,234,79,'1c3047');label(888,819,'S H I O',52,'ffd685','arialbd.ttf')
canvas.resize((1024,1024),Image.Resampling.LANCZOS).save('源件/YunagiPrint.png')
