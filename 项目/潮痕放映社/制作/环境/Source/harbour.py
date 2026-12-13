from atelier import *
import atelier as A
navy='1b2c42'; ink='171e32'; red='e4492d'; gold='f5ab54';cream='ffedc3';brass='ab613b';sea='126370';bulb='fff3ad'
def sky(kind,heading):
 group('Beyond/Infinity',kind)
 h={'Dawn':.85,'Dusk':.94,'Deep':.63}[kind]
 radius=67; height=53 if kind!='Deep' else 38
 for k in range(180):
  def edge(t,v):
   a=radians(heading+t)
   u=.5+t/140 if abs(t)<=70 else (.5+np.sign(t)*(.5-.34*(abs(t)-70)/110))
   return V(sin(a)*radius,(v-1+h)*height+(.35 if kind!='Deep' else -2)+(max(0,v-.79)**2*850 if kind=='Deep' else max(0,v-.8)*90),cos(a)*radius),(u,v)
  t=k*2-180
  for lo,hi in [(-2,0),(0,.79),(.79,.85),(.85,.91),(.91,.96),(.96,1),(1,2)]:
   zz=[edge(t,lo),edge(t+2,lo),edge(t+2,hi),edge(t,hi)]
   face([p for p,u in zz],'ffffff',[u for p,u in zz])
 group('Beyond/RearGradient','Mist')
 rr=65
 for k in range(36):
  t=144+2*k
  for lo,hi in [(-2,0),(0,.07),(.07,.21),(.21,.36),(.36,.72),(.72,2)]:
   pts=[];cc=[]
   for a,v in [(t,lo),(t+2,lo),(t+2,hi),(t,hi)]:
    angle=radians(heading+a);pts.append((sin(angle)*rr,v*rr,cos(angle)*rr))
    palette={'Dusk':['794759','f79782','f88b6e','df6c65','8b4968'],'Dawn':['80bdd6','ffdad3','e8bfda','9fbef4','5085d0'],'Deep':['0c2853','093562','145285','127695','1887af']}[kind]
    color=palette[0 if v<0 else 1 if v<.075 else 2 if v<.31 else 3 if v<.5 else 4]
    cc.append(alpha(color,min(1,(1-abs(a-180)/36)**1.4*1.25)))
   face(pts,cc)
def sliver(x,y,z,w,d,c,skew=.1):
 face([(x-w,y,z),(x-w*.15,y,z+d*.7),(x+w,y,z+d*skew),(x+w*.42,y,z-d*.3)],c)
def water(dusk=False,room=False):
 y=.71 if room else (-.044 if dusk else -.48)
 low='6a506a' if dusk else '136584';hi='f6947b' if dusk else '67dce2'
 group('Water/Bay','Pool' if dusk else 'Ink')
 if dusk:low=alpha(low,.36);hi=alpha(hi,.49)
 if room:
  for x0,x1,z0,z1 in [(-45,45,5.93,46),(4.65,45,-15,5.93)]:
   face([(x0,y,z0),(x0,y,z1),(x1,y,z1),(x1,y,z0)],[low,hi,hi,low])
 for j in range(0 if room else 64):
  a,b=2*pi*j/64,2*pi*(j+1)/64
  face([(0,y,0),(64*cos(a),y,64*sin(a)),(64*cos(b),y,64*sin(b))],[low,mix(low,hi,.69),mix(low,hi,.69)])
 for k in range(4):
  group('Water/Swell'+str(k));drift(.22+rand(0,.26),.012,.07,k%2+2,.5+k*1.7)
  for j in range(510 if not room else 110):
   z=rand(6.6,24) if room else rand(-27,35)
   x=rand(-9,16) if room else rand(-34,33)
   if not room and abs(x)<6 and abs(z)<6:continue
   v=rand(0,1)
   highlight=abs(x+z*.73+1.5)<rand(.3,2.6) and z>2
   c=mix(low,hi,v) if not highlight else choose([cream,'ffce81','fa9a58'])
   if v>.96:c=cream
   if room and z<7.3:continue
   sliver(x,y+.021+k*.005,z,rand(.09,1.6),rand(.035,.34),alpha(c,1),rand(-.4,.45))
def gulls(x,y,z,scale=1):
 for i in range(5):
  p=V(x+rand(-4.6,4.6),y+rand(-.5,1.1),z+rand(-.8,.8));s=rand(.38,.66)*scale
  group('Birds/Tern'+str(i),'Ink',p);drift(1.2,.32,.8,1,i*.45)
  for d in [-1,1]:
   q=p+V(d*s*.36,s*.21,d*s*.14);tip=p+V(d*s,s*.25,d*s*.28)
   face([p,q,tip,q+V(0,-.10*s,0),p-Y*s*.085],['73536a','fff8df','ffe5ce','5f5071','554567'])
  spin(Z,lambda t:.14*sin(t*3+i))
def festoon(a,b,sagged,num,tag,glows=True):
 pts=sag(a,b,sagged,num)
 group('Rigging/Wires');path(pts,.018,navy,5)
 for p in pts[1:-1]:
  rod(p,p-Y*.12,.032,navy,6);ball(p-Y*.165,.069,bulb,6)
 if glows:
  group('Rigging/Luminous','Light')
  for p in pts[1:-1]:
   glow(p-Y*.165-Z*.06,(X+Z*.38)*.22,Y*.23,'ff9e41',.36,12)
   glow(p-Y*.165+X*.075-Z*.067,(X+Z*.64)*.075,Y*.085,'fff4b2',.93,12)
def flag(name,p,w,h,phase):
 group('Breeze/'+name,'Ink',p)
 for i in range(24):
  def point(u,v):
   return p+V(u*w,-v*h*(1-u*.45)-u*h*.33+sin(u*8+phase)*.11*u,sin(u*11+phase)*u*.25)
  a=i/24;b=(i+1)/24;c=mix('ab2d32','ff6a2a',.5+.49*cos(a*10+phase))
  for t,e,co in [(0,.07,'ffbd70'),(.07,.89,c),(.89,1,'f69a48')]:
   face([point(a,t),point(a,e),point(b,e),point(b,t)],co)
 u=(np.asarray(A.g['v'])[:,0]-A.g['pivot'][0])/w
 for k in range(4):
  shape('Gust'+str(k),np.stack([u*.025*np.sin(u*6+k*pi/2),u*.21*np.sin(u*7+k*pi/2),u*.28*np.cos(u*7+k*pi/2)],1),lambda t:.5+.5*sin(t*5-k*pi/2+phase))
def timber(room=False):
 group('Floor/Foundation')
 box(0,-.19,0,9 if room else 13,.34,14 if room else 15,'2a2332' if room else '44364a')
 group('Floor/Planks','Floor')
 for j in range(-23,23):
  z=j*.33; x=-4.5 if room else -6.5;end=-x
  while x<end:
   x1=min(end,x+rand(1.75,4.1))
   if end-x1<.42:x1=end
   l=x+.004;r=x1-.004
   value=rand(.9,1.08)
   def tone(a,b):
    if room:
     strength=.07+.78*exp(-((a-1.8+.33*b)**2+(b+.6)**2)*.15)+.35*exp(-((a+1)**2+(b+2)**2)*.33)
     return mul(mix('543440','e69145',strength),value)
    strength=.22+.5*exp(-((a+2.4+.61*b)**2)*.21)+.23*b/7
    return mul(mix('664863','e99d69',strength),value)
   pts=[(l,-.002,z),(l,-.002,z+.322),(r,-.002,z+.322),(r,-.002,z)]
   face(pts,[tone(a,b) for a,y,b in pts])
   for u in [l+.067,r-.067]:
    for v in [.059,.259]:disk(V(u,.001,z+v),X*.009,Z*.009,'58434a',6)
   for k in range(5):
    u=rand(l+.14,r-.14);v=rand(.028,.299)
    sliver(u,.0004,z+v,min(rand(.1,.9),u-l,r-u),rand(.003,.017),mul(tone(u,z),rand(.77,1.2)))
   x=x1
def wharf():
 begin(3);sky('Dawn',-41);water();timber()
 group('Wharf/RimShadows','Mist')
 for j in range(7):
  z=2.47*(j-3)
  for s in [-1,1]:
   x=6.3*s
   if j==3 and s>0:continue
   glow(V(x,.009,z),X*.46,Z*.6,'3e293e',.66,16)
   if s<0:
    face([(x,.008,z-.093),(x,.008,z+.09),(x+1.06,.008,z-.35),(x+1.06,.008,z-.53)],'533b5552')
 group('Wharf/Jetty')
 box(-3.3,-.36,11.55,19.8,.42,8.0,'825150')
 for j in range(-5,6):
  for x in [-6.3,6.3]:
   z=j*2.47
   if x>0 and j==0:
    box(x,.44,z+1.235,.105,.12,2.5,'a26a56')
    continue
   box(x,-.34,z,.21,2.43,.23,'63424a');box(x,.72,z,.26,.13,.28,'c1805c')
   for y in [.51,.58]:box(x,y,z,.225,.04,.25,'e5c198')
   if j<5:box(x,.44,z+1.235,.105,.12,2.5,'a26a56')
   for y in [-.07,-.23]:box(x,y,z,.28,.08,.29,navy)
   if j<5:rod((x,-.28,z),(x,-1.6,z+2.47),.09,'584255')
 for x in [-12,-10,-8,-6,-4,-2,0,2,4,6]:
  box(x,-.43,13.5,.4,1.5,.4,'50384a')
 frame(-5.43,0,0)
 group('Theatre/Masts')
 for j in range(27):
  z=7.64+.28*j
  box(2.14,-.13,z,19.46,.041,.268,choose(['995857','ac6862','a86254']))
 for x in [-7,-5,-3,0,3,6,9]:
  box(x,-.83,7.76,.26,1.53,.26,navy)
  rod((x,-1,7.76),(x+1.32,-.18,7.76),.087,navy)
 for s in [-1,1]:
  x=-.6+s*4.76
  rod((x,-1,13.5),(x,6.18,13.5),.14,navy,12,.076)
  for y in [.36,1.32,5.35,5.94]:
   rod((x,y,13.5),(x,y+.14,13.5),.146,brass,10)
  ball((x,6.21,13.5),.14,gold)
  for j in range(22):
   y=j*.236
   rod((x-.21,y,13.25),(x+.21,y,13.25),.019,'914945',6)
  for dx in [-.21,.21]:rod((x+dx,0,13.25),(x+dx,5.48,13.25),.024,'534357',6)
  for z in [8.4,15.4]:rod((x,5.92,13.5),(-.6+s*5.8,-.2,z),.023,navy,6)
  for j in range(12):
   y=.63+j*.41;rod((x,y,13.5),(x-s*.32,y,13.49),.024,'995342',5)
 for y in [.42,5.3]:
  rod((-5.75,y,13.5),(4.55,y,13.5),.09,'5f4153',10)
 group('Theatre/Sail')
 def pt(u,v):return V(-5.1+9*u,.55+4.62*v-.14*sin(pi*u),13.5+.34*sin(pi*u)*sin(pi*v)+.046*cos(46*u))
 for i in range(56):
  for j in range(12):
   pts=[pt((i+u)/56,(j+v)/12) for u,v in [(0,0),(0,1),(1,1),(1,0)]]
   face(pts,[mul(mix('eda798','fff4cf',max(0,.9-((p[0]+2.2)/7)**2-((p[1]-2.75)/4.8)**2)),.989+.012*sin(i*.86)) for p in pts])
 for t in [0,1]:
  path([pt(u,t)-Z*.02 for u in np.linspace(0,1,32)],.036,'bc6751',6)
  path([pt(t,v)-Z*.02 for v in np.linspace(0,1,12)],.031,'bc6751',6)
 for s in [-1,1]:
  frame(-5.43,0,0)
  flag('Signal'+str(s),V(-.6+s*4.76,6.04,13.5),1.49,.52,s*.3)
  frame()
  for j,z in enumerate([-11,-4.4,3.7,11.2]):
   x=s*6.38
   if s<0 and j==3:continue
   group('Rigging/Posts');rod((x,-.8,z),(x,4.43,z),.069,'723f41',10,.05)
   rod((x,3.3,z),(x,3.45,z),.077,cream,8)
   ball((x,4.51,z),.113,brass)
   if j not in [1,3]:flag('Quay'+str(s)+'_'+str(j),V(x,4.38,z),1.46,.58,j*.64)
   if j:festoon((x,4.12,prev),(x,4.12,z),.66,16,j)
   prev=z
 festoon((-6.38,4.12,3.7),(-10.79,5.65,13.5),.81,19,1)
 # stacked rocky headland with sea grass and striped lighthouse
 frame(-37,0,12.9)
 group('Beyond/Promontory')
 for j in range(52):
  a=rand(-7,7);b=rand(-2.6,2.6)
  h=max(.15,1.64-abs(a)*.22+rand(-.3,.43))
  ball((a,-.5,b),(rand(.6,2),h,rand(.63,1.7)),choose(['554f68','775e71','776074','716881']),6)
  if h>1:ball((a,h-.8,b),(.94,.54,.96),choose(['495969','46746a','557467']),6)
 group('Beyond/Beacon')
 for j in range(6):rod((0,.78+j*.69,0),(0,1.47+j*.69,0),1-j*.076,'ffead3' if j%2==0 else 'db493a',14,.924-j*.076)
 for y,r,c in [(4.81,.92,navy),(5,.8,'b64446'),(5.19,.46,'ffdc82'),(5.86,.77,navy)]:
  rod((0,y,0),(0,y+(.72 if y==5.19 else .19),0),r,c,12)
 rod((0,6,0),(0,6.52,0),.73,red,14,.045);rod((0,6.35,0),(0,6.9,0),.038,ink)
 for k in range(10):
  x,z=.67*cos(k*pi/5),.67*sin(k*pi/5);rod((x,5,z),(x,5.88,z),.038,navy,5)
 frame();gulls(-24,4.65,17)
 light('First sunlight',(-5,8,4),'ffdebe',1.08);light('Sea bounce',(1,3,-1),'b7e5ff',1.1,8)
 finish()



def mirror(src,label,color,tint=.36):
 group('Reflections/'+label)
 for name in src:
  g=A.groups[name];pts=np.array(g['v'])
  if len(pts)==0:continue
  pts[:,1]=-pts[:,1]-.03
  pts[:,0]+=.043*np.sin(pts[:,1]*34+pts[:,2]*3.2)
  pts[:,2]+=.05*np.sin(pts[:,1]*22+pts[:,0]*4.4)
  pts[:,3:7]=(1-tint)*pts[:,3:7]+col(color)*tint
  base=len(A.g['v']);A.g['v'].extend(pts.tolist());A.g['tri'].extend((base+np.array(g['tri'])).tolist())
def lamp(p,name,high=1.7):
 group('Pier/Standards')
 rod(p-Y*.42,p+Y*high,.069,navy,8,.045)
 for y,r,h,c in [(0,.17,.25,navy),(.25,.128,.06,gold),(high-.2,.09,.08,brass),(high-.08,.15,.09,navy)]:
  rod(p+Y*y,p+Y*(y+h),r,c)
 q=p+Y*(high+.13)
 ball(q,.189,'ffdf91',10);disk(q+V(.081,0,-.16),V(.111,0,.053),Y*.13,'fff5bb',14)
 group('Pier/Lanterns','Light');glow(q+V(.13,0,-.19),V(.67,0,.35),Y*.72,'ff9a3b',.54,18)
def plaza():
 begin(1);sky('Dusk',-49);water(True)
 # submerged floor, translucent glaze above the reflected silhouettes
 group('Floor/Underwater')
 box(0,-8,0,118,.15,118,'45354f')
 group('Floor/Grout','Pool')
 for j in range(-10,10):
  for k in range(-10,10):
   x,z=j*.82,k*.82
   c=rand(.86,1.06)
   def tone(a,b):
    t=.16+.29*exp(-((a+b-1.8)**2)*.22)+.13*sin((a+b)*1.4)+.23*(b+5)/12
    return alpha(mul(mix('4c506e','ed9770',t),c),.52)
   pts=[(x,-.002,z),(x,-.002,z+.806),(x+.806,-.002,z+.806),(x+.806,-.002,z)]
   face(pts,[tone(a,b) for a,y,b in pts])
   face([(x,-.002,z+.806),(x,-.002,z+.82),(x+.82,-.002,z+.82),(x+.82,-.002,z+.806)],'413650cd')
   face([(x+.806,-.002,z),(x+.806,-.002,z+.806),(x+.82,-.002,z+.806),(x+.82,-.002,z)],'413650cd')
 group('Pier/Steps')
 for j in range(5):
  box(.8,-.43+.14*j,8.37+.43*j,12,.79,.48,'514359')
  box(.8,-.031+.14*j,8.37+.43*j,12,.034,.48,'c47964')
 box(.8,.12,11.95,12,.78,3.2,'534154')
 for j in range(14):
  x=-5.15+j*.904
  for k in range(5):box(x,-.014+.14*k,8.16+.43*k,.895,.043,.062,'ad736d' if k%2 else 'cf856b')
  if j%3==0:
   box(x,.112,8.12,.17,.76,.21,'5d4052')
   box(x,.47,8.12,.225,.058,.23,'c2825d')
 for x in [-5.31,6.91]:
  for z in [8.43,10.4,13.2]:
   y=0 if z<9 else .52;box(x,y+.08,z,.46,.7,.48,'8d6268')
   lamp(V(x,y+.43,z),'');group('Pier/Steps')
 for x,z in [(-7.9,-4),(-7.9,6.33),(5.5,7.9),(7.9,-4),(-7,-7.9)]:
  lamp(V(x,0,z),'')
 group('Pier/Queue')
 for j in range(4):
  x=-6.48;z=-3.8+1.5*j
  rod((x,-.1,z),(x,.88,z),.04,'3f2e48');rod((x,.01,z),(x,.07,z),.16,brass)
  ball((x,.91,z),.086,'ffbf64')
  if j:path(sag((x,.79,z-1.5),(x,.79,z),.27,10),.032,'8a2935')
 # Clock kiosk
 frame(-9.68,0,1.93,-41)
 group('Office/Joinery')
 box(0,.46,0,4.12,1.02,3.14,'154553')
 box(0,1.72,0,4.02,1.59,2.92,'502c39')
 for j in range(26):
  x=(j-12.5)*.15
  box(x,.47,-1.595,.142,.84,.07,choose(['245063','306067','224959']))
 for s in [-1,1]:
  for z in [-1.53,1.53]:
   box(s*1.97,1.49,z,.23,3.21,.21,'aa3131')
   box(s*2,1.42,z-.112,.036,2.97,.022,'ff9855')
   for y in [.13,.86,2.48,2.93]:box(s*1.97,y,z,.3,.095,.3,brass)
  for k in range(6):
   z=(k-2.5)*.458;box(s*2.04,1.74,z,.065,1.36,.423,'a55338' if k%3 else '573140')
   box(s*2.09,1.74,z-.22,.05,1.4,.036,gold)
  box(s*2.05,1.87,0,.12,.041,2.79,brass)
 for y,w,h,d,c in [(.07,4.36,.16,3.31,'64414a'),(.21,4.18,.052,3.25,'db8144'),(.89,4.28,.127,3.43,brass),(.963,4.33,.046,3.49,'ffc368'),(2.57,4.34,.17,3.38,'811f2d'),(2.71,4.46,.099,3.48,gold),(2.85,4.61,.18,3.54,'912532'),(2.974,4.72,.066,3.61,'f69852')]:
  box(0,y,0,w,h,d,c)
 for i in range(9):
  x=(i-4)*.39
  face([(x-.18,1,-1.50),(x-.18,2.5,-1.50),(x+.18,2.5,-1.50),(x+.18,1,-1.50)],['efa24d','482c40','542732','b55733'] if i!=4 else ['3e3040','311e33','311e33','543443'])
  box(x-.195,1.74,-1.54,.042,1.56,.096,brass)
  box(x-.193,1.74,-1.60,.014,1.56,.016,'ffbd69')
  if i!=4:box(x,1.65,-1.56,.37,.036,.046,gold)
 # embossed rising fan
 p=V(0,.29,-1.657)
 for a in np.arange(11)*pi/11:
  face([p,p+.51*V(cos(a+.032),sin(a+.032),0),p+.51*V(cos(a+.24),sin(a+.24),0)],['b66b42',cream,'e99344'])
 group('Office/Marquee')
 for i in range(15):
  x=(i-7)*.241;c='f95634' if i%2==0 else 'ffdfaa'
  face([(x-.12,2.61,-1.6),(x-.12,2.29,-2.19),(x+.12,2.29,-2.19),(x+.12,2.61,-1.6)],c)
  face([(x-.12,2.29,-2.19),(x-.12,2.16,-2.19),(x+.12,2.16,-2.19),(x+.12,2.29,-2.19)],mul(c,.79))
  disk(V(x,2.16,-2.19),X*.119,Y*.101,mul(c,.79),14)
 for k in range(23):disk(V((k-11)*.19,2.844,-1.782),X*.053,Y*.053,'fff0a4',10)
 for j in range(5):box(0,3.03+j*.1,-1.46,3.04-j*.34,.19,.4,'c1322a')
 p=V(0,3.24,-1.81)
 for j,(r,c) in enumerate([(.666,'7b2531'),(.61,gold),(.555,'352537'),(.496,'ffe098')]):disk(p-Z*j*.012,X*r,Y*r,c,44)
 for i in range(12):
  u=V(cos(i*pi/6),sin(i*pi/6),0)
  rod(p+u*.38-Z*.05,p+u*.466-Z*.05,.014,ink,5)
 for t,l in [(.28,.298),(2.23,.404)]:rod(p-Z*.056,p+V(l*cos(t),l*sin(t),-.056),.025,ink)
 for s in [-1,1]:
  rod((s*1.97,1.79,-1.49),(s*1.97,1.79,-1.98),.048,'51324a')
  ball((s*1.97,1.939,-1.98),.173,'ffda7c')
  group('Office/Lightspill','Light');glow(V(s*1.97,1.94,-2.15),X*.67,Y*.67,'ff982c',.56);group('Office/Marquee')
 frame()
 # wheel in mist
 frame(-7.3,3.83,26.5,-18)
 group('Beyond/Boardwalk')
 box(0,-3.8,.3,15,.65,3,'513a54')
 for x in range(-7,8):box(x,-4.3,.3,.31,1.36,2.8,navy)
 for x in [-2.34,2.34]:
  rod((x,-4,-.32),(0,0,-.32),.112,'553651')
  rod((x,-4,.32),(0,0,.32),.112,'553651')
 group('Beyond/FerrisWheel','Ink',O)
 for z in [-.25,.25]:
  for r,w,c in [(3.59,.054,'653a55'),(3.37,.037,'77435c'),(1.24,.041,'813d59')]:ring(V(0,0,z),X*r,Y*r,w,c,68)
 for k in range(20):
  t=k*pi/10;u=V(cos(t),sin(t),0)
  rod(O,u*3.54,.022,'68425b',5)
  rod(u*1.21,V(cos(t+.314),sin(t+.314),0)*3.36,.012,'72445c',4)
  p=u*3.54;rod(p-Z*.23,p+Z*.23,.177,'ad4448',8);disk(p-Z*.24,X*.122,Y*.113,'f29356',8)
 disk(-Z*.33,X*.35,Y*.35,'813e50');disk(-Z*.34,X*.22,Y*.22,'fed06f')
 frame()
 group('Beyond/FishermansRow')
 for k in range(17):
  x=rand(-32,-17) if k<11 else rand(2,22);z=rand(12,24);h=rand(.8,2.37);w=rand(1.6,3.65)
  box(x,h/2,z,w,h,2,choose(['805266','a26166','88576a']))
  box(x,h,z,w+.24,.18,2.3,'4f3c55')
  for a in [-1,1]:
   face([(x-w*.5,h,z+a),(x+w*.5,h,z+a),(x,h+.78,z+a)],'9b5560')
   face([(x+a*w*.58,h,z-1.25),(x,h+.8,z-1.25),(x,h+.8,z+1.25),(x+a*w*.58,h,z+1.25)],'563458' if a==1 else '723c55')
   box(x+a*w*.48,h*.42,z-1,.097,h,.12,'3c3151')
  box(x+w*.28,h+.44,z,.23,1.47,.37,'63425e')
  for j in [-1,0,1]:box(x+w*.26*j,h*.59,z-1.02,.22,.42,.05,choose(['ffae5e','49354f']))
 mirror(['Office/Marquee','Office/Joinery','Pier/Standards','Pier/Queue','Beyond/FerrisWheel','Pier/Steps'],'DrownedBuildings','6c445b',.25)
 for i in range(4):
  group('Water/Foam'+str(i),'Glass');drift(.13,0,.09,2+i%2,i*.9)
  for j in range(580):
   x=rand(-8.7,7.7);z=rand(-6.4,8.2)
   k=abs(x+z-.3)
   strong=k<rand(.32,1.71)
   c=choose(['ffde84','ffc167','ffad65']) if strong else choose(['fed8a0','624d72','ff9d70','a6abc2'])
   sliver(x,.004+i*.0006,z,rand(.031,.38),rand(.023,.116),alpha(c,(.76 if strong else .39)*(.42 if abs(x)<2.5 and abs(z)<3.5 else 1)),rand(-.6,.6))
 for i in range(3):
  group('Water/Sunpath'+str(i),'Mist');drift(.073,0,.091,3,i*1.74)
  for j in range(110):
   z=rand(-5.8,9);x=-z*1.036-.12+rand(-1.4,1.4)
   sliver(x,.015,z,rand(.039,.26),rand(.021,.113),alpha(choose(['ffd689','ffb453','fff6b6']),rand(.19,.74)*(.42 if abs(z)<3 else 1)))
 for i in range(3):
  group('Water/Breakers'+str(i),'Glass');drift(.09,0,.139,3,i*2)
  for x,z in [(-7,1.46),(-5.31,8.43),(-6.53,-1.5),(-7.9,6.3)]:
   r=.42+i*.31;ring(V(x,.012+i*.001,z),X*r,Z*r*.73,.029,alpha('ffb684',.57),36,.8,5.83)
 gulls(-17,4.2,20,.87)
 light('Honey light',(-6,7,5),'ffbc94',1.04);light('Water fill',(3,3,-2),'a8bfff',1.38,9)
 finish()


