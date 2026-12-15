"""World coordinates are X,Y,Z. Mesh groups stay independent for animation and return visits."""
from kit import *
scarlet=0xbc3924;bronze=0xc69a55;jade=0x2e8881;clay=0xc9aa7a;coal=0x543835
def post(x,y,z,h=1,c=wood,R=.1):
 beam((x,y,z),(x,y+h,z),R,c,'beam',7)
 for t in [.075,h-.07]:beam((x,y+t,z),(x,y+t+.062,z),R*1.12,bronze,'silk',7)
def flagline(a,b,dip,n,style='names',s=1,light=False):
 f=cord(a,b,dip,.023,0x895333,12)
 for i in range(n):
  x,y,z=f((i+.5)/n)
  if style=='names':
   w=.42*s;L=s*u(.88,1.49);c=choose([0xf75e3b,0xffc671,0xffeed2])
   shadeRoll=choose([1,1.02,.96])
   badge=['moon','seven','stoneName','river','bean','rain','boat','mountain'][(i+(0 if n>4 or x<0 else 4))%8]
   face([(x-w*.45+.14,y-L,z-.13),(x+w*.5+.14,y-L-.04,z-.17),(x+w*.5,y,z),(x-w*.5,y,z)],shade(c,shadeRoll),badge,.2)
   wall(x+.134,y-L-.127,z-.14,w,.31,c,'torn')
  elif style=='mail':
   wall(x,y-.261*s,z,.68*s,.459*s,milk,'letter',.19)
   wall(x,y-.046*s,z-.03,.091,.16,red)
  else:
   lantern(x,y-.37*s,z,.57*s,choose([0xff9d36,0xff702d,0xff4e1a]) if style=='fest' else (0x68fff1 if i%3==0 else 0xff6c43),.85,light)
   beam((x,y,z),(x,y-.17*s,z),.019,coal)
def bell(x,y,z,s=1):
 # suspension, turned bronze lip, knocker and silk draw
 hoop(x,y,z,[(a*s,b*s) for a,b in [(0,.57),(.15,.57),(.22,.47),(.93,.41),(1.11,.23),(1.14,.09)]],0x9c854a,'wave',.14,16)
 for j in [.1,.27,.78,.95]:
  q=(.59 if j<.25 else .48 if j<.75 else .439)*s
  hoop(x,y,z,[(j*s,q),((j+.055)*s,q)],gold,'silk',.3,16)
 for i in range(12):
  a=i*tau/12
  beam((x+.44*s*cos(a),y+.38*s,z+.44*s*sin(a)),(x+.425*s*cos(a),y+.7*s,z+.425*s*sin(a)),.035*s,bronze,'silk',5)
 beam((x,y-.18*s,z),(x,y+1.36*s,z),.079*s,dark)
 wall(x,y-.41*s,z,.12*s,.52*s,red,'torn',.2,.04)
def contour(x,z,X,Z,Y,col=0x84745e):
 length=math.hypot(X-x,Z-z);count=math.ceil(length/1.53)
 for i in range(count):
  def p(q):return (x+(X-x)*q/count,z+(Z-z)*q/count)
  a,b=p(i);c,e=p(i+1);h=Y(a,b);H=Y(c,e)
  face([(a,-.54,b),(c,-.54,e),(c,H,e),(a,h,b)],shade(col,u(.81,1.12)),'cliff')
  if i%2==0:
   beam((a,h-.08,b),(c,H-.08,e),.085,0x9b9a5c,'moss',5)
def paving(x,X,z,Z,y,c,t):
 grid(x,X,z,Z,y,c,t,9,8)
def H(x,z):return float(np.interp(z,[-6,-2,1,5,8,12],[.8,2,2,3.2,3.2,4.2]))
def country():
 group('OldTrail')
 # Two heights of cliff, stepped dirt path
 for x,X,m in [(-20,-5,-11),(5,21,-4)]:
  for a,b in zip([-11,-6,-2,1,5],[-6,-2,1,5,8]):
   if b<=m:continue
   paving(x,X,max(m,a),b,H,0xc8b883,'earth')
  contour(x,m,X,m,H)
  for q in [x,X]:contour(q,m,q,8,H)
 for a,b in [(8,12),(12,17)]:paving(-4,21,a,b,H,0xbbaa87,'stone')
 contour(-4,8,-4,17,H);contour(21,8,21,17,H);contour(-4,8,5,8,H)
 for x,X in [(-20,-5),(5,21)]:
  for j in range(88):
   a=u(x+.16,X-.16);b=u(-10.79 if x<0 else -3.79,7.83)
   if (x<0 and abs(a+6.45)<1.1) or (x>0 and abs(a-10)<1.8):continue
   flat(a,H(a,b)+.024,b,u(.33,1.07),.27,0x877753,'lost')
 for j in range(45):
  z=-10.57+j*.408;x=-6.41-max(0,-z-1)*.504
  pts=[]
  for xx,zz in [(x-1.28,z-.18),(x+1.23,z-.18),(x+1.13,z+.19),(x-1.39,z+.19)]:
   xx+=u(-.12,.12);pts.append((xx,H(xx,zz)+.028,zz))
  face(pts,shade(0xc3b9a4,u(.83,1.14)),'lime')
 for j in range(23):
  z=1+j*.28;x=10-.31*z
  face([(x+d,H(x,z+v)+.035,z+v) for d,v in [(-1.37,0),(1.37,0),(1.31,.24),(-1.38,.24)]],0xbbac8c,'stone')
 group('Creek')
 flat(0,0,0,148,148,0xffffff)
 group('StreamStairs')
 grid(-2.25,2.25,1,5,lambda x,z:.08+.78*(z-1),0x9db3a3,'slate',10,8)
 for j in range(14):
  z=1+j*4/14;block(0,.08+.78*(z-1),z,4.45,.071,.09,0xc6cab8,'lime')
 for s in (-1,1):
  contour(2.25*s,1,2.25*s,5,lambda x,z:.08+.78*(z-1))
  for j in range(8):
   rock(s*2.71,.18+j*.32,1.45+j*.47,u(.38,.73))
 group('UpperBridge')
 grid(-5,5,5,8,3.2,0xbd7542,'plank',9,7)
 for z in [5.09,7.91]:
  block(0,2.99,z,10,.37,.18,dark)
  for X in [-4.83,-2.63,2.63,4.83]:post(X,2.8,z,1.13)
  for a,b in [(-4.83,-2.63),(2.63,4.83)]:
   cord((a,3.81,z),(b,3.81,z),.14,.041)
   beam((a,2.03,z),(b,3.01,z),.121,wood)
  for a in [-4.76,4.76]:
   beam((a,-.34,z),(a,3.16,z),.18,dark);beam((a,1.34,z),(a*.55,3.12,z),.13,wood)
 group('BrokenBridge')
 for s in (-1,1):
  grid(min(5*s,2.6*s),max(5*s,2.6*s),-2,1,2,0xc98a4c,'plank',6,7)
  for a in range(9):
   z=-1.84+a*.33;X=s*u(2.03,2.6)
   face([(2.68*s,1.99,z-.143),(X,u(1.38,1.91),z-.13),(X-s*.13,1.74,z+.104),(2.68*s,1.99,z+.143)],wood,'beam')
  for z in [-1.88,.89]:
   beam((s*5.1,1.85,z),(s*2.51,1.85,z),.14,wood)
   post(s*4.75,-.23,z,3.02);post(s*2.78,1.69,z,1.2)
   beam((s*4.75,.31,z),(s*2.83,1.85,z),.107,dark)
   cord((4.81*s,2.55,z),(2.79*s,2.67,z),.33,.048)
   cord((s*2.77,2.58,z),(s*2.29,.37,z-.42),.4,.026)
  post(5.25*s,2,1.05,2.42);post(2.84*s,1.93,1.05,2.42)
  flagline((5.27*s,4.29,1.05),(2.84*s,4.29,1.05),.18,4)
  lantern(s*5.29,3.73,1.14,.54,0xff711b,.97)
 group('BellTiers')
 for j,(x,y) in enumerate([(-9.4,3.5),(-13.5,4.9),(-17.7,6.3)]):
  grid(x-1.7,x+1.7,.9,4.1,y,0xbf7141,'plank',7,7)
  for z in [.96,4.04]:
   block(x,y-.17,z,3.51,.32,.28,scarlet);block(x,y-.054,z-.17,3.55,.047,.048,gold)
   for a in [-1,1]:
    X=x+1.49*a
    post(X,2,z,y-2,dark,.127)
    beam((X,2.12,z),(x,y-.19,z),.105,wood)
    if z==4.04:
     post(X,y,z,1.55 if j<2 else 3.25,scarlet,.13)
     if j!=2:bell(X,y+.67,z,.53)
  if j<2:beam((x-1.63,y+1.49,4.04),(x+1.63,y+1.49,4.04),.092,wood)
  for x1 in [x-1.54,x+1.54]:flat(x1,y+.015,2.5,.112,3.16,0xf9b555)
  flat(x,y+.012,2.5,1.55,1.55,0xf5b767,'round')
 group('BellTower')
 beam((-19.47,9.41,4.07),(-15.94,9.41,4.07),.157,wood)
 bell(-17.7,7.49,4.12,1.39)
 for a in [-1,1]:
  post(-17.7+a*1.44,2.95,6.74,6.66,wood,.17)
  beam((-17.7+a*1.44,8.57,4.05),(-17.7+a*.81,9.39,4.05),.144,scarlet)
  for z in [4.01,6.71]:
   lantern(-17.7+a*1.75,8.96,z,.45,0xff9d42,.82)
 eave(-17.7,9.63,5.45,5.76,4.87,1.35,0x50747c)
 eave(-17.7,10.81,5.45,3.68,3.25,1.16,0x598183)
 hoop(-17.7,11.88,5.45,[(0,.31),(.18,.14),(.48,.21),(.66,.094),(1.31,.02)],gold,'silk',.26,9)
 group('NightBells')
 for x,y in [(-9.4,3.5),(-13.5,4.9),(-17.7,6.3)]:
  for k in (-1,1):
   lantern(x+k*1.48,y+.43,1.06,.51,0x7dffe7,.93,False)
  flat(x,y+.024,2.5,1.217,1.217,0x85ffe0,'bloom',.61)
 group('PostHouse')
 block(9,1.94,20,29,4.46,6.01,0x766355,'cliff')
 house(11.65,4.2,21.07,13.7,5.94,1,0x713222)
 for x in [5.7,6.6,11.75,14.98,17.36]:
  wall(x,6.5,17.4,1.87,1.41,0x79a041,'vine1')
  wall(x,7.34,18.36,1.62,1.66,0x434b47,'lost',0,1.12)
 sign(10.61,6.72,17.12,1.39,1.36,'post',gold,dark)
 for x in [4.95,9.38]:
  post(x,4.17,16.91,2.67)
 flagline((4.95,6.8,16.91),(9.38,6.8,16.91),.32,7)
 for x in (13.01,14.33,15.66,16.96):post(x,4.18,16.81,2.11,wood,.066)
 for y in (4.47,4.99,5.52,6.052,6.36):block(15,y,16.81,4.22,.095,.51,wood)
 block(15,5.32,17.026,4.13,1.88,.08,dark)
 for nm in ['MailWaiting','MailReply']:
  group(nm)
  for j in range(3):
   for k in range(6):
    if nm=='MailReply' and (j+k)%3==0:continue
    wall(13.36+k*.655,4.73+j*.523,16.65,.554,.35,0xcaaa78 if nm=='MailWaiting' else milk,'letter',.07 if nm=='MailWaiting' else .42)
  if nm=='MailReply':flagline((13,6.74,16.56),(17,6.74,16.56),.107,6,'mail',.86)
 group('RidgeDay')
 for x,z in [(-15,-7.66),(-14,-7.61),(15.61,6.5),(5.46,15.99)]:
  basket(x,H(x,z),z,.91);pot(x-.55,H(x,z),z+.08,.88)
 group('RidgeSides')
 for x,z in [(-15,-4.1),(-5.3,4.48),(4.8,8.4),(16.11,4),(18,16.4),(-1.74,15.96),(-6.19,-10)]:
  pole(x,H(x,z),z,2.44,1 if x<0 else -1)
 for i in range(21):
  x=-29+i*3;z=26.75 if x>-6 else 15.7
  rock(x,1,z,u(3.6,7.51),0x616c61)
  tree(x,3.69,z-.44,u(5.6,10.07),i%3!=1)
 for j in range(22):
  x=-30+j*3;z=34 if x>-5 else 24
  rock(x,4.5,z,u(6,12),0x637675)
 for x,z,h in [(-20,-8,6.2),(-18.51,-3.6,5.65),(-13,7,6.37),(18.56,-3.77,6.34),(20.81,7.94,7.27),(1.52,16.75,6.79),(19.51,16.61,6.12),(-21.12,5.22,6.86)]:
  tree(x,H(x,z),z,h,True)
 for s in (-1,1):
  for i in range(27):
   z=u(-14,18) if s>0 else u(-14,10)
   x=s*u(21.68,25.65);rock(x,H(x,z)-1.34,z,u(1.84,4.97))
   if i%4==0:tree(x,H(x,z),z,5.25,i%3==0)
 for j in range(60):
  X=u(-4,23);Z=u(-11.89,-4.5)
  if X<5 and X>-4:continue
  rock(X,-.14,Z,u(.22,1.54),0x737766)
  if j%4==0:wall(X,.57,Z,1.46,1.75,0x9d9e41,'marsh',0,.48)
 for i in range(130):
  x=u(-18.78,19);z=u(8.12,16.56) if x>=-4 else u(-10.7,7.76)
  if -5<x<-4:continue
  for j in range(4):
   X=x+u(-.33,.33);Z=z+u(-.28,.28)
   flat(X,H(X,Z)+.045,Z,.21,.136,choose([0xed7323,0x992b1d,0xffc449]),'fleck')
 for x,z in [(-14,-9.8),(-7.43,7.87),(-18.86,-2.7),(14.24,5.4),(20,3.6),(-3,16)]:
  for j in range(7):wall(x+u(-.81,.82),H(x,z)+.54,z+u(-.28,.28),1.24,1.77,0x899043,'bamboo',0,.37)


def deck(x,X,z,Z,y,col=0xc3885a):
 grid(x,X,z,Z,y,col,'plank',12,9)
 for a in [z+.06,Z-.06]:
  block((x+X)*.5,y-.263,a,X-x,.49,.187,0x8c4e32,'plank')
  block((x+X)*.5,y-.066,a,X-x,.1,.22,0xb58454,'beam')
  for b in np.linspace(x+.24,X-.24,max(2,int((X-x)/1.77)+1)):
   beam((b,-.28,a),(b,y-.072,a),.167,0x583835,'beam',7)
   beam((b,y-.22,a),(b,y-.17,a),.18,0xdbb768,'silk',7)
 for a in (x+.06,X-.06):
  block(a,y-.246,(z+Z)/2,.144,.47,Z-z,wood)
  for b in np.linspace(z+.33,Z-.33,max(2,int((Z-z)/2))):post(a,-.18,b,y+.09,wood,.137)
 for a in [x+.13,X-.13]:flat(a,y+.01,(Z+z)/2,.12,Z-z-.2,0xefbd69)
 for b in [z+.12,Z-.12]:flat((x+X)/2,y+.011,b,X-x-.21,.11,0xffbd61)
def sail(x,y,z,w,h,tint):
 # Ribbed junk sail, asymmetric mast and painted waves.
 def p(i,j):
  return (x+i*w+.13*j*w,y+j*h+(i-.33)*j*.89,z-.67*sin(i*pi)*sin(j*pi)+i*.82)
 for j in range(6):
  a=j/6;b=(j+1)/6
  for i in range(4):
   f=i/4;g=(i+1)/4
   face([p(f,a),p(g,a),p(g,b),p(f,b)],shade(tint,1+i*.039),'wave' if j==2 else 'cloth',.03,[(f,1),(g,1),(g,0),(f,0)])
   beam(p(f,a),p(g,a),.043,wood,'silk',5)
   if j==5:beam(p(f,b),p(g,b),.048,wood)
  for f in (0,1):beam(p(f,a),p(f,b),.046,wood)
def fan(x,y,z,s,tint):
 for i in range(16):
  def p(t,r):return(x+cos(t*pi)*s*r,y+sin(t*pi)*s*r,z-.071*r)
  a=i/16;b=(i+1)/16
  face([p(a,.31),p(b,.31),p(b,1),p(a,1)],shade(tint,.8 if i%2 else 1.11),'wave',.16)
  beam(p(a,0),p(a,1),.018,gold,'silk',4)
  beam(p(a,1),p(b,1),.032,gold,'silk',4)
 wall(x,y+.13,z-.09,s*.79,s*.79,gold,'bloom',.36)
def port():
 group('Tide')
 flat(0,0,0,155,155,0xffffff)
 group('Arrival')
 deck(-19,-5,-12,-5,1)
 for i in range(12):
  x=-19+i*1.23
  if i%4==0:
   post(x,0,-11.98,1.58,wood,.149)
   if i<8:cord((x,1.46,-11.98),(x+4.92,1.46,-11.98),.28,.037)
 for x,z in [(-18,-9.24),(-6,-11.37),(-17.49,-6.32)]:
  pot(x,1,z,.92,0x576e6c);basket(x+.62,1,z,.75);pole(x-.62,1,z,2.37,-1,0xff6733)
 group('TwinRafts')
 for x in [-10.5,10.5]:
  deck(x-7.5,x+7.5,-5,5,1,0xca9764 if x<0 else 0xb07955)
  for s in (-1,1):
   for z in [-4.96,4.96]:
    X=x+s*7.35
    post(X,.32,z,1.04,coal,.147)
    if z>0:pole(X,1,z,2.84,s,0xff6340)
   for j in (2.58,4.39):
    post(x+s*7.47,0,j,1.5)
    post(x+s*7.47,0,-j,1.42)
   for z in [-4.38,2.58]:cord((x+s*7.47,1.36,z),(x+s*7.47,1.36,z+1.72),.196,.037)
   for z in [-4.19,4.19]:
    flat(x+6.7*s,1.032,z,.86,.91,0xd59f64,'bloom')
  for z in [-4.68,4.68]:flat(x,1.027,z,14.61,.31,0x218f88 if x>0 else scarlet,'wave')
  for n in range(72):
   X=x+u(-6.98,6.98);Z=u(-4.38,4.38)
   flat(X,1.015,Z,u(.16,.93),u(.057,.17),0xf3bf75 if n%2 else 0x643b2f,'lost')
 flat(-10.5,1.043,0,8.71,8.71,0xf7ce84,'round');flat(-10.5,1.041,0,3.14,3.14,scarlet,'martial')
 flat(10.5,1.042,0,4.51,4.51,0xd1a373,'bloom')
 for z in [-1.39,1.39]:beam((-3.34,.66,z),(3.34,.66,z),.167,wood)
 for j in range(16):
  x=-3+(j+.5)*.375
  block(x,.91,0,.364,.18,3.22,shade(0xc99359,u(.86,1.12)),'beam')
 for z in [-1.49,1.49]:
  for x in [-2.89,0,2.89]:post(x,.1,z,1.31,wood,.081)
  for x in [-2.89,0]:cord((x,1.33,z),(x+2.89,1.33,z),.21,.036,0xb89261)
 group('MastLoft')
 deck(-14,-8,5,8,2.3);deck(-12,-3,8,12,3.6)
 x=-10.79
 beam((x,0,12.09),(x,13.83,12.09),.271,0x723731,'beam',9,.114)
 for h in [3.71,5.46,7.93,10.66,13.46]:
  for k in [0,.12]:beam((x,h+k,12.09),(x,h+k+.077,12.09),.262,bronze,'silk',8)
 sail(-16.54,4.47,11.61,5.28,7.49,0xcf5339)
 sail(-10.32,6.98,12.04,3.24,4.17,0xf5c779)
 for x1,y1,z1 in [(-14.52,1.5,4.88),(-3.03,4,11.96),(-17.72,1,5),(-5.66,3.55,12)]:
  cord((x,12.88,12.09),(x1,y1,z1),.77,.04,0xb8946e)
 for i in range(8):beam((-11.38,3.86+i*.37,11.92),(-10.36,3.86+i*.37,11.92),.049,wood)
 for a in [-11.38,-10.36]:beam((a,3.64,11.92),(a,6.7,11.92),.034,bronze)
 for z in [8.16,11.84]:
  post(-3.27,3.46,z,1.59)
  lantern(-3.27,5.08,z,.52,0x74fce5,.86)
 for i in range(3):
  x=-5.43+i*.62
  for j in [-1,1]:beam((x,3.638,10+j*.57),(x+.56,3.638,10),.051,0xffcc74,'silk',4,e=.26)
 group('OperaBarge')
 grid(8,15,5,8,lambda x,z:1+(z-5)*1.6/3,0xc68454,'plank',10,6)
 for x in [8.13,14.87]:
  beam((x,.91,4.93),(x,2.51,8.09),.127,wood)
  for a in [0,1]:post(x,.74+a*1.62,5+3*a,1)
  cord((x,1.67,5),(x,3.26,8),.17,.041)
 deck(3,19,8,14,2.6,0x9a4d37)
 def prow(i,s,t):
  return (11+i*(1-.121*t),2.6+.047*max(0,abs(i)-8)**2-t*3.08,11+s*(3.19-.14*max(0,abs(i)-8)**2)*(1-.33*t))
 for s in [-1,1]:
  for j in range(-12,12):
   for k,c in enumerate([0xf0b25c,0x982b2c,0x65322c,0x482930]):
    t=k/4;T=(k+1)/4
    if s==-1 and  -3<=j<4 and k==0:continue
    face([prow(j,s,T),prow(j+1,s,T),prow(j+1,s,t),prow(j,s,t)],c,'wave' if k==0 else 'plank')
   if s==1 or j<-3 or j>=4:beam(prow(j,s,0),prow(j+1,s,0),.084,bronze)
   if s==1 and (j<-8 or j>=8):face([prow(j,-1,0),prow(j+1,-1,0),prow(j+1,1,0),prow(j,1,0)],wood,'plank')
  X=11+12*s
  beam((X,.53,11),(X+.7*s,4.29,11),.168,scarlet,'beam',6,.086)
  fan(X+.38*s,3.5,10.14,.87,0xef923e)
  for x in [11+7.51*s,11+9.51*s]:pole(x,2.66,12.97,2.48,s,0xff943a)
 for x in (4.12,17.91):
  flat(x,2.624,10,1.71,1.71,0xffda7a,'round')
 group('OperaHall')
 block(11,1.24,16.03,14,2.58,4.38,dark,'plank')
 house(11,2.6,16.72,13.83,4.14,1,0xab2822)
 eave(11,6.32,16.87,8.65,4.29,1.51,0x347d83)
 for x in [4.68,7.07,14.93,17.32]:
  post(x,2.56,14.1,3.49,scarlet,.146)
  for a in [-.34,.34]:
   wall(x+a,4.47,14.07,.71,3.55,0xb8242d,'curtain',.1,.13)
  lantern(x,5.42,13.68,.56,0xff922f,.83)
 block(11,5.57,14.32,13.91,.16,.33,scarlet)
 fan(11,3.24,13.98,2.53,0xbb3343)
 for i in range(6):
  x=8.29+i*1.08
  wall(x,5.68,13.84,1.08,.52,0x19817a,'wave',.16)
 for x in [5.44,16.62]:
  pot(x,2.6,13.61,.82,jade)
  for i in range(7):wall(x+u(-.36,.36),u(3.31,4.18),13.49,.41,.4,choose([milk,0xff6469,0xe96539]),'bloom')
 group('DayMatch')
 for x in [-16.18,-5.04]:
  post(x,1,5.16,3.72)
  sign(x,3.35,5.14,1.12,2.15,'martial',milk,scarlet)
  beam((x,1.89,5.29),(x,1.89,4.52),.654,red,'cloth',12)
  beam((x,1.89,4.52),(x,1.89,4.46),.57,milk,'silk',14)
  wall(x,1.89,4.43,1.03,1.03,dark,'round')
 group('NightSong')
 for x in [3.41,10.87,18.46]:
  post(x,2.66,14.36,4.41)
 for x in [3.45,10.98]:flagline((x,6.98,13.78),(x+7.5,6.98,13.78),.82,8,'song',1.14,False)
 for x in [-16.57,-4.96,4.67,16.37]:
  post(x,1,5.12,2.05,wood,.074)
  for j in range(3):lantern(x,2.87-j*.55,5.03,.46,0xff803a if j%2 else 0x69e9ed,.87,False)
 for s in [-1,1]:
  for j in range(4):
   lantern(11+s*(2.14+j*.31),3.39+j*.36,13.64,.58,0xff5849,.95,False)
 group('LateBoat')
 skiff(11.76,-6.12);skiff(16.87,-6.39)
 group('SeaLane')
 for x,z in [(-20.26,2.38),(22.14,-4.3),(-11.67,17.25),(-4,15),(-24,-8),(1,19)]:skiff(x,z)
 for x,z,ss in [(-24,8,8.53),(-20,18,6.68),(24,8,6.61),(5,23,6.66),(-2,23,7.51),(27,1,5.19)]:
  beam((x,-.33,z),(x,ss+2.44,z),.134,wood)
  sail(x-4.65,1.48,z-.97,4.72,ss,choose([0x9d7464,0xe6bf84,0x2c848d]))
  block(x,.57,z,10,1.41,2.67,0x794039,'plank')
  for i in range(3):lantern(x-3.66+3.17*i,1.58,z-1,.47,0xffaa4d,.62,False)
 for i in range(18):
  x=-35+i*4.21
  rock(x,0,u(25,30),u(5,11),0x658685)
  if i%2==0:house(x,.81,24.36,6.73,3.17,r(1,3),wood,False)
 for i in range(33):
  x=u(-26,27);z=u(-19,-11)
  if abs(x+12)<9 or abs(x)<4:continue
  rock(x,-.29,z,u(.4,1.27));wall(x,.48,z,.79,1.3,0x738853,'marsh',0,.28)


def carp(x,y,z,s,flip):
 # Paper carp made from transverse bamboo frames, two split tail fins and gilt scales
 def p(q,h,d=0):return (x+flip*q*s,y+h*s,z+d*s)
 path=[(-1,.04,.014),(-.76,.02,.31),(-.33,.08,.44),(.09,.16,.39),(.58,.17,.19),(.85,.15,.13)]
 def oval(a,k):
  q,h,f=a;return p(q,h+f*sin(k*tau/10),f*cos(k*tau/10)*.84)
 for j,(a,b) in enumerate(zip(path,path[1:])):
  for k in range(10):
   face([oval(a,k),oval(b,k),oval(b,k+1),oval(a,k+1)],0xffdb74 if k>=6 else (0xf55019 if j!=1 else 0xff9620),'wave',.72)
   beam(oval(b,k),oval(b,k+1),.012*s,0xf8b44d,'silk',4,e=.62)
 for q in (-1,1):
  face([p(.76,.08),p(.79,.2),p(1.36,.17+.4*q),p(1.15,.13+.07*q)],0xef341b,'cloth',.71)
 face([p(-.47,.43),p(-.19,.73),p(.51,.59),p(.29,.42)],0xff5d1f,'torn',.62)
 face([p(-.18,.02,-.37),p(.47,-.43,-.63),p(.32,-.03,-.34)],0xff9639,'wave',.81)
 beam(p(-.664,.105,-.34),p(-.664,.105,-.43),.094*s,ink,'silk',9)
 beam(p(-.688,.12,-.43),p(-.688,.12,-.47),.028*s,milk,'silk',7,e=.87)
 for q in (-.61,.41):
  beam(p(q,.06),p(q,1.17),.021,bronze)
 cord(p(-.84,-.04),p(-1.51,-.57),.2*s,.019,0xffcf53)
def finale():
 group('FestivalStreet')
 for x in (-9.45,9.45):
  for a in [-1,1]:
   X=x+.95*a;post(X,1.3,4.48,3.39,scarlet)
   lantern(X,4.06,4.48,.61,0xff701e,.9)
  beam((x-1.6,4.66,4.48),(x+1.6,4.66,4.48),.078,wood)
  carp(x,3.48,4.28,1.025,1 if x>0 else -1)
 for x,z in [(-8.86,-3.36),(8.41,-3.81),(-19.88,1.89),(20.67,2.09)]:
  y=ground(x,z)
  post(x,y,z,3.11,scarlet)
  for j in range(3):
   X=x+(-1 if j==1 else 1)*.36;Y=y+2.64-j*.64
   beam((x,Y+.25,z),(X,Y+.25,z),.038,bronze)
   lantern(X,Y,z,.49,0xff4f22 if j!=1 else 0xffbb46,.83,False)
  wall(x,y+.36,z,1,1.07,0xf57b35,'bloom',.61)
 group('FestivalRoof')
 for x in [-10,-3.4,3.4,10]:
  post(x,1.38,4.77,2.29,scarlet,.079)
 for a,b in [(-10,-3.4),(-3.4,3.4),(3.4,10)]:
  flagline((a,3.59,4.77),(b,3.59,4.77),.21,7,'fest',.79)
 for x in [-14.5,-7.19,0,7.19,14.5]:
  post(x,1.32,10.38,5.92,scarlet,.075)
  hoop(x,7.16,10.38,[(0,.165),(.14,.13),(.55,.025)],gold,'silk',.64,7)
  if x<14:
   flagline((x,7.07,10.38),(x+7.22,7.07,10.38),.89,7,'fest',1.12)
   if abs(x)<10:
    for j in range(3):
     X=x+2.22+j*1.31
     wall(X,5.09,10.32,.63,1.45,scarlet,'curtain',.16)
     wall(X,5.16,10.27,.54,.54,gold,'bloom',.56)
 group('FestivalPier')
 for x,s in [(1.1,-1),(4.9,1)]:
  for z in [-8.72,-13.95]:
   post(x,.48,z,2.82,scarlet,.087)
   beam((x,3.2,z),(x+s*2.51,3.2,z),.074,dark)
   beam((x,2.42,z),(x+s*.63,3.2,z),.058,wood)
   carp(x+s*1.34,2.13,z,.91,s)
   lantern(x+s*2.46,2.84,z,.47,0xffc761,.86,False)
  for j in range(8):
   z=-7.67-.87*j
   flat(x+s*.44,.03,z,.65,.63,0xf39240,'bloom',.53)
   hoop(x+s*.44,.036,z,[(0,.085),(.18,.125),(.214,.061)],0xff9b31,'lamp',.8,6)
 group('OldLampTurn',(1.4,3.26,-4.3))
 x,y,z=1.4,3.26,-4.3
 for a in [-1,1]:
  block(x,y+a*.518,z,.787,.096,.652,dark)
  block(x,y+a*.456,z,.705,.03,.619,gold,'silk',.56)
  for b in [-1,1]:beam((x+a*.303,y-.46,z+b*.285),(x+a*.303,y+.46,z+b*.285),.023,wood)
  beam((x+a*.29,y+.554,z),(x,y+.728,z),.015,gold)
  wall(x+a*.21,y-.82,z,.068,.57,0xe1ad69,'cloth',.28)
 block(x,y,z,.62,.908,.55,0xffc253,'lamp',.92)
 wall(x,y,z-.287,.602,.887,0xffe5a2,'name',.97)
 wall(x,y,z+.287,-.602,.887,0xffe5a2,'home',.97)
 beam((x,y-.55,z),(x,y-1.09,z),.041,0xb43c29,'silk',6,.076)
 group('LetterEnding')
 for a,b in [(-10,-3.4),(-3.4,3.4),(3.4,10)]:
  flagline((a,3.37,4.36),(b,3.37,4.36),.34,9,'mail',.96)
 group('AnswerEnding')
 picked=[]
 for i in range(240):
  x=u(-22,22);z=u(-23,-8.94)
  if abs(x-3)<3.21 and z>-15.73:continue
  if z>-12.8 and abs(x)<7:continue
  if len(picked)>=88:break
  if any((a-x)**2+(b-z)**2*.57<1.33 for a,b in picked):continue
  if abs(x-9.65)<1.42 and abs(z+16.4)<1.3:continue
  picked.append((x,z));q=u(.48,1.23)
  hoop(x,0,z,[(0,.19*q),(.12*q,.35*q),(.156*q,.28*q),(.173*q,0)],0xd75122,'silk',.45,7)
  hoop(x,.14*q,z,[(0,.149*q),(.28*q,.196*q),(.39*q,.11*q),(.39*q,0)],choose([0xff9031,0xffcb50,0xffedaa]),'lamp',.92,7)
  for m in range(5):
   v=m*tau/5;X=x+.25*q*cos(v);Z=z+.25*q*sin(v)
   face([(X+.127*q*sin(v),.13*q,Z-.127*q*cos(v)),(X-.127*q*sin(v),.13*q,Z+.127*q*cos(v)),(x+.371*q*cos(v),.31*q,z+.371*q*sin(v))],0xff561f,'silk',.69)
  for m in range(8):
   flat(x+u(-.105,.105),.022,z-q*(.33+m*.107),q*u(.09,.53),q*u(.026,.084),shade(0xff9626,1-m*.09),'silk',.62)
  answers.append((x,.37*q,z,1.98*q,1,255,137,51))
answers=[]
def details(area):
 random.seed(178)
 if area=='YanHuiRidge':
  group('RidgeSides')
  # irregular cut-bank fringe and a second line of limestone below the path
  for x0,x1,z in [(-20,-5,-11),(5,21,-4)]:
   for i in range(36):
    x=u(x0,x1);q=u(.38,1.18);a=z-u(0,.87)
    rock(x,-.17,a,q,0x64746b)
    if i%3==0:wall(x,.27,a-.43,.85,1.2,0x8b9838,'marsh',0,.32)
    if i%2==0:wall(x,H(x,z)-.2,z-.13,1.36,.91,0x828c4a,'vine2')
  for j in range(18):
   x=u(6,19);z=u(-12,-8)
   rock(x,-.38,z,u(.67,1.64))
   if j%2==0:wall(x,.48,z,1.39,1.93,0xa5b548,'marsh',0,.41)
  for i in range(18):
   x=u(-20,-6);z=u(-16,-12)
   rock(x,-.2,z,u(.46,1.43))
  for a in [-1,1]:
   for i in range(19):
    z=-10.27+i*.609
    if a==1 and z<-4:continue
    x=5.09*a;rock(x,H(x,z)-.368,z,u(.39,.64),0x687465)
    if i%2==0:wall(x,H(x,z)-.34,z,.54,1.05,0x809143,'vine1',0,.1,.37)
  for x,z in [(-16.61,-2.46),(-19.31,6.78),(17.1,-2.88),(20.28,6.94),(4.31,16.78),(18.5,16.77)]:
   for i in range(6):
    X=x+u(-.76,.76);Z=z+u(-.49,.53)
    rock(X,H(X,Z)-.14,Z,u(.34,.77))
    wall(X,H(X,Z)+.4,Z,1.23,1.6,0x89a446,'bamboo',0,.34)
  for i in range(20):
   x=u(-22,22)
   if -1<x<16:continue
   tree(x,3.76,19.81 if x>-5 else 13.72,u(4.37,7.89),i%2==1)
  group('BellTiers')
  for j,(x,y) in enumerate([(-9.4,3.5),(-13.5,4.9),(-17.7,6.3)]):
   for z in (1.07,3.93):
    block(x,y-.318,z,3.46,.139,.204,wood)
    for a in [-1,1]:
     X=x+a*1.45
     beam((X,y-.56,z),(x+a*.72,y-.12,z),.092,wood)
     beam((X,y-.26,z),(X,y-.126,z),.185,bronze,'wave',7)
    if j>0:
     beam((x-1.46,2.12,z),(x+1.46,y-.41,z),.085,wood)
     beam((x+1.46,2.12,z),(x-1.46,y-.41,z),.085,wood)
   if j>0:cord((x, y+1.27,4.07),(x+4.12,y-.1,4.07),.37,.028)
  group('PostHouse')
  for x in [4.87,8.84,12.71,17.73]:
   beam((x,4.21,17.22),(x,6.84,17.22),.119,0x65402d)
   for d in [-.49,.49]:beam((x,6.15,17.22),(x+d,6.79,17.22),.074,wood)
  for x in [5.32,12.45,17.39]:
   wall(x,6.57,17.14,1.74,1.61,0x6c8540,'vine0')
   for j in range(3):wall(x+.32*j,6.87,17.22,.27,.76,0xa45b39,'torn',0,.17)
  group('RidgeSides')
  # Split cedar handrails run along the cliff, opening at both crossings.
  for x,zs in [(-5.19,[-7.26,-5.55,-3.69,-2.27]),(-5.19,[1.48,2.93,4.44]),(5.22,[1.44,2.92,4.45]),(20.38,[.04,2.15,4.35,6.13])]:
   last=None
   for z in zs:
    y=H(x,z)
    beam((x,y-.14,z),(x+.06,y+u(.7,.96),z),.084,wood,'beam',6)
    for t in (.26,.59):
     beam((x+.028,y+t,z),(x+.029,y+t+.062,z),.108,clay,'reed',6)
    if last:
     X,Y,Z=last
     for t in (.26,.59):beam((X,Y+t,Z),(x,y+t,z),.054,wood,'beam',5)
    last=x,y,z
  # Clumps of mountain grass and individual fallen maple leaves, below an ankle.
  for X,Z in [(-16,-7.21),(-13,-4.04),(-17,6.68),(-10,-2.39),(-10.28,7.44),(-12,-.05),(-5.33,-4.62),(-5.68,3.88),(5.85,2.03),(6.38,-3.47),(14.72,-2.59),(18.22,1.48),(16.73,4.82),(13.33,6.8),(20,7.1),(1.32,16.5),(18.5,16.62),(-18.8,-9.76)]:
   for j in range(15):
    x=X+u(-1.07,1.07);z=Z+u(-.62,.62)
    if abs(x)<5 and z<8 or x>5 and z< -3.98:continue
    y=H(x,z)
    if j%3==0:rock(x,y-.077,z,u(.083,.284),0x93784e)
    for k in range(6):
     dx=u(-.24,.24);dz=u(-.21,.21)
     face([(x+dx-.063,y-.147,z+dz),(x+dx+.063,y-.147,z+dz),(x+1.43*dx,y+.075+u(0,.36),z+dz*1.42)],choose([0x949c41,0xb0ab45,0xb17632,0x657730]),'silk')
  for x,z in [(-13.1,-5.72),(-9.34,-6.18),(-11,-1.36),(12,-3.01),(16.81,6.44),(17,14.97),(1.92,15.28),(-16.55,5.42),(7,4.78)]:
   for j in range(48):
    X=x+u(-1.72,1.72);Z=z+u(-.85,.85)
    flat(X,H(X,Z)+.052,Z,.118,.117,choose([0xed7721,0xda4711,0xffcd41,0x9e4312]),'bloom',.09)
  # Bracket the lower return stair and keep the central stepping strip clear.
  group('StreamStairs')
  for a in [-1,1]:
   x=2.224*a
   for i in range(4):
    z=1+i
    beam((x,.14+.78*i,z),(x,.14+.78*(i+1),z+1),.106,0xa5946a,'lime',5)
    block(x,.16+.78*i,z,.257,.445,.267,0x728171,'stone')
    block(x,.43+.78*i,z,.338,.105,.314,0xaba78b,'lime')
 elif area=='TingChaoPort':
  group('SeaLane')
  for x,z in [(-24,8),(-20,18),(24,8),(5,23),(-2,23),(27,1)]:
   for a in [-1,1]:
    X=x+a*5
    for t in [-1,1]:
     face([(X,0,z+t*1.33),(X+a*2.12,1,z+t*.22),(X+a*2.22,2.14,z+t*.24),(X,1.26,z+t*1.33)],0x6e382c,'plank')
     beam((X,1.26,z+t*1.33),(X+a*2.22,2.14,z+t*.24),.09,wood)
   flagline((x-4.44,2.22,z-1.4),(x+4.44,2.22,z-1.4),.455,5,'fest',.67)
   for v in [-4.44,4.44]:post(x+v,1,z-1.31,1.36)
  group('MastLoft')
  for x,X,z,y in [(-14,-8,5,2.3),(-12,-3,8,3.6)]:
   for t in np.arange(x+.5,X-1,2.5):
    beam((t,y-.2,z),(t+1.79,.14,z),.119,wood)
    beam((t,.14,z),(t+1.79,y-.2,z),.119,wood)
   wall((x+X)/2,y-.16,z-.094,X-x,.32,0x388279,'wave',.25)
  group('TwinRafts')
  for x in [-10.5,10.5]:
   for j in range(5):
    X=x-5.79+j*2.91
    wall(X,.73,-5.09,2.8,.37,scarlet if x<0 else jade,'wave',.31)
    beam((X-1.38,.35,-5.1),(X+1.38,.35,-5.1),.099,wood)
   for j in [-1,1]:
    X=x+6.97*j
    for z in [-3.77,3.77]:
     hoop(X,1.03,z,[(0,.23),(.183,.23),(.21,.14)],bronze,'wave',.18,9)
   for j in range(6):
    flat(x-5.4+j*2.16,1.03,4.66,.117,.5,0xf8bf4b)
  group('Arrival')
  for X in [-17.71,-7.8]:
   for i in range(3):
    x=X+i*.56
    beam((x,.46,-12.22),(x,.86,-12.22),.205,0x734434,'reed',9)
  flagline((-18.92,1.72,-12.1),(-14.08,1.72,-12.1),.23,5,'fest',.51)
  group('OperaHall')
  for i in range(7):
   x=8.43+i*.85
   wall(x,3.02,13.79,.86,.34,0xf1a957,'wave',.24)
  for s in [-1,1]:
   for x in [11+s*4.23,11+s*6.11]:
    block(x,2.42,7.81,1.71,.22,.086,0xef9553)
    wall(x,2.07,7.718,.51,.51,gold,'bloom',.21)
def run(area):
 random.seed(440)
 {'YanHuiRidge':country,'TingChaoPort':port,'LanternFinale':finale}[area]();details(area)
