from press import *
import press as u
def flare():
 rd.seed(1305)
 doc(604,423)
 for j in range(46):
  a=rd.uniform(.0,2*pi)
  r=rd.randint(184,278)
  dx,dy=cos(a),sin(a)*.736
  poly(rd.choice([L,L,C,INK]),302+dx*98,213+dy*98,302+cos(a+.16)*132,213+sin(a+.16)*114,302+dx*r,213+dy*r)
 for j in range(3):
  arc(P,rd.randrange(1,6),302,212,170+j*8,-28+j*37,17+j*39)
  arc(L,rd.randrange(1,5),302,212,175+j*10,133+j*14,200+j*6)
 spray(C,449,283,125,77,90,5)
 star(P,482,265,4,34,8,12);star(L,103,145,4,39,9,-7)
 save('Pressure')
 doc(340,140)
 brush(INK,19,16,298,107,-.02,.05)
 brush(C,29,23,277,84,-.018)
 check(INK,237,48,12,3,4)
 typeat(INK,136,50,52,'落针',True)
 typeat(INK,140,91,16,'N E E D L E    D R O P')
 star(P,284,93,4,37,7,4);save('DropTag')
 doc(248,115)
 brush(INK,32,26,189,77,-.05,.07)
 brush(L,25,20,185,68,-.06,.048)
 typeat(INK,119,44,44,'UP !')
 for j in range(2):path(INK,8,165,46+j*12,176,31+j*12,192,46+j*12)
 star(P,41,64,4,29,7)
 save('Up')
 doc(245,281)
 for j in range(3):arc([P,C,P][j],14-j*3,196,140,107+34*j,138+j*3,199+j*3)
 poly(L,36,263,123,151,119,192,191,135,101,265,107,218)
 star(P,159,110,4,42,11,18);star(C,86,45,4,39,8)
 save('Sound')
def plate(win):
 rd.seed(286 if win else 721)
 c,t=(L,C) if win else (R,'#ff9343')
 doc(1040,315)
 for j in range(30):
  x=rd.randint(90,922);y=rd.randint(20,260)
  poly(c,510,140,x,y,x+rd.randint(15,98),y-12)
 spray(c,710,157,410,130,258,6)
 brush(INK,73,99,867,166,-.017,.053)
 brush(c,102,226,768,33,-.021,.08)
 check(t,92,235,20,2,5)
 mask=Image.new('L',u.im.size)
 for i,k in enumerate('夺回电台' if win else '信号中断'):
  a=Image.new('L',(508,534));d=ImageDraw.Draw(a)
  d.text((250,258),k,font=ImageFont.truetype(str(family),373 if i%3==0 else 337),anchor='mm',fill=255,stroke_width=6)
  a=a.transform(a.size,Image.Transform.AFFINE,(1,.22,-58,0,1,0)).rotate([5,-1,0,6][i] if win else [4,-2,5,-4][i],Image.Resampling.BICUBIC)
  z=Image.new('L',mask.size);z.paste(a,(107+i*378,32-i*11));mask=ImageChops.lighter(mask,z)
 if not win:
  for j in [127,218,342,366,420,434]:
   mask.paste(mask.crop((0,j,2080,j+14)),(rd.randint(-37,42),j))
 def layer(color,x,y,alpha):
  a=Image.new('RGBA',mask.size,color);a.putalpha(alpha);u.im.alpha_composite(a,(x*2,y*2))
 b=mask.filter(ImageFilter.MaxFilter(29))
 layer(INK,2,17,b);layer(t,-5,9,b);layer(INK,0,0,b);layer(c,0,0,mask)
 for j in range(297):
  x=rd.randrange(50,920);y=rd.randrange(56,242)
  if mask.getpixel((2*x,2*y))>240:el(INK,x,y,rd.uniform(.5,1.9))
 if win:
  star(P,882,64,4,61,11,13);star(P,74,174,4,40,8,13)
  path(P,9,431,45,427,16,455,32,482,8,494,40,529,15,518,44)
 else:
  for j in range(6):
   x=rd.randrange(130,778);y=rd.randrange(60,235);path(INK,rd.randint(2,4),x,y,x+rd.randint(60,151),y)
  path(P,16,860,39,922,92);path(P,16,921,31,863,96)
 save('Reclaim' if win else 'CutOff',4)
 doc(1190,1080,1)
 x=y=525
 for j in range(78):
  a=rd.uniform(0,2*pi);r=rd.randint(434,632);dx,dy=cos(a),sin(a)
  poly(rd.choice([c,c,c,t,INK]),x+dx*115,y+dy*115,x+dx*r,y+dy*r,x+cos(a+.09)*247,y+sin(a+.09)*247)
 brush(c,-104,772,966,140,-.55,.13)
 brush(INK,-55,857,964,49,-.55,.14)
 spots('#242543',47,126,15,15,33,28,.37)
 spray(t,292,680,301,190,300,6);spray(c,309,304,310,310,460,7)
 check(P,50,117,33,3,8)
 if not win:
  for j in range(15):
   x=rd.randrange(50,600);y=rd.randrange(250,820)
   rect(INK,x,y,x+rd.randint(41,320),y+rd.randint(5,24))
 save('Encore' if win else 'Scratch')
 doc(234,234)
 el(INK,117,117,116);el(P,117,117,110);el(INK,117,117,104);arc(c,4,117,117,96)
 typeat(c,117,58,18,'B B   /   0 0 1')
 typeat(P,117,115,45,'ON AIR' if win else 'OFF AIR')
 if win:
  for j in range(3):star(L,82+34*j,168,5,16-j%2*3,7)
 else:
  for j in range(3):path(R,7,73+34*j,159,91+34*j,177);path(R,7,91+34*j,159,73+34*j,177)
 save('OnAir' if win else 'OffAir')
if __name__=='__main__':
 flare();plate(True);plate(False)
