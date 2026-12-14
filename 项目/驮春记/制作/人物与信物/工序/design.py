from PIL import Image,ImageDraw,ImageFont
from math import *
cast=['Qinghe','Lipo','Aling','Shuo']
S=[1,.889,.947,1.081]; width=[1,1.34,.86,.96]
# colors for the shared swatch book
book="""2c2130 553341 7d4650 9c6a54 713931 402739 182738 111823
ffe0af f8b183 c76c5d 914c3b ec6959 f6a576 ffe1c2 f6ebce
19505a 238384 83bba1 125063 112d40 2c465e 7691a1 b3c8ca
8e2633 cd3940 f2754c eca344 ffd47a fff09a d8ed79 7dab52
622d43 94405a bc5968 f6a2a0 ffd1b4 4a385e 635789 7795ac
3c5048 5e835d afad73 e7cc95 f2dba6 e0a15f 9f5235 572f2a
584239 9a6334 dd9544 f9ca69 98653d 6b402e 855033 543734
283e53 365678 598eb1 7eacb1 6c6a79 aa9c92 d5c8b2 fff6dc""".split()
C=['#'+p for p in book]
pal=[(17,20,25,0),(33,32,43,61),(27,19,12,5),(56,37,58,6)]
if __name__=='__main__':
 im=Image.new('RGB',(1680,2080),'#efe4cb');d=ImageDraw.Draw(im)
 for i in range(4):
  co,lo,t,h=pal[i];w=width[i]
  for j,ang in enumerate([38,0,90,180]):
   a=radians(ang);cx=210+j*420;cy=480+i*510;s=2.38*S[i]
   def uv(x,y,z):
    f=s*(1-.0015*(y*cos(a)-x*sin(a))) if j==0 else s
    return (cx+f*(x*cos(a)+y*sin(a)),cy-s*90-f*(z-90))
   def dot(x,y,z,r,c,b=1):
    u,v=uv(x,y,z);d.ellipse((u-s*r,v-s*r*b,u+s*r,v+s*r*b),fill=C[c],outline=C[1],width=2)
   def ln(ps,r,c):
    p=[uv(*q) for q in ps];d.line(p,fill=C[1],width=int(2*r*s+4),joint='curve');d.line(p,fill=C[c],width=int(2*r*s),joint='curve')
   for z in (0,77,121,166):
    v=uv(0,0,z)[1];d.line((cx-205,v,cx+205,v),fill='#d4c5ac',width=2)
   for k in [-1,1]:
    x=11*w*k;ln([(x,0,77),(x,0,41),(x,0,10)],9,lo);ln([(x,0,31),(x,0,8),(x,-9,7)],7,4)
   dot(0,0,88,21*w,lo,1.36)
   def pack():
    if i==0:
     dot(0,23,103,20,46,1.28);dot(0,31,103,14,51,1.32);dot(0,35,103,12,20,1.24);dot(0,40,103,8,30,1.47);ln([(0,34,112),(0,33,125),(-10,33,131)],2,31);dot(8,33,126,5,30,.53)
    if i==2:
     for l in [-1,1]:ln([(l*15,18,60),(-l*24,18,141)],1.25,45)
    if i==3:dot(0,18,98,15,50,1.35)
   if j<2:pack()
   dot(0,0,104,21*w,co,1.36)
   for k in [-1,1]:
    ln([(19*w*k,0,121),((19*w+12)*k,0,97),((19*w+23)*k,0,75)],10,co)
    dot((19*w+25)*k,0,70,5,9,1.45)
    ln([((19*w+19)*k,0,84),((19*w+22)*k,0,77)],9,15)
   ln([(-18*w,0,129),(18*w,0,129)],8,15);dot(0,0,127,21*w,t,.33)
   dot(0,1,150,19,h,1.03)
   if j!=3:
    dot(0,-5,146,16,9,.96);dot(0,-7,159,17,h,.59)
    for k in [-1,1]:dot(k*7,-19,145,2.3,0,1.44)
   if i<3:
    for k in ([-1,1] if i==2 else [1]):dot((12 if i==2 else 0)*k,8,166,[10,12,7][i],h,1.1)
   else:
    dot(0,0,164,24,lo,.35);dot(0,0,170,15,co,.64);dot(0,-16,166,4,51)
   if i==0:
    ln([(-15,3,130),(-25,10,112),(-29,16,82)],4,25);dot(16,-7,159,5,35)
   if i==1:dot(0,-14 if j!=3 else -2,86,16,43,1.4)
   if j>=2:pack()
   d.text((cx-165,cy+4),['青禾 · 守种人','梨婆 · 茶摊','阿绫 · 纸鸢','朔 · 星图'][i]+'    '+['初稿 38°','正','侧','背'][j],font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',20),fill=C[6])
 im.resize((1260,1560)).save('设定.png');im.resize((672,832)).save('thumb.png')
