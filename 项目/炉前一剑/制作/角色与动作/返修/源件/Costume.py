from Smith import *
from Chisel import tile,tor,diamond
from scipy.interpolate import CubicSpline
def ease(a,b,x):return smooth((x-a)/(b-a))
def seq(n):return np.linspace(0,1,n)
def path(ps,n):return CubicSpline(np.linspace(0,1,len(ps)),np.array(ps),bc_type='natural')(seq(n))
def bias(x,p):return copysign(abs(x)**p,x)
def local(m,pt,mat):
 m.p=m.p+m.r@pt;m.r=m.r@mat
def fan(m,c,rows,z=.007,inside=1,reverse=False):
 # turned under edge and lining, actual thickness
 pts=np.array(rows);n=np.cross(np.gradient(pts,axis=1),np.gradient(pts,axis=0))
 n/=np.maximum(1e-7,np.linalg.norm(n,axis=2,keepdims=True))
 if reverse:n=-n
 back=pts-n*z
 m.grid(c,pts,reverse);m.grid(inside,back,not reverse)
 m.grid(inside,[back[0],pts[0]],reverse);m.grid(inside,[pts[-1],back[-1]],reverse)
 m.grid(inside,np.stack([back[:,0],pts[:,0]],axis=1),reverse);m.grid(inside,np.stack([pts[:,-1],back[:,-1]],axis=1),reverse)
def grip(m,e,k,d,joint):
 # section measured about axis +Z, fingertips fold onto the far wall of the grip
 joint('Hand'+k)
 c=8 if e else 13;skin=20 if e else 4
 def at(x,y,z):return A(x*d,y,z)
 def handring(p,t,j):return p+A(d*.0025*sin(4*t),.003*cos(t*2),.001*sin(t*3))
 old=m.p,m.r
 local(m,at(.046,.009,.001),rx(90))
 m.loft(c,[(-.065,.012,.019),(-.055,.019,.036),(-.037,.024,.045),(-.007,.027,.049),(.024,.027,.047),(.044,.022,.04),(.056,.016,.024)],16,handring)
 m.p,m.r=old
 for i in range(4):
  a=1.0-.023*i;z=.041-.0265*i
  pts=[at(x,y,z+(x-.02)*(.11-.07*i)) for x,y in [(.053,.002),(.046,-.028),(.027,-.039),(.009,-.044),(-.018,-.041),(-.032,-.029),(-.038,-.009),(-.039,.006),(-.03,.021),(-.018,.028)]]
  front='Digit'+str(i);back='Pad'+str(i)
  # Continuous edge loops across MCP and PIP. Identical positions and weights at the glove lip.
  rows=[]
  pts[-1]=pts[-1]+A(.004*d*i,-.004*i,0)
  for j,(pt,tangent) in enumerate(zip(pts,np.gradient(pts,axis=0))):
   basis=frame(tangent,Z)
   rr=[.016,.017,.0156,.0143,.014,.0129,.0125,.0117,.0108,.0085][j]*a
   rows.append([pt+basis@A(min(rr,.0137)*sin(t),0,rr*cos(t)) for t in np.linspace(-pi,pi,11)])
  rows.append([pts[-1]+norm(pts[-1]-pts[-2])*.0076+(r-pts[-1])*.24 for r in rows[-1]])
  def weight(u):
   if u<=2:return ('Hand'+k,front,(0,.16,.6)[u])
   if u<=5:return (front,back,(.0,.46,.91)[u-3])
   return back,None,0
  for i0,i1,mat in [(0,3,c),(3,5,14 if not e else 8),(5,10,skin)]:
   off=len(m.v)
   m.grid(mat,rows[i0:i1+1])
   if not e and d<0:
    for row in range(i0,i1+1):
     start=off+(row-i0)*11;m.w[start:start+11]=[weight(row)]*11
  if not e and d<0:m.other=(back,lambda p:1.)
  m.ball(skin,pts[-1],(.008,.008,.008),8,l=4)
  joint('Hand'+k)
  m.line(14 if not e else 21,[at(.061,.017,z),at(.061,-.014,z),at(.046,-.036,z)],[.009,.012,.01],8,Z)
  if e:m.line(14,[at(.012,-.045,z),at(-.017,-.043,z),at(-.033,-.022,z)],.015,8,Z)
 # thumb mound and thumb pad
 m.ball(c,at(.029,.034,.007),(.028,.032,.041),12,rx(22))
 pts=[at(x,y,z) for x,y,z in [(.053,.033,-.006),(.033,.049,.013),(.011,.052,.031),(-.014,.044,.039),(-.035,.032,.035),(-.044,.012,.026),(-.042,-.003,.015)]]
 m.line(c,pts[:5],[.025,.025,.022,.019,.017],11,Z);m.line(skin,pts[4:],[.018,.015,.013],10,Z)
 m.ball(skin,pts[-1],(.013,.012,.013),8)
 if e:
  m.box(28,at(.069,.001,-.006),(.01,.043,.054),rz(d*7),.007)
  for z in (-.048,.037):m.line(6,[at(.078,-.037,z),at(.081,.018,z),at(.072,.043,z)],.004)
  for j in [-1,1]:m.ball(7,at(.079,j*.026,-.028),(.004,.005,.005),7,l=4)
def limbs(m,e,k,d,b,joint):
 U,F,B,L,T=[n+k for n in ['Upper','Fore','Foot','Shin','Thigh']]
 c=8 if e else 0
 # sewn armhole. Blend from torso only around the top, elbow governed by proximal sleeve.
 joint(U,rz(19.92*d),('Chest',lambda p:ease(-.087,.057,p[1])*.52))
 w=.107 if e else .086
 def sleeve(p,a,j):
  r=.006*sin(3*a+j*.46)+.004*sin(6*a-j*.76)+.006*sin(4*a+j*1.36)*ease(-.04,-.3,p[1])
  return p+A(sin(a)*r,.014*cos(2*a+.32*j)+.01*cos(a*3+j*.2),cos(a)*r)
 rr=[(-.322,.91),(-.298,1.18),(-.284,1.23),(-.263,1.07),(-.242,1.20),(-.227,1.22),(-.206,1.03),(-.192,1.07),(-.154,1.03),(-.101,1.083),(-.063,1.09),(-.013,1.05),(.023,.94),(.055,.68),(.072,.39),(.078,.2)]
 m.loft(c,[(y,w*r,w*r*1.044,-d*.009*max(0,(y+.11)/.14),.012*sin((y+.08)*7)) for y,r in rr],26,sleeve)
 m.other=(F,lambda p:.45*ease(-.256,-.359,p[1]))
 m.loft(8 if e else 1,[(-.355,w*1.005,w*1.01),(-.347,w*1.134,w*1.125),(-.302,w*1.15,w*1.17),(-.296,w*1.08,w*1.13)],24,lambda p,a,j:p+.011*sin(a*2+.9)*Y)
 for y in (-.34,-.305):m.line(8 if e else 25,[A(sin(a)*w*1.134,y+.011*sin(a*2+.9),w*1.148*cos(a)) for a in np.linspace(0,2*pi,24)],.0035)
 joint(F,rz(d*15.87),(U,lambda p:.41*ease(-.066,.042,p[1])))
 m.loft(8 if e else 4,[(-.323,.042,.04),(-.27,.043,.047),(-.21,.049,.054),(-.15,.053,.054),(-.097,.056,.057),(-.063,.06,.063),(-.024,.055,.059),(.014,.056,.056),(.039,.042,.044),(.055,.022,.019)],17,lambda p,a,j:p+A(d*.004*sin(a*2+.56*j),0,.006*cos(a*3-j*.41)))
 m.other=None;m.band(13,-.302,.051,.052,.052)
 if e:
  m.loft(14,[(-.283,.058,.065),(-.24,.061,.074),(-.06,.091,.095),(-.026,.089,.089)],20)
  for i in range(8):tile(m,9 if i%2 else 28,(i-4)*.684,(i-3)*.684,-.264,-.065,(.064,.071),(.09,.101),rivet=True)
  for y,w in [(-.271,.069),(-.241,.073),(-.099,.096),(-.035,.099)]:m.band(6,y,.013,w,w+.009)
  m.band(28,-.06,.047,.095,.101)
  for y in [-.156,-.173]:m.band(14,y,.011,.089,.094)
 else:
  # overlapping, slightly tapered spiral windings over linen
  for i in range(8):
   w=.049+i*.00265;y=-.29+i*.0295
   m.loft(13 if i<5 else 11,[(y-.004,w-.004,w),(y,w+.004,w+.006),(y+.027,w+.005,w+.007),(y+.04,w+.002,w+.002)],20,lambda p,a,j:p+A(.002*cos(a*4),.009*sin(a+i*.8),0))
  for sign in (-1,1):
   m.line(14,[A((.057+.012*u)*sin(a),-.28+.133*u,(.058+.012*u)*cos(a)) for u in seq(32) for a in [sign*u*3*pi]],.0048)
 grip(m,e,k,d,joint)
 joint(T,rz(d*(4.44 if e else 6.52)),(L,lambda p:.46*ease(-.346,-.491,p[1])))
 def pleat(p,a,j):
  amt=ease(-.087,-.34,p[1])
  r=.006*cos(4*a+j*.38)+.0055*sin(6*a-.35*j)+.004*amt*sin(7*a+.51*j)
  return p+A(r*sin(a)+d*.009*amt,.022*sin(a*2+.28*j)+.009*sin(5*a-j*.4),r*cos(a)+.009*sin(a*2+j*.5))
 w=.124 if e else .107
 folds=[(-.506,.47),(-.488,.648),(-.465,.715),(-.442,.83),(-.424,1.026),(-.401,.925),(-.374,1.11),(-.343,1.086),(-.31,.972),(-.287,.918),(-.252,1.015),(-.207,.88),(-.113,.77),(-.042,.75),(.023,.613)]
 m.loft(8 if e else 25,[(h,w*r,w*r*1.07,0,-.006) for h,r in folds],26,pleat)
 joint(L,rz(2.7*d),(T,lambda p:.46*ease(-.093,.01,p[1])))
 m.loft(8 if e else 11,[(-.421,.049,.05),(-.31,.05,.056),(-.215,.062,.065,0,-.009),(-.142,.073,.079,0,-.01),(-.075,.063,.066),(-.013,.065,.065),(.044,.064,.071)],18)
 m.loft(c,[(-.127,.064,.076),(-.117,.077,.083),(-.102,.079,.089),(-.091,.071,.079),(-.079,.093,.096),(-.047,.091,.098),(-.03,.08,.09)],20,lambda p,a,j:p+A(.004*cos(5*a),.011*sin(a*2+.46*j),0))
 if e:
  for i in (-1,0,1):
   tile(m,28 if i else 9,.789*(i-.5),.789*(i+.5),-.318,-.113,(.063,.076),(.097,.121),rivet=True,ed=True,arc=.007)
  for y,w in [(-.313,.067),(-.136,.1)]:m.band(6,y,.019,w,w+.024);m.band(14,y-.027,.022,w-.003,w+.015)
  for sig in [-1,1]:m.line(6,[A(.057*sig,-.312,.029),A(.091*sig,-.113,.045)],.006)
 else:
  for i in range(7):
   w=.055+i*.0035;y=-.335+.031*i
   m.loft(11,[(y,w,w+.003,0,-.003),(y+.003,w+.004,w+.009,0,-.004),(y+.036,w+.004,w+.009,0,-.004)],18,lambda p,a,j:p+A(.002*sin(3*a),.015*sin(a-.7*i),0))
  for h in [1,-1]:
   m.line(14,[A((.06+.025*u)*sin(a),-.328+u*.207,(.067+.025*u)*cos(a)-.003) for u in seq(56) for a in [u*3.83*pi*h+.42]],.004)
 joint(B,other=(L,lambda p:.88*ease(.015,.136,p[1])))
 w=.089 if e else .074
 def last(p,a,j):
  x,y,z=p;rise=.021*ease(.106,.203,z)**2
  return A(x*(1+.086*sin(7*z))+.004*d*cos(2*a),y+rise,z+.004*cos(3*a))
 def bootrow(y,r,R,hz):return (y,w*r,R,0,hz)
 bottom=[bootrow(y,r,.142*r,.051) for y,r in [(-.09,.927),(-.085,1),(-.07,1.025),(-.06,1),(-.058,.958)]]
 m.loft(30,bottom,24,last)
 m.loft(13,[bootrow(*f) for f in [(-.064,.986,.14,.051),(-.038,1,.143,.049),(-.018,.984,.137,.046),(-.006,.95,.122,.038),(.006,.932,.109,.027),(.028,.86,.091,.01),(.05,.84,.074,0),(.072,.85,.073,0),(.102,.89,.074,0),(.125,.866,.071,0),(.144,.84,.067,0)]],24,last)
 m.band(14,.11,.049,w*.93,.078);m.band(20,.139,.013,w*.91,.077)
 for y,z in [(.038,.015),(.012,.043)]:
  m.line(14,[A((.071 if e else .057)*sin(a),y-.009*cos(a),z+.064*cos(a)) for a in np.linspace(-1.7,1.7,19)],.0124)
 m.line(14,[last(A(.988*w*sin(a),-.055,.141*cos(a)+.051),a,0) for a in np.linspace(-pi,pi,28)],.0045)
 m.line(20,[A(.066*sin(a),-.007+.011*abs(sin(a)),.123+.018*cos(a)) for a in np.linspace(-1.47,1.47,14)],.0038)


def core(m,e,reg,joint):
 c=8 if e else 0
 reg('Pelvis')
 m.loft(c,[(.787,.132,.09),(.853,.163,.104),(.942,.17,.125),(1.045,.157,.122)],24)
 # continuous shoulder line, diagonal compression over the rib cage
 reg('Chest',other=('Pelvis',lambda p:1-ease(1.041,1.215,p[1])))
 def fold(p,a,j):
  k=ease(1.43,1.13,p[1]);r=(.006*sin(a*4+.65*j)+.005*cos(a*7+j*.45)+.003*sin(a*9-j*.73))*(.41+k)
  return p+A(sin(a)*r,.013*k*sin(3*a+.29*j)+.008*cos(2*a+j*.52),cos(a)*r)
 m.loft(c,[(.982,.154,.109),(1.048,.159,.111),(1.089,.157,.124),(1.105,.17,.135),(1.122,.181,.13),(1.135,.165,.119),(1.157,.177,.134),(1.172,.175,.122),(1.209,.18,.129),(1.253,.197,.141),(1.302,.209,.152,0,.009),(1.358,.221,.145,0,.007),(1.398,.215,.127),(1.419,.201,.119),(1.441,.161,.111),(1.461,.118,.098),(1.487,.076,.076)],36,fold)
 reg('Chest',other=('Head',lambda p:ease(1.454,1.57,p[1])))
 m.loft(8 if e else 4,[(1.395,.144,.093),(1.447,.133,.102),(1.473,.095,.09),(1.505,.079,.074),(1.56,.076,.075),(1.621,.085,.082)],24)
 for k,d in [('L',-1),('R',1)]:
  joint('Upper'+k,rz(d*19.92),('Chest',lambda p:ease(.074,-.047,p[0]*d)*.80))
  m.ball(c,A(-.039*d,-.003,0),(.121 if e else .09,.069,.096 if e else .08),20,rz(-d*22),9)
def lapel(m,reg,joint):
 reg('Chest',other=('Pelvis',lambda p:1-ease(1.055,1.2,p[1])))
 # Two facing panels laid flat along the torso. Left panel folds over right.
 for d in [1,-1]:
  pts=path([A(.078*d,1.428,.115),A(.069*d,1.387,.137),A(.042*d,1.341,.161),A(.003*d,1.281,.163),A(-.063*d,1.194,.139),A(-.116*d,1.089,.115)],28)
  if d==1:pts=pts[:16]
  for c,dd,z,w in [(11,.018,-.003,.011),(25,-.011,.003,.03),(2,-.001,.009,.009)]:
   rows=[]
   for i,pt in enumerate(pts):
    tangent=norm(pts[min(i+1,len(pts)-1)]-pts[max(0,i-1)])
    across=norm(np.cross(tangent,Z))
    rows.append([pt+across*(dd+u*w)*d+Z*(z+(0 if d>0 else .009)+.002*(1-u*u)+.004*u) for u in np.linspace(-1,1,5)])
   fan(m,c,rows,.006,1,d<0)
 m.line(2,[A(0,y,z) for y,z in [(1.097,-.135),(1.17,-.135),(1.26,-.143),(1.333,-.154),(1.434,-.116)]],.0026)
 reg('Pelvis')
 m.band(5,1.067,.089,.19,.148)
 for j in range(3):
  y=1.025+j*.033;w=.203-.002*j
  m.loft(5,[(y-.022,w-.01,.141),(y-.015,w+.006,.171),(y+.008,w+.004,.167),(y+.019,w,.155),(y+.021,w-.01,.144)],32,lambda p,a,l:p+A(.002*cos(5*a),.014*sin(a*2+j)+.008*sin(a-j),.004*sin(a*4+j)))
  m.line(14,[A((w+.004)*sin(a),y-.013+.014*sin(a*2+j)+.008*sin(a-j),.17*cos(a)) for a in np.linspace(-pi,pi,32)],.0026)
 diamond(m,A(-.028,1.062,.182),.03)
 for j in range(2):
  joint('FlapL')
  div=j*.048
  ps=path([A(.052,.044,.083),A(.017,.003,.089),A(-.033+div,-.109,.104),A(-.044+div,-.226+j*.063,.132)],12)
  fan(m,5,[[p+A(.027*x,0,.004*(1-x*x)) for x in np.linspace(-1,1,5)] for p in ps],.009,14,True)
def hem(m,joint):
 for k,d in [('R',1),('L',-1)]:
  for nm,a,b,ht in [('Vent',1.964,pi-.017,.422),('Skirt',.78,2.15,.409),('Flap',.04,1.03,.397),('Skirt',.018,1.83,.156)]:
   joint(nm+k,other=('Pelvis',lambda p:.965*ease(-.16,.022,p[1])))
   isfront=nm=='Flap';short=ht<.2
   rx0=.1 if not isfront else .098;z0={'Flap':.086,'Skirt':0,'Vent':-.07}[nm]
   rows=[]
   for j,h in enumerate(seq(10)):
    u=1-h
    row=[]
    for v in seq(12):
     v=v if d>0 else 1-v
     angle=mix(a+(.174 if isfront else .043)*u,b,v)
     if short:angle=mix(a+.77*u,b,v)
     f=.006*sin(12*angle-.76*u)+.009*cos(6*angle+1.7*u)+.005*sin(3*angle+3*u)
     f+=.013 if short else .002 if nm=='Skirt' else .011
     sl=(.022 if short else .0)+u*(.013*sin(4*angle)+(.065*v if isfront and d<0 else .023*v if isfront else 0))
     y=.022-u*(ht+.02)+sl
     size=.182+.137*(-y/.424)+f+.012*sin(u*pi)
     p=A((size*sin(angle)-rx0)*d,y,(.138+.083*(-y/.417)+f+.011*sin(u*pi))*cos(angle)-z0)
     row.append(p)
    rows.append(row)
   fan(m,0,rows,.009,25)
   for index in (0,-1):
    q=[r[index] for r in rows]
    m.line(2 if not short else 25,q,.0067,6)
   m.line(2 if not short else 25,rows[0],.0062)
   if not short:
    edge=np.array(rows[0])
    m.line(2,edge+Y*.009,.005)
def scarf(m,reg,joint):
 reg('Chest')
 for i in range(3):
  rows=[]
  for h in seq(7):
   line=[]
   for a in np.linspace(-pi,pi,50):
    f=.007*sin(3*a+1.6*h)+.005*sin(5*a-1.2*h)
    r=.158-.016*i+.016*sin(h*pi)+f
    y=1.422+i*.028+.057*h-.039*cos(a)+.014*sin(2*a+i*2.)+.008*sin(a+i*.9)
    line.append(A(sin(a)*r,y,(r+.024)*cos(a)))
   rows.append(line)
  fan(m,26 if i==0 else 3,rows,.009,26)
  m.line(26,rows[0],.0031,5)
 # tailored face wrap, raised over the bridge, falling behind the ear
 reg('Head')
 rows=[]
 for u in seq(11):
  row=[]
  for a in np.linspace(-pi,pi,45):
   y=mix(1.455,1.541,u)+u*.041*max(0,cos(a))**4+.01*sin(a*2-u*5)*(1-u)
   f=.004*sin(a*5+u*8)+.003*sin(5*pi*u+a*2)
   row.append(A((.098+.024*(1-u)+f)*sin(a),y,(.12+.029*(1-u)+f+.025*u*max(0,cos(a))**3)*cos(a)+.004))
  rows.append(row)
 fan(m,3,rows,.008,26);m.line(26,rows[-1],.0032)
 reg('Chest')
 for i in [-1,1]:m.ball(3,A(.038+.019*i,1.494,-.155),(.046,.055,.046),16,rz(-25*i)@ry(-12),9)
 for k,d in [('L',-1),('R',1)]:
  joint('Tail'+k,other=('Fly'+k,lambda p:ease(.035,.22,p[0])))
  rows=[]
  for u in np.unique(np.r_[seq(18),.763,.792,.821,.85]):
   center=A((.396 if d>0 else .266)*u,-(.111 if d>0 else .299)*u-.026*sin(pi*u*2.3)+.025*sin(u*pi),-.251*u-.039*sin(u*pi))
   row=[]
   for t in np.linspace(-1,1,8):
    w=.025+.018*ease(0,.22,u)-.005*u
    twist=.38*sin(u*6+d)+.19*u
    row.append(center+A(.026*t*u,w*t*cos(twist),w*t*sin(twist)+.009*t*t+.003*sin(u*10+t*4)))
   rows.append(row)
  fan(m,3,rows,.005,3,True)
  for idx in (0,-1):m.line(26,[r[idx] for r in rows],.0021,5)
  for vs in [(.763,.792),(.821,.85)]:
   us=list(np.unique(np.r_[seq(18),.763,.792,.821,.85]))
   block=np.array([rows[us.index(u)] for u in vs])
   # ink on both faces, offset along the actual twisting surface normal
   nr=np.cross(np.gradient(block,axis=1),np.gradient(block,axis=0))
   nr/=np.maximum(.00001,np.linalg.norm(nr,axis=2,keepdims=True))
   for side in (-1,1):
    lin=block+nr*(.007 if side>0 else -.0016)
    m.grid(16,lin,side<0)


def head(m,reg,joint):
 reg('Head')
 # tapered temple, bridge, supraorbital ridges. Integrate eyes on a convex, almond shaped socket
 def brow(p,a,j):
  s=max(0,cos(a));return p+A(0,0,.004*s*sin(4*a)**2-.006*s*exp(-((p[1]-1.606)/.014)**2))
 m.loft(4,[(1.484,.04,.062,0,.032),(1.519,.067,.086,0,.024),(1.552,.082,.094,0,.021),(1.583,.093,.103,0,.014),(1.605,.094,.107,0,.01),(1.628,.096,.11,0,.011),(1.666,.096,.109,0,.006),(1.707,.089,.091),(1.742,.046,.06)],36,brow)
 m.loft(4,[(1.56,.021,.013,0,.122),(1.58,.013,.021,0,.12),(1.605,.01,.014,0,.114),(1.627,.009,.01,0,.111)],16)
 for d in (-1,1):
  joint('Head');local(m,A(.04*d,.108,.108),ry(21*d))
  def eye(u,v,z=.0):
   return A(d*(u-.5)*.058,.009*(u-.5)+sin(pi*u)**.84*(.018*v-.007)+.001,z+.009*sin(u*pi)+.002*sin(v*pi))
  rows=[[eye(u,v,.001) for u in np.linspace(.002,.998,18)] for v in seq(5)]
  m.grid(16,rows,d<0)
  m.ball(14,eye(.419,.51,.003),(.0093,.0093,.0038),14,l=8)
  m.ball(31,eye(.411,.51,.006),(.0052,.006,.0016),12,l=7)
  m.ball(19,eye(.361 if d>0 else .491,.72,.008),(.0021,.002,.0013),7,l=4)
  for v,r,col in [(0,.0016,14),(1,.0038,12)]:
   m.line(col,[eye(u,v,.005) for u in seq(18)],np.array([.0009+r*sin(pi*u)**.5 for u in seq(18)]),6,Y)
  m.line(31,[A(d*x,y,z) for x,y,z in [(-.031,.008,.003),(-.012,.015,.012),(.005,.022,.012),(.022,.026,.009),(.039,.024,-.002)]],[.002,.0057,.006,.004,.0009],8)
  joint('Head');m.ball(4,A(.095*d,.084,.001),(.019,.035,.021),12,rx(-10))
  m.ball(27,A(.103*d,.085,.005),(.013,.022,.015),10)
 reg('Head')
 m.loft(12,[(1.513,.068,.069,0,-.048),(1.55,.092,.091,0,-.032),(1.62,.109,.106,0,-.018),(1.681,.114,.119,0,-.008),(1.705,.084,.093)],30)
 for d in (-1,1):
  for j in range(5):
   x=.006*j
   pts=path([A(a*d,y,z) for a,y,z in [(.026+j*.015,1.676,.094-j*.014),(.057+j*.012,1.641,.091-j*.015),(.071+j*.01,1.598,.089-j*.014),(.088+j*.008,1.563,.09-j*.017),(.083+.014*j,1.512+j*.011,.115-.023*j)]],11)
   m.line(12 if j%2==0 else 24,pts,[(.001+.014*sin(pi*(.02+.98*u))**.57,.001+.019*sin(pi*(.015+.985*u))**.62) for u in seq(11)],8)
  for a in np.linspace(1.4,pi-.11,7):
   m.line(24,[A(d*x*sin(a),y,x*cos(a)+z) for x,y,z in [(.111,1.655,-.014),(.109,1.602,-.025),(.099,1.562,-.031),(.056,1.535,-.076),(.021,1.519,-.108)]],[.006,.007,.009,.009,.003],6)
 m.ball(12,A(0,1.539,-.132),(.053,.052,.046),16,l=9)
 # slightly bowed two-shell straw brim, binding cord pairs and woven stitches
 joint('Head',rx(2.7))
 def y(r):return .323-.494*r-.28*r*r
 def at(r,a,off=0):return A(r*sin(a),y(r)+off,r*cos(a))
 tlist=np.linspace(-pi,pi,73)
 rr=[.032,.055,.09,.14,.184,.226,.246,.256,.261,.262]
 m.grid(15,[[at(r,t) for t in tlist] for r in rr[::-1]])
 m.grid(5,[[at(r,t,-.009) for t in tlist] for r in rr])
 for i in range(16):
  r=.054+.0136*i
  tor(m,5 if i%5==0 else 15,A(0,y(r)+.0007,0),r,.0012 if i%5 else .0022,56,4)
 for r,w,c in [(.259,.008,14),(.254,.005,6),(.247,.003,15),(.083,.003,14),(.194,.0025,5),(.123,.002,5)]:tor(m,c,A(0,y(r),0),r,w,64)
 for i in range(80):
  a=i*pi/40
  if i%5==0:
   pts=[at(r,a,.004) for r in (.039,.089,.148,.20,.257)]+[at(.265,a,.002),at(.263,a,-.008),at(.25,a,-.013),at(.119,a,-.013)]
   m.line(14,pts,[(.006,.004)]*len(pts),7,ry(degrees(a))@X)
   for r in (.081,.194,.251):m.line(6,[at(r,a+u,.009) for u in np.linspace(-.01/r,.01/r,4)],.0022,4)
  else:m.line(5,[at(r,a,.001) for r in rr[:8]],.00085,4)
 m.band(14,.298,.029,.049,.049);m.band(6,.309,.022,.046,.046)
 m.ball(7,A(0,.32,0),(.042,.012,.042),16)
 tor(m,7,A(0,.295,0),.049,.003,28)
def mask(m,reg,joint):
 reg('Head')
 m.loft(12,[(1.455,.061,.067,0,.045),(1.484,.084,.082,0,.042),(1.555,.116,.122,0,.014),(1.651,.125,.129,0,.009),(1.713,.089,.113)],22)
 # articulated shikoro pinned under brow rim
 for j in range(3):
  r=.178-j*.017
  for i in range(11):
   a=.805+i*.425
   tile(m,28 if (j+i)%3==0 else 9,a,a+.42,1.485+j*.045,1.54+j*.045,(r,r+.018),(r-.023,r-.004),rivet=True,ed=j==0)
 m.loft(9,[(1.616,.151,.172),(1.648,.147,.166),(1.682,.135,.157),(1.709,.115,.136),(1.734,.086,.107),(1.751,.043,.06),(1.754,.021,.028)],32)
 for i in range(12):
  a=ry(i*30)
  m.line(10,[a@A(0,1.619+.136*sin(t),.171*cos(t)) for t in np.linspace(0,pi/2,15)],.0039,5)
 m.band(10,1.628,.032,.153,.174);m.band(6,1.64,.007,.155,.176)
 m.line(6,[A(0,1.62+.141*sin(t),.172*cos(t)) for t in np.linspace(0,pi,21)],[(.015,.009)]*21,8,X)
 m.line(28,[A(0,1.62+.147*sin(t),.174*cos(t)) for t in np.linspace(0,pi,22)],.008,7,X)
 for t in [.325,1.38,2.56]:m.ball(7,A(0,1.62+.155*sin(t),.181*cos(t)),(.005,.005,.006),8,l=4)
 # folded cheeks and rigid articulated mouthpiece
 def jaw(x,y,z):return A(x,y,z-.024*(abs(x)/.084)**1.54)
 rows=[]
 for j,(h,w,l) in enumerate([(1.457,.027,.143),(1.473,.071,.161),(1.503,.087,.168),(1.562,.092,.179),(1.586,.105,.187),(1.591,.114,.159)]):
  rows.append([jaw(w*u,h+abs(u)*(.012 if j<3 else .018),l-.019*abs(u)) for u in [-1,-.79,-.46,-.17,0,.17,.46,.79,1]])
 fan(m,12,rows,.014,31);m.line(6,rows[-2],.003)
 for d in [-1,1]:m.line(24,[A(.017*d,1.46,.144),A(.078*d,1.49,.132),A(.083*d,1.566,.13),A(.105*d,1.599,.111)],[.004,.011,.009,.006],7)
 for j in range(-2,3):
  x=j*.016;h=.033-.002*abs(j)
  m.box(31,A(x,1.523,.176-.004*abs(j)),(.008,h+.006,.009),rx(9)@ry(11*j),.005)
  m.box(6,A(x,1.524,.183-.004*abs(j)),(.0043,h,.0064),rx(9)@ry(11*j))
 for d in (-1,1):
  joint('Head');local(m,A(d*.054,.114,.161),ry(d*21)@rz(d*25))
  m.ball(31,A(0,0,.001),(.051,.021,.01),16,l=7)
  m.ball(6,A(-d*.005,-.003,.009),(.034,.008,.006),14,l=6)
  m.ball(23,A(-d*.006,-.001,.014),(.026,.005,.005),16,l=7)
  m.ball(16,A(-d*.009,-.001,.019),(.007,.0045,.002),9,l=5)
  reg('Head')
  m.line(24,[A(x*d,h,z) for x,h,z in [(0,1.606,.19),(.047,1.63,.178),(.117,1.661,.131)]],[(.014,.009),(.016,.021),(.008,.013)],8)
  m.line(28,[A(0,1.636,.18),A(.051*d,1.648,.164),A(.105*d,1.66,.136),A(.137*d,1.653,.11)],[.022,.025,.022,.009],10)
  m.line(6,[A(0,1.614,.197),A(.049*d,1.629,.186),A(.12*d,1.65,.135)],.0035)
  m.line(6,[A(.111*d,1.571,.107),A(.101*d,1.542,.128),A(.093*d,1.484,.116)],.004)
  pts=path([A(d*x,h,z) for x,h,z in [(.114,1.648,-.005),(.155,1.677,.001),(.178,1.721,.009),(.178,1.77,.025),(.152,1.823,.056),(.094,1.893,.081)]],21)
  radius=np.interp(seq(21),[0,.21,.5,.81,1],[.054,.05,.037,.016,.00035])
  m.line(6,pts,radius,16)
  for i in [1,2,6,11,16]:
   normal=norm(pts[i+1]-pts[i-1])
   tor(m,7 if i==2 else (14 if i==1 else 6),pts[i],radius[i],.006 if i<=2 else .0018,14,5,normal)


def cuirass(m,joint,reg):
 reg('Chest',other=('Pelvis',lambda p:.73*(1-ease(1.082,1.238,p[1]))))
 m.loft(14,[(1.067,.199,.164),(1.139,.215,.18),(1.295,.229,.185),(1.397,.215,.163)],26)
 for j in range(4):
  lo=1.086+j*.077;w=.225+.017*sin(j*.85)
  for i in range(20):
   a=i*pi/10
   tile(m,[9,9,28,9,28][(3*j+i)%5],a+.005,a+.308,lo,lo+.087,(w+.008,w-.034),(w-.005,w-.043),rivet=True)
  m.line(10,[A((w+.008)*sin(a),lo+.003,(w-.034)*cos(a)) for a in np.linspace(-pi,pi,41)],.0036,5)
 m.band(14,1.405,.023,.24,.20);m.band(6,1.411,.006,.239,.202)
 m.other=None
 diamond(m,A(0,1.285,.224),.042)
 for d in [-1,1]:
  # load-bearing harness turns over top and into back plate
  strap=path([A(d*x,y,z) for x,y,z in [(.123,1.354,.182),(.137,1.419,.166),(.161,1.47,.078),(.162,1.477,-.035),(.158,1.445,-.124),(.143,1.37,-.173)]],20)
  m.line(14,strap,[(.036,.019)]*20,9,X)
  for off in [-1,1]:m.line(6,strap+.024*off*X,.004)
  for y,z in [(1.361,.195),(1.387,.189)]:m.box(6,A(d*.13,y,z),(.031,.006,.014),ry(d*25))
  for h in [-1,1]:m.box(7,A(d*.13+h*.024,1.375,.193-h*.011*d),(.005,.018,.013))
 reg('Pelvis')
 m.band(14,1.051,.092,.211,.169)
 for j in range(3):
  y=1.027+j*.032
  m.loft(8,[(y-.019,.207,.169),(y-.011,.222,.179),(y,.224,.18),(y+.01,.22,.178),(y+.017,.208,.164)],36,lambda p,a,l:p+Y*.007*sin(3*a+j*.32))
  for i in range(40):
   a=i*pi/20
   pts=[A(.225*sin(a+t),y+v+.007*sin(a*3+j*.32),.181*cos(a+t)) for t,v in [(-.053,-.014),(0,0),(.053,.014)]]
   m.line(21,pts,.004,4)
 m.loft(8,[(.627,.132,.181),(.776,.151,.184),(.955,.16,.145),(1.037,.161,.143)],22,lambda p,a,j:p+A(0,.006*cos(4*a),.009*cos(9*a)))
 for d,k in [(-1,'L'),(1,'R')]:
  reg('Pelvis');m.ball(21,A(.022*d,1.059,.184),(.034,.052,.041),14,rz(-d*32),8)
  joint('Flap'+k,other=('Pelvis',lambda p:.52+.48*ease(-.204,.022,p[1])))
  m.line(8,path([A(-.087*d,.036,.11),A(-.061*d,-.013,.131),A(-.028*d,-.12,.15),A(-.019*d,-.294,.174)],14),[(.027,.017)]*14,9,X)
  for nm,start,end,div in [('Flap',.237,1.007,3),('Skirt',1.047,2.368,4),('Vent',2.411,pi,2)]:
   joint(nm+k,other=('Pelvis',lambda p:ease(-.16,.012,p[1])))
   zoff={'Vent':-.07,'Skirt':0,'Flap':.086}[nm]
   m.p-=m.r@A(0,0,zoff);dlt=(end-start)/div
   for j in range(5):
    y=-.426+.083*j;w=.365-.031*j;z=.251-j*.017
    for i in range(div):
     a=start+i*dlt
     a,b=(a,a+dlt) if d>0 else (-a-dlt,-a)
     tile(m,[28,9,9,28][(i+3*j)%4],a+.005,b-.005,y,y+.098,(w,z),(w-.044,z-.022),-d*.1,rivet=True,ed=j==0)
     if i==0 or i==div-1:
      ang=(a if i==0 else b) if d>0 else (b if i==0 else a)
      m.line(6 if j==0 else 10,[A((w-.043*t)*sin(ang)-d*.10,y+t*.096,(z-.021*t)*cos(ang)) for t in [0,.5,1]],.004)
  # nested shoulder scales. The cap carries the lugs. Lower two ride the deltoid.
  joint('Mantle'+k)
  m.ball(14,A(-.014*d,.021,0),(.147,.118,.164),20,l=11)
  m.ball(28,A(-.021*d,.062,0),(.106,.068,.155),18,l=9)
  m.ball(8,A(.023*d,-.05,0),(.114,.162,.139),18,l=9)
  for j in [0,1,2]:
   joint(('Wing' if j<2 else 'Mantle')+k)
   if j<2:m.p-=m.r@A(.083*d,-.025,0)
   for i in range(6):
    def point(t,v,w=0):
     r=.193-.022*j-(.059+.034*(j==2))*v
     y=-.201+.090*j+.124*v
     # arched canopy, not a flat stack of bands
     return A(d*(.004+(r+w)*sin(t)),y+.064*sin(t)+.016*cos(2*t),(.199-.049*v-.008*j+w)*cos(t))
    a=-.195+i*.59
    rows=[[point(a+.006+.579*(u if d>0 else 1-u),v,s) for u in seq(6)] for v,s in [(0,-.005),(.038,0),(.6,.008),(.963,.001),(1,-.004)]]
    fan(m,9 if (i+j)%4 else 28,rows,.012,14)
    for v0 in ([0,.9] if j==2 else [0]):
     m.grid(6,[[point(a+u*.59,v0+v,s) for u in seq(5)] for v,s in [(0,-.002),(.014,.006),(.089,.009),(.111,.004)]],d<0)
    if i in [0,5]:
     t=a if i==0 else a+.59
     m.line(6,[point(t,v,.008*sin(v*pi)) for v in seq(7)],.009)
    if i in (0,1,4,5):m.ball(7,point(a+.27,.182,.007),(.004,.004,.005),7,l=4)
  joint('Mantle'+k)
  for sign in [-1,1]:
   rail=path([A(-.106*d,.0,sign*.115),A(-.067*d,.054,sign*.145),A(-.023*d,.105,sign*.142),A(.064*d,.124,sign*.118),A(.092*d,.095,sign*.121)],10)
   m.line(28,rail,[(.021,.024)]*10,9)
   m.line(6,rail+.02*sign*Z,.006)
  m.line(14,[A(-.069*d,.022,.126),A(-.043*d,.077,.111),A(.014*d,.115,.063),A(.042*d,.145,0),A(-.055*d,.073,-.137)],[(.025,.018)]*5,9)
  m.line(6,[A(-.062*d,.03,.14),A(-.032*d,.089,.111),A(.051*d,.15,0),A(-.023*d,.094,-.11)],.007)
def garment(e,b):
 m=Shape();s=1.18 if e else 1
 def reg(bn,p=A(0,0,0),r=I,other=None):m.reg(bn,p*s,r*s,other)
 def joint(bn,r=I,other=None):reg(bn,b[bn][1]/s,r,other)
 core(m,e,reg,joint)
 for k,d in [('L',-1),('R',1)]:limbs(m,e,k,d,b,joint)
 if e:
  cuirass(m,joint,reg);mask(m,reg,joint)
 else:
  hem(m,joint);lapel(m,reg,joint);scarf(m,reg,joint);head(m,reg,joint)
 return m
