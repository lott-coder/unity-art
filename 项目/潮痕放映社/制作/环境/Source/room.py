from harbour import *
oak='743e31';cocoa='462536';wood='a15934';rust='a34028';cyan='254558'
def hall():
 timber(True)
 group('Shell/Lining')
 box(0,4.07,0,9.2,.2,13,oak)
 box(0,2,-6.44,9,4,.14,oak)
 box(-4.54,2,0,.2,4,13,cocoa)
 # timber for the back wall, continuous clerestory through the east corner
 for j in range(36):
  x=-4.5+.125+j*.25
  c=choose(['572e2d','67342c','764032','70332a'])
  if x<1.75:box(x,2.01,5.86,.247,4.02,.2,c)
  else:
   box(x,.31,5.86,.247,.62,.2,c)
   box(x,3.69,5.86,.247,.63,.2,c)
 for j in range(50):
  z=-6.5+.125+j*.25
  c=choose(['6c3d2e','6b3326','7d4232'])
  if z<-.9:box(4.56,2,z,.21,4,.247,c)
  else:
   box(4.56,.31,z,.22,.62,.246,c)
   box(4.56,3.7,z,.2,.61,.247,c)
 for z in [-5,-2,1,3.3,5.52]:
  box(0,3.74,z,9,.26,.21,cocoa)
  box(0,3.59,z,9,.036,.24,wood)
  for x in [-4.32,4.32]:
   box(x,1.94,z,.22,3.87,.2,oak)
   rod((x,2.79,z),(.81*x,3.65,z),.108,oak,4)
 for y in [.1,.62,2.87,3.36]:
  box(3.07,y,5.65,2.8,.094,.21,wood)
  box(4.31,y,2.35,.24,.094,6.6,wood)
  if y==.62:
   box(3.05,y+.067,5.58,2.91,.041,.39,'f7a157')
   box(4.19,y+.067,2.35,.43,.041,6.6,'d78e4f')
 for x in [1.74,3.05,4.38]:box(x,2,5.64,.063,2.69,.12,oak)
 for z in [-1,.2,1.55,2.88,4.16]:box(4.32,2,z,.084,2.78,.065,oak)
 for x in [-4.38,-3.02,-2.62,1.7,4.37]:box(x,2,5.48,.17,4,.25,'4a2a2d')
 for x in [-4.34,4.32]:
  for y in [.18,.47,3.55]:box(x,y,0,.25,.083,12,oak)
 group('Screen/Frame')
 box(-.42,2.08,5.405,4.07,2.54,.11,'261d29')
 for x in [-2.425,1.585]:box(x,2.08,5.31,.042,2.49,.075,'ed9c54')
 for y in [.86,3.3]:box(-.42,y,5.31,4.04,.04,.075,'bd703e')
 group('Screen/Blank')
 for i in range(24):
  for j in range(14):
   pts=[];colors=[]
   for u,v in [(0,0),(0,1),(1,1),(1,0)]:
    a=(i+u)/24;b=(j+v)/14
    pts.append((-2.35+a*3.86,.931+2.29*b,5.304))
    colors.append(mix('895449','ffdb96',exp(-3.72*((a-.58)**2+(b-.53)**2))))
   face(pts,colors)
 group('Screen/Velvet')
 for j in range(41):
  x=-2.91+j*.112
  box(x,3.55,5.23,.115,.48,.12+rand(0,.18),choose(['791f28','ae3022','812020']))
  box(x,3.318,5.11,.116,.048,.08,gold)
 for s,x in [(-1,-2.65),(1,1.69)]:
  for j in range(5):
   box(x+s*j*.081,1.74,5.24,.093,3.31,.13+rand(.01,.21),choose(['7f2728','9e372c','611f27']))
   box(x+s*j*.081,1.13,5.06,.091,.11,.09,brass)
def seats():
 for j in range(3):
  z=2.08+1.03*j
  group('Auditorium/Row'+str(j))
  for i in range(5):
   x=.34+i*.739+.10*j
   if j==0 and i==4:continue
   cloth=choose(['b4412b','ae3128','993c2c','a73525'])
   for s in [-1,1]:
    a=x+s*.302
    for b in [-.16,.22]:
     rod((a,.005,z+b),(a,.58,z+b),.031,'2d2027')
     box(a,.026,z+b,.139,.049,.127,'201b27')
    box(a,.601,z+.05,.094,.082,.64,wood)
    box(a,.647,z+.05,.091,.016,.59,gold)
    rod((a,.39,z-.19),(a,.844,z-.251),.035,brass)
   box(x,.407,z+.064,.55,.119,.47,'6b3030')
   box(x,.48,z+.07,.532,.047,.461,cloth)
   for d,c,w in [(0,oak,.309),(-.042,'ed9151',.297),(-.055,cloth,.282)]:
    p=V(x,.84,z-.25+d)
    pts=[p-X*w-Y*.37+Z*.066,p-X*w]+[p+V(w*cos(a),.119*sin(a),-.015*sin(a)) for a in np.linspace(pi-.16,.16,10)]+[p+X*w,p+X*w-Y*.37+Z*.066]
    face(pts,[mul(c,.58 if t[1]<.57 else 1.1) for t in pts])
   for s in [-1,1]:disk(V(x+s*.25,.769,z-.32),X*.016,Y*.016,gold,8)
   box(x,.865,z-.33,.11,.054,.018,brass)
   disk(V(x,.867,z-.341),X*.018,Y*.018,'ffcf82',8)
   group('Auditorium/SoftShadows','Glass');glow(V(x,.007,z),X*.59,Z*.58,'28192b',.81,16)
   group('Auditorium/Row'+str(j))
def projection():
 frame(-.615,0,1.435,37)
 group('Lantern/Stand')
 box(0,.865,0,1.14,.117,1.1,wood);box(0,.926,0,1.16,.038,1.136,'c77542')
 box(0,.676,0,1,.29,1,oak)
 for s in [-1,1]:
  box(s*.239,.672,-.518,.434,.21,.057,'77362a');box(s*.239,.677,-.573,.147,.041,.051,gold)
  for q in [-1,1]:box(s*.438,.33,q*.43,.112,.66,.13,oak)
 group('Lantern/Contact','Glass');glow(V(.04,.009,-.08),X*.98,Z*.84,'2c1025',.75)
 group('Lantern/Stand')
 for j in range(4):rod((.33,.955+j*.034,-.331),(.33,.986+j*.034,-.331),.157,choose(['876146','506072','bb7746']),22)
 group('Lantern/Housing')
 box(0,1.029,0,.56,.144,.89,cyan);box(0,1.116,0,.52,.035,.87,brass)
 box(0,1.356,0,.425,.452,.76,'244459')
 for y in [1.171,1.562]:
  box(0,y,0,.458,.052,.821,'c28141')
  box(0,y+.03,0,.451,.014,.813,'fcc065')
 for x in [-.196,.196]:box(x,1.367,-.391,.023,.39,.025,brass)
 for y in [1.255,1.303,1.351,1.399,1.447]:
  box(0,y,-.391,.267,.024,.019,ink)
  box(.223,y,-.192,.02,.022,.236,ink)
 for s in [-1,1]:
  for y in [1.192,1.533]:disk(V(s*.167,y,-.404),X*.019,Y*.019,gold,10)
  rod((0,1.46,0),(0,1.88,s*.334),.058,navy,8)
  rod((-.08,1.875,s*.334),(.123,1.875,s*.334),.061,brass)
  p=V(.085,1.875,s*.334);group('Lantern/Reel'+str(s),'Ink',p)
  for dx in [-.064,.064]:
   a=p+X*dx
   ring(a,Z*.313,Y*.313,.032,'ffc665',44)
   ring(a+X*.004,Z*.302,Y*.302,.022,'ad6338',44)
   ring(a+X*.006,Z*.263,Y*.263,.019,'412b2b',44)
   for j in range(6):
    t=j*pi/3
    v=Z*cos(t)+Y*sin(t);u=-Z*sin(t)+Y*cos(t)
    face([a+v*.054-u*.032,a+v*.26-u*.021,a+v*.26+u*.021,a+v*.054+u*.032],['935028','ffe1a6','ffc563','b57239'])
   disk(a+X*.01,Z*.106,Y*.106,'dd9147',20);disk(a+X*.015,Z*.064,Y*.064,'243953',18)
  rod(p-X*.11,p+X*.11,.035,gold)
  spin(A.M@X,lambda t:t*4)
  group('Lantern/Housing')
 for t in [-1,1]:
  for j in range(5):
   box(.227,1.267+.046*j,.188,.026,.017,.177,'171a26')
 for j in range(2):
  for k in range(4):
   box(.23,1.202+k*.088,-.33+.58*j,.026,.023,.024,gold)
 rod((.26,1.24,-.001),(.31,1.24,-.001),.081,brass)
 rod((.31,1.24,-.001),(.32,1.24,-.001),.035,gold)
 for z,r,c in [(.379,.15,navy),(.461,.125,gold),(.536,.115,ink),(.604,.137,brass),(.656,.117,'fff6bc')]:
  rod((0,1.375,z),(0,1.375,z+.061),r,c,20)
 for x in [-.15,.03,.164]:disk(V(x,1.033,-.458),X*.043,Y*.043,'ffa156' if x>0 else brass,10)
 # angled luminous projection frustum and specks
 start=A.M@V(0,1.375,.721)+A.T
 frame();group('Lantern/Beam','Mist')
 p=V(.06,2.04,5.28)
 for y in [-1,1]:
  for s in [-1,1]:
   face([start+Y*y*.069,start+X*s*.046,p+X*s*1.67-Y*y*1.018,p+X*s*1.67+Y*y*1.018],['fff4c6ac','ffe695a1','ffeb9a2b','ffdf8439'])
  face([start-X*.069,start+X*.069,p+X*1.67+Y*y*1.018,p-X*1.67+Y*y*1.018],['fff9a9a0','fffdbb8c','ffde7824','ffde7827'])
 glow(start-Z*.031,X*.53,Y*.53,'ffb541',.64)
 for j in range(11):
  a=rand(-.84,.84)
  face([start,p+Y*a+X*1.61,p+Y*(a+.07)+X*1.61],['fff5c841','ffefae07','fff2cc12'])
 glow(start+X*.015-Z*.078,X*.19,Y*.19,'ffec83',.92)
 for i in range(3):
  group('Lantern/Dust'+str(i),'Light');drift(.075,.16,.055,2+i,i*.97)
  for j in range(23):
   u=rand(.1,.92);q=start*(1-u)+u*p+u*V(rand(-1.4,1.4),rand(-.76,.8),0)
   disk(q,X*.011,Y*.011,'fff8bfc8',5)
def hanging():
 for k,(x,y,z) in enumerate([(1.22,2.47,3.37),(-2.56,2.59,1.46),(3.35,2.38,.46)]):
  p=V(x,y,z);group('Practical/Shade'+str(k),'Ink',V(x,3.9,z))
  rod(p+Y*.18,V(x,4,z),.021,navy)
  for dy,r,r2,h,c in [(0,.32,.119,.204,'355052'),(-.02,.352,.325,.052,brass),(-.03,.351,.353,.027,'ffcb64'),(.19,.117,.096,.106,brass),(.293,.068,.058,.089,navy)]:rod(p+Y*dy,p+Y*(dy+h),r,c,20,r2)
  ball(p-Y*.081,.118,'fff5a1',12)
  spin(Z,lambda t:.034*sin(t*3+k));group('Practical/Halo'+str(k),'Light',V(x,3.9,z))
  glow(p-Y*.12-Z*.114,X*.74,Y*.67,'ff9c28',.44)
  glow(p-Y*.1-Z*.123,X*.238,Y*.23,'fff695',.78)
  spin(Z,lambda t:.034*sin(t*3+k))
def window():
 sky('Dawn',48);water(room=True)
 group('View/TideGauge')
 for j in range(11):
  y=.11+.21*j;rod((3.75,y,9.8),(3.75,y+.21,9.8),.148,red if j%2 else cream,10)
  box(3.724,y+.11,9.64,.13,.037,.019,navy)
 rod((3.75,2.42,9.8),(3.75,2.511,9.8),.186,navy,12)
 group('View/TideStripes');drift(0,.054,0,2)
 for j in range(4):
  ring(V(3.75,.81-.019*j,9.8),X*(.31+.18*j),Z*(.31+.18*j),.038,'9cffff',32,.34*j,5.21)
 group('View/Harbour')
 box(5,.728,25,43,.36,7,'456076')
 for j in range(18):
  ball((rand(-4,21),.8,rand(27,37)),(rand(2.7,7),rand(1.78,4.1),3.27),choose(['648580','598493','4e7e86']),7)
 for j in range(30):
  x=rand(-9,21);z=rand(23,31);h=rand(1.26,2.51)
  box(x,.4+h*.5,z,1.48,h,1.65,choose(['7d8ba0','68959d','c29d91']))
  for s in [-1,1]:
   face([(x-.87,.4+h,z+s*.95),(x+.87,.4+h,z+s*.95),(x,.4+h+.53,z+s*.95)],'506780')
   face([(x+.87*s,.4+h,z-.97),(x,.4+h+.53,z-.97),(x,.4+h+.53,z+.97),(x+.87*s,.4+h,z+.97)],'56617b')
   box(x+.3*s,h*.6+.4,z-.84,.29,.41,.035,'36506c')
   box(x+.3*s,h*.6+.4,z-.864,.038,.41,.022,cream)
   box(x+.3*s,h*.6+.4,z-.863,.285,.05,.019,cream)
   box(x,.4+h,z-.94,1.68,.112,.147,'6a4d53')
 group('View/Dinghy','Ink',V(9,.51,14));drift(-.69,.045,0,2)
 rod((9,.52,14),(9,.95,14),.64,cream,10,1.18)
 rod((9,.9,14),(9,1.02,14),1.18,'236675',10)
 box(9.25,1.23,14,1,.47,1,cream);box(9.25,1.29,13.48,.85,.235,.041,cyan)
 rod((9,1,14),(9,2.53,14),.04,'3c4461')
 group('Breeze/Rods');rod((1.42,3.36,5.13),(4.45,3.36,5.13),.044,brass)
 for j in [0,1]:
  group('Breeze/Rods');x=1.79+2.48*j;s=1 if not j else -1
  for i in range(7):ring(V(x+s*i*.12,3.335,5.13),Z*.081,Y*.081,.022,gold,12)
  group('Breeze/Curtain'+str(j),'Ink',V(x,3.34,5.13))
  def cloth(u,v):
   b=sin(v*2.4)
   return V(x+s*(u*(.72-.16*v)-.61*v**1.8),3.338-2.84*v+.36*v**3+v**2*.15*sin(5*u+j),5.124-.84*v**1.7-.13*b+.078*cos(u*31+v*1.7))
  for a in range(34):
   for b in range(22):
    pts=[];cc=[]
    for du,dv in [(0,0),(0,1),(1,1),(1,0)]:
     u=(a+du)/34;v=(b+dv)/22;pts.append(cloth(u,v))
     t=.61+.27*cos(31*u+v*1.7)+.12*sin(v*5)
     cc.append(mix('c9794a','fff5c8',t) if b!=20 else mix('a84425','ff9a46',t))
    face(pts,cc)
  vertices=np.asarray(A.g['v'])[:,:3];v=((3.338-vertices[:,1])/2.84).clip(0,1)
  for k in range(4):
   t=v*4.1+pi*k/2
   shape('Wind'+str(k),np.stack([.49*v*v*np.cos(t),v*v*.24*np.sin(t),-.43*v**1.6*np.sin(t)],1),lambda t:.5+.36*sin(3*t+k*pi/2+j*.73)+.14*sin(5*t+k*pi/2+j*.35))
def room():
 begin(0);hall();seats();projection();window();hanging()
 light('Lantern key',(-3,6,-1),'ffd095',.93);light('Reading lamp',(1.32,2.26,-1.89),'ffd399',1.18,4)
 light('Open window',(3.36,2.7,2.2),'8bdaff',1,4.83);finish()
if __name__=='__main__':room()


