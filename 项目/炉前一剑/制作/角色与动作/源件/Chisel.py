from Smith import *
def tor(m,col,p,r,t,n=24,q=6,axis=Y):
 mat=frame(axis);m.grid(col,[[p+mat@A((r+t*cos(a))*sin(b),t*sin(a),(r+t*cos(a))*cos(b)) for b in np.linspace(0,2*pi,n+1)] for a in np.linspace(0,2*pi,q+1)])
def diamond(m,p,size):
 for i in range(4):
  mat=rz(90*i+45)
  m.box(6,p+mat@A(0,size,0),(.005+size,.0095,.012),mat)
  m.box(7,p+mat@A(0,size+.005,.012),(.002+size,.0025,.0025),mat,.001)
def tile(m,col,a,b,lo,hi,rd,rt=None,ox=0,rivet=False,ed=False,arc=0):
 # tapered curved lamella with folded lip
 if rt is None:rt=rd
 def at(u,v,z):
  t=mix(a,b,u);w,d=mix(A(*rd),A(*rt),v)
  return A(ox+(w+z)*sin(t),mix(lo,hi,v)+arc*(1-(u*2-1)**2),(d+z)*cos(t))
 g=lambda u,v,z:at(u,v,z)
 seg=max(2,ceil((b-a)*6))
 rows=[[g(u,v,z) for u in np.linspace(e,1-e,seg+1)] for v,z,e in [(0,-.004,.036),(.04,0,.008),(.932,0,.008),(1,-.003,.045)]]
 m.grid(col,rows)
 back=[[g(u,v,-.013) for u in np.linspace(.036,.964,seg+1)] for v in (0,1)]
 m.grid(10,back,True);m.grid(6 if ed else 10,[back[0],rows[0]]);m.grid(10,[rows[-1],back[-1]])
 for k,u in [(0,.033),(-1,.967)]:
  m.grid(10,[[g(u,v,-.013),rows[j][k]] for j,v in enumerate([0,.04,.932,1])],k==0)
 if rivet:m.ball(6,at(.46,.23,.001),(.0055,.0055,.0055),6,l=4)
 if ed:m.grid(6,[[g(u,v,z) for u in np.linspace(0,1,seg+1)] for v,z in [(0,-.002),(.027,.004),(.112,.004),(.137,.001)]])
def hand(m,e,k,d):
 # +Z from little finger toward index. Keep aperture around leather handle.
 c=12 if not e else 8;skin=4 if not e else 13
 m.ball(c,A(.037*d,.006,-.004),(.033,.05,.066),14,l=8)
 m.ball(c,A(.028*d,.029,.029),(.034,.033,.037),10)
 for i in range(4):
  z=.04-.026*i
  path=[A(x*d,y,z+(max(0,x-.021)*(.15-i*.1))) for x,y in [(.042,-.012),(.03,-.03),(.007,-.04),(-.016,-.038),(-.031,-.023),(-.036,.001),(-.03,.018),(-.019,.027)]]
  m.line(c,path[:5],(.016,.016,.015,.015,.014),9,Z)
  m.line(skin,path[4:],(.014,.0139,.013,.01),9,Z)
  m.ball(skin,path[-1],(.01,.011,.01),7,l=4)
  if e:m.line(21,path[1:4],.0167,8,Z)
 path=[A(x*d,y,z) for x,y,z in [(.043,.022,.017),(.035,.042,.033),(.007,.047,.036),(-.023,.039,.036),(-.036,.015,.025),(-.038,.002,.013)]]
 m.line(c,path[:4],[.024,.022,.02,.018],9,Z);m.line(skin,path[3:],[.018,.017,.014],9,Z);m.ball(skin,path[-1],(.014,.014,.014),8,l=5)
 if e:
  m.box(28,A(.054*d,.002,0),(.019,.047,.056),rz(7*d))
  for z in [-.048,.048]:m.box(6,A(.071*d,.005,z),(.004,.041,.004))
def detail(m,e,b,reg,joint):
 for k,d in [('L',-1),('R',1)]:
  joint('Hand'+k);hand(m,e,k,d)
  joint('Foot'+k,other=("Shin"+k,lambda p:.93*smooth((p[1]-.022)/.107)))
  for z,h in [(.0,.052),(.044,.024)]:
   m.line(14,[A(.07*sin(t),h-.017*cos(t),.071*cos(t)+z) for t in np.linspace(-1.9,1.9,13)],.012)
  m.line(30,[A((.089 if e else .075)*sin(t),-.063+max(0,cos(t)-.34)*.018,.143*cos(t)+.05) for t in np.linspace(-pi,pi,27)],.004)
  joint('Shin'+k,rz(d*2.7))
  if e:
   for i in [-1,0,1]:
    tile(m,9 if i==0 else 28,.78*(i-.5),.78*(i+.5),-.306,-.112,(.074,.088),(.098,.119),rivet=True,ed=True,arc=.004)
   for y,w in [(-.31,.071),(-.134,.094)]:
    m.band(6,y,.027,w+.006,w+.027);m.band(14,y-.027,.027,w-.003,w+.004)
   for i in (-1,1):m.line(6,[A(i*.061,-.302,.03),A(i*.085,-.123,.042)],.006)
  else:
   for i in range(6):
    y=-.328+i*.035;w=.059+i*.003
    m.loft(11 if i%2 else 11,[(y,w-.003,w,0,-.007),(y+.004,w,w+.004,0,-.007),(y+.039,w+.002,w+.005,0,-.007)],14,lambda p,t,j:p+A(0,.013*cos(t+i*.37),0))
   for direction in (1,-1):
    m.line(14,[A((.061+.019*u)*sin(t),-.323+u*.2,(.067+.019*u)*cos(t)-.007) for u in np.linspace(0,1,43) for t in [u*3*pi*direction+.45]],.004)
  joint('Fore'+k,rz(d*15.87))
  if e:
   m.loft(13,[(-.274,.057,.061),(-.18,.068,.074),(-.066,.089,.093)],16)
   for i in range(7):tile(m,28 if i%2 else 9,.68*(i-3.5),.68*(i-2.5),-.26,-.078,(.066,.069),(.092,.098),rivet=True)
   for y,w in [(-.269,.069),(-.24,.071),(-.106,.094),(-.047,.096)]:m.band(6,y,.014,w,w+.007)
   m.band(28,-.065,.051,.094,.094)
  else:
   for i in range(7):
    w=.049+i*.0033;y=-.277+i*.032
    m.loft(13 if i<4 else 11,[(y,w-.002,w),(y+.004,w+.004,w+.004),(y+.038,w+.004,w+.005)],14,lambda p,t,j:p+A(0,.016*sin(t+i*.69),0))
   for d0 in [1,-1]:
    m.line(14,[A((.055+.011*u)*sin(t),-.268+.122*u,(.055+.011*u)*cos(t)) for u in np.linspace(0,1,29) for t in [d0*u*2.7*pi]],.004)
 if e:warden(m,reg,joint)
 else:tester(m,reg,joint)
def tester(m,reg,joint):
 reg('Head')
 # wind-stressed lacquered bamboo with two binding rings
 for r,y,t,c in [(.26,1.665,.008,14),(.253,1.661,.004,6),(.188,1.717,.004,5),(.072,1.785,.004,14),(.042,1.802,.005,7)]:tor(m,c,A(0,y,0),r,t,48)
 for i in range(64):
  a=i*pi/32;r=ry(degrees(a));m.line(14 if i%4==0 else 5,[r@A(0,y,z) for y,z in [(1.795,.04),(1.749,.137),(1.684,.249),(1.666,.266),(1.655,.255)]],.005 if i%4==0 else .0016,5)
 m.ball(6,A(0,1.824,0),(.042,.014,.042),18)
 m.loft(12,[(1.512,.081,.07,0,-.027),(1.56,.102,.093,0,-.024),(1.65,.108,.112,0,-.016),(1.705,.098,.102)],26)
 m.ball(12,A(0,1.54,-.131),(.048,.045,.043))
 for d in (-1,1):
  for i in range(4):
   m.line(12 if i%2 else 24,[A(d*x,y,z) for x,y,z in [(.032+i*.016,1.68,.092-i*.012),(.065+i*.012,1.62,.092-i*.016),(.08+i*.011,1.578,.087-i*.011),(.072+i*.025,1.522+i*.007,.104-i*.015)]],[.016,.022,.014,.0007],7)
  m.ball(4,A(d*.094,1.579,0),(.019,.034,.022))
  r=ry(d*24)@rz(d*13)
  p=A(d*.039,1.607,.109)
  m.ball(12,p,(.033,.011,.005),12,r)
  m.ball(16,p+r@A(0,-.002,.002),(.029,.009,.005),12,r)
  m.ball(14,p+r@A(-d*.003,.001,.007),(.01,.009,.003),12,r)
  m.ball(19,p+r@A(.001,.004,.01),(.002,.002,.001),6,r,l=4)
  m.line(12,[A(d*x,y,z) for x,y,z in [(.009,1.619,.119),(.043,1.633,.112),(.068,1.637,.088),(.082,1.632,.076)]],[.004,.009,.006,.001],8)
 m.loft(4,[(1.557,.021,.017,0,.112),(1.578,.015,.026,0,.112),(1.612,.008,.009,0,.109)],10)
 m.loft(3,[(1.474,.085,.117),(1.497,.106,.124),(1.556,.108,.144),(1.575,.106,.143)],26,lambda p,t,j:p+A(0,.012*cos(t)-.011*sin(t*2+j),.004*cos(t)))
 reg('Chest')
 for i in range(3):
  y=1.447+i*.03;w=.146-.012*i
  m.loft([26,3,3][i],[(y-.035,w-.014,w),(y-.022,w+.004,w+.021),(y+.009,w,w+.014),(y+.02,w-.012,w)],26,lambda p,t,j:p+A(.005*cos(t*3),-.031*cos(t)+.017*sin(t*2+i*1.54),.006*cos(t*4)))
 m.ball(3,A(.033,1.498,-.145),(.063,.052,.049),14,rz(22))
 for k,d in [('L',-1),('R',1)]:
  joint('Tail'+k)
  rows=[]
  for u in [0,.18,.4,.6,.75,.775,.805,.83,.87,1]:
   p=A((.456 if d>0 else .35)*u,-(.07 if d>0 else .209)*u-.024*sin(u*pi*2),-.18*u-.055*sin(pi*u))
   rows.append([p+A(.02*t*u,.042*t+.012*u*t,.008*t*t+.017*t*cos(u*6)) for t in np.linspace(-1,1,5)])
  for i in range(len(rows)-1):
   for rev in (False,True):m.grid((16 if i in [4,6] else 3),[[p+A(0,0,.003*rev) for p in row] for row in rows[i:i+2]],rev)
 reg('Chest',other=('Pelvis',lambda p:1-smooth((p[1]-1.04)/.19)))
 for d in [1,-1]:
  path=[A(x*d,y,z) for x,y,z in [(.091,1.439,.103),(.076,1.391,.129),(.023,1.30,.157),(-.05,1.19,.137),(-.107,1.123,.111)]]
  if d==1:path=path[:3]+[A(0,1.266,.152)]
  m.line(1,path,(len(path))*[(.025,.012)],8,X);m.line(2,[p+A(0,0,.012) for p in path],[(.011,.005)]*len(path),7,X)
 m.line(2,[A(0,y,z) for y,z in [(1.124,-.133),(1.26,-.154),(1.35,-.152),(1.442,-.119)]],.003)
 reg('Pelvis')
 for i in range(3):
  y=1.029+.032*i
  m.loft(5,[(y-.019, .198,.159),(y-.012,.204,.162),(y+.023,.202,.163),(y+.027,.193,.158)],28,lambda p,t,j:p+A(0,.015*sin(t*2+i),0))
 diamond(m,A(-.028,1.064,.18),.033)
 for i in range(2):m.line(5,[A(-.04,1.054,.157),A(-.094,1.01,.148),A(-.136+i*.063,.788+.075*i,.203)],[(.027,.009)]*3,8,X)
def warden(m,reg,joint):
 reg('Head')
 # overlapping nape, centre ridge and horn sockets
 for j in range(3):
  w=.188-j*.018
  for i in range(10):
   a=.766+i*.475
   tile(m,28 if j==2 else 9,a,a+.474,1.493+.049*j,1.558+.049*j,(w,w+.012),(w-.026,w-.015),rivet=True,ed=j==0)
 for d in [-1,1]:
  m.line(6,[A(d*.097,1.634,0),A(d*.128,1.653,0),A(d*.14,1.661,0)],[.059,.062,.056],14)
  m.line(7,[A(d*.127,1.652,0),A(d*.135,1.658,0)],.063,14)
  m.line(12,[A(0,1.602,.178),A(.044*d,1.607,.156),A(.107*d,1.639,.105)],[.015,.032,.015],8)
  m.ball(23,A(.047*d,1.603,.180),(.029,.008,.009),12,ry(d*22)@rz(22*d))
  m.line(6,[A(.004*d,1.577,.18),A(.065*d,1.591,.152),A(.096*d,1.62,.119)],[.004,.003,.001])
  m.line(28,[A(0,1.631,.174),A(.056*d,1.646,.157),A(.123*d,1.652,.099)],[.022,.021,.012],7)
  m.line(6,[A(0,1.614,.193),A(.057*d,1.632,.17),A(.123*d,1.641,.105)],.004)
 for j in range(8):
  m.line(10,[ry(j*45)@A(0,1.624+.126*sin(t),.147*cos(t)) for t in np.linspace(0,pi/2,10)],.004)
 m.line(6,[A(0,1.65+.109*sin(t),.162*cos(t)) for t in np.linspace(0,pi,14)],.014,8)
 for i in range(5):
  x=(i-2)*.016
  m.box(6,A(x,1.532,.162-abs(x)*.35),(.0046,.036-abs(x)*.28,.011),rx(-7)@ry((i-2)*9))
 m.loft(24,[(1.467,.01,.036,0,.08),(1.51,.078,.062,0,.089),(1.57,.089,.076,0,.09),(1.591,.072,.06,0,.071)],10)
 reg('Chest',other=('Pelvis',lambda p:1-smooth((p[1]-1.04)/.19)))
 for j in range(4):
  y=1.085+j*.075;w=.223+.024*sin(j*.84)
  for i in range(20):
   t=pi*i/10
   tile(m,[28,9,9,28][(i+j)%4],t,t+pi/10,y,y+.087,(w,w-.045),(w-.012,w-.056),rivet=True)
 m.band(14,1.398,.023,.245,.19)
 diamond(m,A(0,1.281,.211),.045)
 for d in [-1,1]:
  m.line(14,[A(d*.122,1.364,.165),A(d*.155,1.444,.092),A(d*.147,1.468,0),A(d*.141,1.428,-.112),A(d*.128,1.355,-.17)],[(.03,.016)]*5,9,X)
  m.box(6,A(d*.131,1.39,.166),(.031,.015,.014),ry(25*d)@rz(-17*d))
 reg('Pelvis')
 for i in range(3):
  y=1.043+i*.034
  m.loft(21,[(y-.022,.225,.176),(y-.012,.236,.187),(y+.007,.24,.186),(y+.025,.234,.18)],30,lambda p,t,j:p+A(0,.007*sin(t*4+i),0))
  for j in range(24):
   a=j*pi/12
   m.line(8,[A(.24*sin(a+t),y+v+.007*sin(a*4+i),.188*cos(a+t)) for t,v in [(-.08,-.011),(0,0),(.068,.011)]],.0025,4)
 for d in [-1,1]:
  m.ball(21,A(.021*d,1.066,.186),(.036,.059,.043),12,rz(-29*d))
  m.line(21,[A(.014*d,1.025,.176),A(.052*d,.927,.198),A(.069*d,.736,.228)],[(.028,.021)]*3,10,X)
 m.loft(8,[(.613,.168,.202),(.76,.165,.197),(1.049,.177,.156)],20)
 for k,d in [('L',-1),('R',1)]:
  joint('Skirt'+k)
  for j in range(5):
   w=.363-j*.027;z=.234-j*.014
   for i in range(9):
    t=.329*i+.20
    a,b=(t,t+.329) if d==1 else (-t-.329,-t)
    tile(m,[28,9,9,28][(i+j)%4],a,b,-.421+j*.083,-.321+j*.083,(w,z),(w-.04,z-.012),-d*.1,rivet=True,ed=j==0)
  joint('Mantle'+k,rz(15*d))
  m.ball(8,A(0,.001,0),(.12,.108,.131),16)
  m.ball(10,A(.027*d,.042,0),(.099,.082,.157),14)
  m.line(6,[A(-.04*d,.066,.135),A(-.021*d,.103,.106),A(.048*d,.134,0),A(-.02*d,.108,-.094),A(-.035*d,.063,-.145)],.012)
  m.line(6,[A(.053*d,.128,.014),A(.103*d,.112,.014),A(.149*d,.071,.014)],.011)
  for j in range(3):
   w=.173-j*.012
   for i in range(6):
    a=(i-3)*.57+pi*.5*d;lo=-.183+j*.085
    tile(m,[28,9,9][j],a,a+.57,lo,lo+.118,(w,.20),(w-.052,.152),.009*d,ed=True,arc=.002)
   for a in [d*pi*.5-1.65,d*pi*.5+1.65]:
    m.line(6,[A(.009*d+r*sin(a),y,z*cos(a)) for r,y,z in [(w,lo,.197),(w-.025,lo+.057,.174),(w-.057,lo+.118,.145)]],.009)
   if j==2:m.line(6,[A(.009*d+(w-.052)*sin(a),lo+.115,.154*cos(a)) for a in np.linspace(d*pi*.5-1.66,d*pi*.5+1.66,18)],.011)
def weapon(e):
 m=Shape();m.reg('Grip',r=rx(90))
 length=1.56 if e else 1.32;h=-.345 if e else -.25
 m.band(12,(h+.114)/2,.114-h,.026,.026)
 for i,y in enumerate(np.arange(h+.019,.1,.024)):
  m.band(8 if e else 22,y,.023,.029,.029,.001,12)
 if not e:
  for d in (-1,1):
   m.line(24,[A(.029*sin(t*d),mix(h,.10,t/(18*pi)),.029*cos(t*d)) for t in np.linspace(0,18*pi,125)],.003,4)
 m.band(6,h,.048,.039,.039);m.band(7,h+.016,.005,.04,.04)
 m.band(6,.09,.031,.034,.034)
 if e:
  m.box(6,A(0,.118,0),(.048,.024,.115),b=.009)
  m.box(7,A(0,.127,0),(.05,.007,.116),b=.004)
 else:
  tor(m,6,A(0,.116,0),.078,.009,36,8);tor(m,7,A(0,.117,0),.04,.009,26)
  for i in range(8):m.box(6,ry(i*45)@A(0,.116,.058),(.009,.009,.018),ry(i*45))
 m.band(6,.139,.03,.027,.042 if not e else .065)
 # edge on local -Y, bevel to a razor ridge, centres return to straight datum at tip
 if e:stations=[(.15,.056,-.061),(.38,.073,-.065),(.89,.086,-.082),(1.19,.079,-.123),(1.27,.071,-.141),(1.388,.059,-.113),(1.56,-.046,-.047)]
 else:stations=[(.15,.034,-.031),(.53,.037,-.027),(.83,.033,-.026),(1.07,.024,-.032),(1.212,.007,-.038),(1.32,-.046,-.047)]
 # align the clipping point to the blade tip marker
 rows=[]
 for y,raw,back in stations:
  v=.046*(y/length)**4;w=(.022 if e else .012)*(.12 if y==length else 1)
  rows.append([A(w*x,y,mix(back,raw,u)+v) for x,u in [(-.68,0),(.68,0),(1,.09),(.98,.69),(.05,1),(-.05,1),(-.98,.69),(-1,.09),(-.68,0)]])
 for j,c in enumerate([18,18,17 if not e else 24,19,19,19,17 if not e else 24,18]):
  m.grid(c,[row[j:j+2] for row in rows],True)
 return m
