from ink import *
from motifs import symbols
from PIL import ImageOps
def tower(x,y,s):
 w=69*s
 for j in [-.72,-.37,.37,.72]:
  rect(x+w*j-4,y-w*.6,8,w*1.02,2,wood);line([(x+w*j-3,y-w*.6),(x+w*j-3,y+w*.42)],gold,1.8)
 rect(x-w*.7,y-w*.72,w*1.4,w*.84,1,'#a0472f')
 for j in [-.56,-.19,.19,.56]:
  rect(x+w*j-w*.135,y-w*.5,w*.27,w*.39,1,gold);line([(x+w*j,y-w*.5),(x+w*j,y-w*.11)],wood,2)
 poly([(x-w*1.16,y-w*.51),(x-w*.43,y-w*1.18),(x+w*.37,y-w*1.21),(x+1.19*w,y-.51*w)],ink)
 curve([(x-w*1.23,y-.57*w),(x-w*.9,y-.39*w),(x+w*.84,y-.43*w),(x+w*1.22,y-.57*w)],gold,4)
 for q in range(9):
  v=(q-4)/4;line([(x+w*v*.39,y-w*1.17),(x+w*v*1.07,y-w*.56)],jade,3)
 line([(x-w*.5,y-w*1.19),(x+w*.46,y-w*1.19)],pale,6)
 for j in [-.86,.86]:
  ellipse(x+j*w,y-w*.23,w*.084,w*.15,apricot,gold,1)
 line([(x-w,y+w*.14),(x+w,y+w*.14)],wood,9)
def pine(x,y,r,c):
 line([(x,y),(x,y-r)],wood,2)
 for j in range(3):
  yy=y-r*(1-j*.22);b=r*(.16+j*.029)
  poly([(x,yy),(x+b,yy+.42*r),(x-b,yy+.42*r)],c)
  line([(x-b,yy+.42*r),(x,yy),(x+b,yy+.42*r)],'#e8d9b5',1.4)
def card(i):
 new(720,300)
 rect(0,0,720,300,0,['#a4ccbe','#f1ba86','#234563'][i])
 dot(178,82,52,[pale,'#ffedb0','#fdf0b4'][i])
 if i==2:
  for j in range(82):star(rand(5,716),rand(5,121),rand(1,5),pale)
 for j,c in enumerate([['#85b5ae','#5f938b','#336968'],['#d38166','#a4645a','#595969'],['#48637c','#3e626d','#1e354d']][i]):
  for k in range(7):
   x=k*138+rand(-50,50);y=rand(30,95)+j*54;r=rand(80,177)
   p=[(x-r,y+r*.94),(x-r*.52,y+r*.35),(x-r*.32,y+r*.25),(x,y),(x+r*.8,y+r*.72),(x+r,y+r*1.3)]
   poly(p+[(x+r,299),(x-r,299)],c)
   poly([p[2],p[3],(x+r*.28,y+r*.25),(x+r*.081,y+r*.134),(x-6,y+r*.18),(x-10,y+r*.117)],'#f0e5cc' if i!=2 else '#bbd7d6')
   if j<2:
    for l in range(4):ellipse(rand(1,717),y+rand(37,72),rand(32,97),rand(1,4),'#f7e6c3' if i!=2 else '#739497')
 for j in range(28):pine(rand(0,720),rand(185,224),rand(25,115),fir if i!=2 else ink)
 poly([(0,216),(720,196),(720,300),(0,300)],['#7fbbb1','#c78456','#366276'][i])
 for k in range(153):
  x=rand(5,705);y=rand(214,300);line([(x,y),(x+rand(3,51),y)],R.choice([sky,pale] if i!=1 else [pink,gold]),rand(.6,2.7))
 if i==0:
  tower(151,193,.86);tower(259,195,.58)
  for x in range(220,641,53):line([(x,193),(x,239)],wood,7)
  line([(200,193),(650,193)],wood,12);line([(200,190),(650,190)],gold,3)
  x,y=477,145
  for r,l in [(103,11),(88,6),(39,5)]:
   dot(x,y,r,None,wood,l);dot(x,y,r-3,None,gold,2)
  for k,(u,v) in enumerate(loop(x,y,102,16)):
   line([(x,y),(u,v)],wood,7);line([(x-2,y),(u-2,v)],'#e38e50',2)
   q=k*pi/8;poly([(u+w*cos(q+a),v+w*sin(q+a)) for a,w in [(0,8),(.8,18),(1.4,17),(3,8)]],wood)
  dot(x,y,22,red,gold,4);dot(x,y,9,wood)
  for f in [-1,1]:line([(477,151),(477+f*44,248)],wood,10)
  for k in range(55):dot(rand(388,551),rand(241,263),rand(1,4),pale)
 if i==1:
  for x in [85,295,585]:line([(x,230),(x,90)],wood,8)
  for x,r in [(85,210),(295,290)]:
   p=bez([(x,92),(x+41,149),(x+r-28,159),(x+r,94)]);line(p,ink,3)
   for k,(u,v) in enumerate(p[1::3]):poly([(u,v),(u+20,v+4),(u+10,v+rand(15,33))],[apricot,gold,jade][k%3])
  tower(214,216,.89);tower(343,220,.6)
  curve([(234,242),(258,103),(434,228),(522,62)],pale,3)
  kite=Image.open('Paint/Kite.png').rotate(-22,expand=True).resize((245*2,245*2))
  im2().alpha_composite(kite,(393*2,-36*2))
 if i==2:
  tower(163,209,.88)
  ellipse(498,246,144,23,ink,gold,4)
  for r in [104,80,67]:dot(498,138,r,None,gold,4)
  for ang in [0,.4,1.43]:
   line([(498-135*cos(ang),138-112*sin(ang)),(498+135*cos(ang),138+112*sin(ang))],apricot,6)
  ellipse(498,138,37,97,None,pale,4);star(498,138,48,gold);star(498,138,26,pale)
  for x,y in loop(498,138,92,12):star(x,y,6,pale)
 for f in [-1,1]:
  x=360+f*360;poly([(x,201),(x-f*96,247),(x-212*f,300),(x,300)],ink)
  for k in range(22):
   u=rand(11,136);leaf(x-u*f,231+.41*u,rand(21,53),rand(10,20),rand(-2.9,-.4),fir,jade,gold)
  for k in range(13):
   u=rand(27,126);bloom(x-u*f,rand(215,243)+.45*u,rand(6,19),rand(0,6),k%3==0)
 a=finish('',8,0,output=False)
 mask=Image.new('L',a.size);dm=ImageDraw.Draw(mask)
 for y in range(1,299):
  m=abs(150-y);l=int((m/150)**4*30)+R.randrange(9)
  dm.line((l,y,720-l-R.randrange(7),y),255,1)
 for x in range(720):
  dm.line((x,0,x,R.randrange(3,10)),0,1);dm.line((x,299,x,299-R.randrange(2,9)),0,1)
 a.putalpha(mask.filter(ImageFilter.GaussianBlur(1.4)));a.save(root/('Scene'+str(i+1)+'.png'))
def im2():
 import ink
 return ink.im
if __name__=='__main__':
 for i in range(3):card(i)
 sheet=Image.new('RGB',(1120,952),'#ecd5ad')
 for i in range(3):
  sheet.paste(Image.open(f'Paint/Scene{i+1}.png'),(0,i*310),Image.open(f'Paint/Scene{i+1}.png'))
 for k,f in enumerate(['Soil','Shoot','Floss','WarmCup','Cloud','FirstStar','Bowl','Kite','Compass','Seed','Dew','Flash','TeaCup','Shell','Locked','Direction']):
  b=Image.open('Paint/'+f+'.png').resize((105,105));sheet.paste(b,(730+(k%3)*115,(k//3)*109),b)
 for y,n in [(666,'Manman'),(804,'Bough')]:
  b=Image.open('Paint/'+n+'.png');b.thumbnail((355,148));sheet.paste(b,(735,y),b)
 sheet.save('Proof/Stamps.jpg',quality=92)


