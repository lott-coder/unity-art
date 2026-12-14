from carve import *
from PIL import Image,ImageDraw,ImageFont
col=['#'+s for s in '233044 344960 516a78 819696 ecdcb9 fff5d7 d24c38 932f2d e9a44e 543031 8b4840 427875 a1c9d4 d8e6e4 fcac8a 151c31 f5d796 773848 a06548 725552 513b39 69806a'.split()]
def start(title,sub):
 global I,d
 I=Image.new('RGB',(3600,2280),'#faf0db');d=ImageDraw.Draw(I)
 origin(0,0);label(51,30,title,34);label(54,90,sub,17,10);l(18,1,(50,127),(1744,127))
def origin(x,y,s=1):
 global px,py,z
 px=x;py=y;z=s
def pt(x,y):return ((px+x*z)*2,(py+y*abs(z))*2)
def l(c,w,*p):
 d.line([pt(*q) for q in p],col[c],max(1,round(w*2*abs(z))),joint='curve')
def o(x,y,a,b,c):
 u,v=pt(x,y);s=2*abs(z);d.ellipse((u-a*s,v-b*s,u+a*s,v+b*s),col[c])
def p(c,*q):d.polygon([pt(*r) for r in q],col[c])
def label(x,y,st,n=20,c=0):d.text(pt(x,y),st,col[c],ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',n*2))
def cv(*a):return spline(a,len(a)*6)
def pen(c,w,*q):l(c,w,*cv(*q))
def tuft(x,y,u,v,b,c,hi):
 pts=cv((x-b*.42,y),(x+b*.65,y+v*.22),(x+u,y+v),(x-b*.58+u*.28,y+v*.5))
 p(c,*pts);pen(hi,b*.059,(x-.3*b,y),(x+.05*b+u*.32,y+v*.48),(x+u,y+v))
def flower(x,y,r):
 for i in range(5):
  a=i*2*pi/5;u=x+sin(a)*r*.54;v=y-cos(a)*r*.54
  o(u,v,r*.398,r*.398,7);o(u,v-r*.056,r*.35,r*.354,6)
  l(14,r*.065,(x,y),(u,v))
 o(x,y,r*.22,r*.22,8);o(x-r*.04,y-r*.07,r*.11,r*.11,5)
def ear(x,y,s):
 q=[(x+u*s,y+v) for u,v in [(-31,0),(-46,-111),(-23,-201),(25,-225),(71,-188),(66,-111),(22,-36),(0,4)]]
 for c,w in [(0,20),(4,13),(5,6)]:p(0,*cv(*q));pen(c,w,*q)
 g=[(x+u*s,y+v) for u,v in [(-18,-21),(-24,-133),(10,-192),(48,-176),(42,-118),(13,-67),(1,-5)]]
 p(17,*cv(*g));pen(10,6,*g)
 for i in range(27):
  a=R(-20,18);tuft(x+s*a,y-23,s*R(2,25),R(-31,-88),R(6,18),pick([1,2,0]),3)
 for i in range(24):
  a=R(-.6,1.65);u=sin(a)*51;v=-158-64*cos(a)
  tuft(x+s*(15+u),y+v,s*R(-3,6),-R(4,18),7,4,5)
 pen(8,5,(x+42*s,y-74),(x+74*s,y-69),(x+59*s,y-50),(x+20*s,y-55))
 for i in range(3):
  u=x+(53+i*8)*s;v=y-30+5*i;l(6,3,(x+54*s,y-58),(u,v));o(u,v,5,6,8);tuft(u,v+6,5,23,6,7,6)
def eye(x,y,s,wake=1):
 def xy(a,b):return (x+s*a,y+b)
 o(x,y,46,36,0)
 if wake:
  for i in range(29):o(x,y+i*.36,35-i*.54,32-i*.49,15 if i<9 else 9 if i<18 else 18 if i<24 else 8)
  for j in range(54):
   a=j*.117;l(pick([8,10] if sin(a)>0 else [9,17]),.94,xy(17*cos(a),17*sin(a)),xy(R(20,26)*cos(a),23*sin(a)))
  o(x,y-1,17,22,15);o(x+8,y-13,7,6,5);o(x+18,y-7,2,2,5);o(x-11,y+19,2,2,5)
 for j in [-1,1]:
  q=[xy(i*44,.5-5*i+sqrt(max(0,1-i*i))*(j*(28 if j==1 else 35) if wake else 8)) for i in np.linspace(-1,1,24)]
  p(1 if j<0 else 2,*q,xy(39,j*39),xy(0,48*j),xy(-38,40*j))
  l(15 if j<0 else 1,6,*q);l(3,1.4,*[(u,v+6*j) for u,v in q])
 for i in range(6):tuft(x-s*(26-i*10),y-52-i*.76,s*(35+i*1.5),-16+4*i,15,4,5)
 for j in range(8):o(x+s*(j%4*9),y+42+8*(j//4)+j%4*1.6,2,2,4)
def nose(x,y,side=0):
 for i in range(25):
  o(x-side*i*1.8,y+i*4,91-i*1.56,76-i*1.39,1 if i<4 else 2)
 for i in range(6):
  pen(3,2,(x-47-i*4,y+i*12),(x-11-i*4,y+i*12-8),(x+30-i*4,y+i*12-2))
 x-=side*46
 o(x,y+102,54,35,10);o(x,y+98,52,30,17)
 for s in [-1,1]:
  u=x+s*22;o(u,y+96,15,19,10);o(u,y+95,14,18,14);o(u,y+98,11,15,9);o(u,y+102,9,11,15)
def face(side=0,sleep=False):
 ear(140+side*12,-86,1);ear(-133+side*51,-95,-1)
 for j in range(13):o(0,-j*1.1,236-j*2,184-j*.7,0 if j<4 else 1)
 for s in [-1,1]:
  for i in range(7):
   for k in range(14):
    a=k*.175-1.04;u=s*(220-15*i)*cos(a);v=145*sin(a)-15
    tuft(u,v,s*(31+R(-24,13)),R(18,72),R(20,44),pick([0,1,1,2]),pick([2,3]))
  x=122*s-side*57;y=-4-s*side*16
  o(x,y+47,67,66,2)
  for i in range(44):tuft(x+R(-55,48),y+R(26,86),s*R(7,51),R(17,46),R(8,19),pick([2,2,3]),3)
  eye(x,y,s,not sleep)
  for j in range(3):pen(4,1.5,(x,y+66+j*6),(x+s*60,y+68+j*8),(x+s*112,y+44+j*18))
 for j in range(22):
  x=R(-68,76)-side*54;tuft(x,R(-183,-148),-27,R(37,74),R(8,29),pick([1,2]),3)
 for s in [-1,1]:pen(8,5,(-side*65,-45),(s*32-side*65,-38),(s*68-side*65,-69))
 flower(-side*65,-87,40);nose(-side*75,45,side)
def rack(x,y,w):
 for i in range(2):
  v=y+i*26;p(7,(x-w+6,v),(x+w-5,v),(x+w-19,v+38),(x+14,v+67),(x-w+19,v+38))
  l(8,4,(x-w+19,v+37),(x+14,v+64),(x+w-19,v+37))
 for i in range(-8,9):
  u=x+i*w/9;v=y+49-abs(i)*2.2
  p(11,(u,v-10),(u+11,v),(u,v+11),(u-11,v));o(u,v,4,4,8)
 for i in range(-5,6):
  u=x+i*w/5.7;l(9,13,(u,y+19),(u,y-19));l(18,6,(u,y+19),(u,y-17));o(u,y-9,5,4,8)
 for i in range(3):l([9,18,9][i],11,(x-w,y-20+i*12),(x+w,y-20+i*12))
 for i in range(-10,11):
  u=x+i*w/10;l(9,4,(u,y-19),(u,y-41));o(u,y-41,3,4,8)
 l(18,3,(x-w,y-39),(x+w,y-39))
def tree(x,y,s):
 rng=random.Random(34)
 def limb(x,y,a,r,w,k):
  u=x+r*cos(a);v=y+r*sin(a);q=[(x,y),((x+u)/2+w*.42,(y+v)/2),(u,v)]
  for c,b in [(20,1),(18,.68),(19,.32)]:pen(c,w*b,*q)
  for i in range(int(w/1.5)):
   z=rng.uniform(-.4,.4)*w;l(pick([9,20,18]),1.2,(x+z,y),((x+u)/2+z+w*.36,(y+v)/2),(u+z*.74,v))
  if k:
   for b in [-1,1]:limb(u,v,a+b*rng.uniform(.27,.88),r*.74,w*.58,k-1)
  else:
   for j in range(12):
    bu=u+rng.uniform(-19,19)*s;bv=v+rng.uniform(-13,13)*s;o(bu,bv,6*s,5*s,pick([14,6,14,4]))
   flower(u,v,9*s)
 for a in [-2.27,-1.46,-.77]:limb(x,y-90*s,a,85*s,29*s,4)
 limb0=cv((x,y),(x+16*s,y-50*s),(x,y-101*s))
 for i in range(43):
  u=(i-21)*s;l(pick([9,20,18,19]),2*s,*[(a+u,b) for a,b in limb0])
def savepic(n):
 a=np.asarray(I).astype(float);a+=np.random.default_rng(39).normal(size=a.shape[:2])[:,:,None]*3;im=Image.fromarray(np.uint8(a.clip(0,255)));im.save('../预览/'+n+'.jpg',quality=96);im.thumbnail((1024,680));im.save('../预览/'+n+'小.jpg',quality=90)
start('满满   /   额心一枝春','01     睁眼前的短停与初醒      ·      蜜色虹膜上暗下透亮，绒束从颧弓往下颌和耳后翻开')
origin(525,734,1.72);face(.74)
origin(1325,310,2.2);eye(0,0,1,0);origin(1325,641,2.2);eye(0,0,1,1)
origin(0,0);label(1500,293,'合睑    0 %',19,10);label(1500,625,'初醒    100 %',19,10)
label(1040,853,'耳根  /  反折白绒压过朱砂耳里');label(1040,900,'眼眶  /  上睑贴着球面后卷，下睑只浅浅下收')
label(1040,947,'鼻吻  /  软端连到鼻背，吸气提起，鼻翼向外张')
label(1040,994,'额纹  /  杏瓣绣片随额骨弧面收边，金蕊高出一层')
savepic('01_初醒')
start('满满   /   伏卧设定与承重','02     足掌贴谷底，鞍底压绒    ·    镇面离地 17 米，站起抬升 5.6 米，肩胛先行，腹部随后收起')
def foot(x,y):
 o(x,y-50,53,58,0);o(x,y-19,50,25,1)
 for j in range(-1,2):o(x+25*j,y-11,16,11,19);o(x+25*j-3,y-14,8,4,18)
def side():
 for j in [-1,1]:foot(161*j,0)
 for i in range(15):o(0,-118-i,302-i,111,0 if i<4 else 1)
 for j in range(302):
  x=R(-266,235);tuft(x,R(-163,-83),R(-31,12),R(20,46),R(10,26),pick([1,2,0]),2)
 for x in [-170,148]:
  o(x,-91,62,74,1)
  for j in range(62):tuft(x+R(-48,44),R(-150,-73),-15,37,18,pick([0,1,2]),2)
 rack(0,-231,238);tree(18,-251,.41)
 o(248,-122,139,108,1);o(340,-94,90,68,2);o(382,-54,63,39,2);o(425,-30,34,23,10);o(441,-31,11,12,15)
 for j in range(88):tuft(R(172,271),R(-200,-88),-40,41,24,pick([0,1,2]),3)
 ear(212,-160,-1);eye(316,-134,1)
origin(338,586,.91);side()
for back in [0,1]:
 origin(1011+490*back,586,.91);o(0,-115,225,116,1)
 for s in [-1,1]:foot(141*s,0)
 for j in range(159):tuft(R(-184,184),R(-145,-74),R(-21,19),R(18,40),25,pick([0,1,2]),3)
 if back:
  for s in [-1,1]:ear(94*s,-155,s)
 rack(0,-233,210);tree(0,-253,.43)
 if not back:origin(1011,477,.557);face()
 else:tuft(0,-132,4,101,48,0,3)
origin(0,0);l(18,1,(56,588),(1737,588));label(76,610,'侧     /   肩胛前倾覆住屈肘，三趾分担重量');label(863,610,'正    /    露出两耳之间的月台');label(1365,610,'背    /    压实的织鞍')
origin(524,804,1.45)
for i in range(254):tuft(R(-272,260),R(32,99),-22,R(36,88),R(12,42),pick([1,2,0]),3)
rack(0,0,263)
origin(0,0)
for j,st in enumerate(['穿梁与铜销   /   纵横梁咬合，梁头外露','夹絮绣垫   /   沿肋侧下垂，红底青菱，双道金线','背长绒   /   受压区变短，外圈沿肩胛向下翻','前掌   /   坐起时仍贴地，肩先松开，腕再伸直']):
 y=745+87*j;l(10,1,(813,y),(1064,y));o(813,y,4,4,6);label(1090,y-15,st)
savepic('02_三视与背鞍')
