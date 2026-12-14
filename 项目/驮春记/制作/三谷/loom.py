from mill import *
def lantern(p,s=1):
 with frame(p,None,s):
  post((0,.42,0),(0,.75,0),.022,5)
  oval(zero,(.34,.452,.34),9,24,14,rot(pi*.5,X),.73)
  for h,w in [(.414,.2),(.374,.237),(-.374,.237),(-.414,.2)]:
   ring3((0,h,0),w,.025,11,Y,20)
  for h in [-.46,.46]:post((0,h-.046,0),(0,h+.046,0),.191,6,16)
  for t in np.arange(10)*pi/5:
   pipe([Y*y+polar(t)*r for y,r in [(-.414,.19),(-.31,.286),(0,.342),(.31,.286),(.414,.19)]],.012,11,5,smooth=True)
  for j in range(7):post((0,-.45,0),polar(j)*.062-Y*U(.69,.82),[.017,.024],10,5)
  flower((0,0,-.345),.157,-Z,True)
def drape(a,b,h,c,detail=False):
 p,q=V(a),V(b);x=q-p;rows=[]
 for v in np.linspace(0,1,8):
  rr=[]
  for t in np.linspace(0,1,12):
   rr.append(p+x*t+V([0,-(1-.21*max(0,1-abs(t-.5)*4))*v*h,.054*sin(t*7+v*1.6)+v*v*.16]))
  rows.append(rr)
 grid(rows,c);grid(rows,c,True);pipe(rows[-1],.017,12,5)
 for j in range(10):post(mix(rows[5][j],rows[6][j],.4),mix(rows[5][j+1],rows[6][j+1],.42)-x*.027,.01,13,4)
 flower(.5*(p+q)-Y*.39*h-Z*.027,.185*h,-Z,detail)
def canopy(prefix='Eaves',tea=False):
 part(prefix+'/Rafters')
 for x in np.linspace(-4.23,4.23,13):
  for k in [-1,1]:
   pipe([(x,roof(x,z)-.165,k*z) for z in np.linspace(0,3.7,13)],.101,2,8)
   post((x,roof(x,3.7)-.16,k*3.47),(x,roof(x,3.7)-.16,k*3.78),.072,5,10)
  if abs(x)<3.67:
   beam((x,3.31,-2.84),(x,3.31,2.84),.175,2)
   for k in (-1,1):beam((x,3.33,k*2.34),(x,5.49,0),.14,3)
 part(prefix+'/Ridge')
 beam((-4.52,5.63,0),(4.52,5.63,0),.28,6,.236)
 for k in (-1,1):
  pipe([(0,5.71,0),(3*k,5.72,0),(4.31*k,6.01,0),(4.65*k,6.33,0)],[.141,.145,.178,.035],15,11,smooth=True)
  for j in range(4):oval((k*(4.08+j*.123),6.07+j*.095,0),.115-j*.014,11)
  for z in [0,1,2,2.78,3.48]:
   t=max(.0,z);pipe([(x,roof(x,t)-.24,k*t) for x in np.linspace(-4.42,4.42,19)],.091,3,8)
  part(prefix+'/GlazedTiles')
  for j in range(12):
   t=j*3.7/12
   for ix,x in enumerate(np.arange(-4.4,4.39,1.1)):
    h=np.linspace(t,min(t+.327,3.7),3);xs=np.linspace(x,x+1.104,5)
    verts=[[(u,roof(min(u,4.4),z)-.001*j+(.024 if z==h[-1] else .0),k*z) for u in xs] for z in h]
    grid(verts,C([15,15,17,17,18]) if not tea else C([1,2,3]),k>0)
    grid((V(verts)-Y*.055),6,k<0)
  for j,x in enumerate(np.linspace(-4.4,4.4,33)):
   pipe([(x,roof(x,v)+.044,k*v) for v in np.linspace(0,3.7,14)],.083,17 if not tea else 6,9)
   post((x,roof(x,3.7)+.044,k*3.64),(x,roof(x,3.7)+.044,k*3.778),.093,15,10)
   oval((x,roof(x,3.7)+.044,k*3.78),(.044,.044,.028),11,8,4)
  for h,w,c in [(-.19,.087,2),(-.07,.093,9),(-.036,.023,11)]:
   pipe([(x,roof(x,3.7)+h,k*3.67) for x in np.linspace(-4.43,4.43,39)],w,c,9)
  if not tea:
   part('Frozen/Snowcap')
   for j,x in enumerate(np.linspace(-4.26,4.26,40)):
    amount=(.54+.28*sin(x*1.8)+.12*sin(x*4.11)+U(-.13,.13))*(1 if k>0 else (.25 if x<2.21 else 1))
    z0=.26;z1=min(3.67,max(.48,amount*4.642));v=np.linspace(z0,z1,11)
    pipe([(x,roof(x,z)+.069,k*z) for z in v],[.066]+[.159]*9+[.04],37,7,aspect=.79)
    if z1>3.61:icicle((x,roof(x,3.7),k*3.72),U(.18,.89),U(.034,.079))
def joinery(tea=False):
 part('Framework/Stilts')
 for x in (-3.61,-1.21,1.21,3.61):
  for k in [-1,1]:
   z=k*2.6
   beam((x,-5.47,z),(x,3.43,z),.296,2)
   for y,w,c in [(-1.9,.83,25),(-1.48,.74,29),(-1.16,.57,28),(.13,.533,26),(.298,.455,30),(.388,.35,11),(2.88,.408,9),(3.14,.6,6),(3.3,.82,4)]:
    plank((x,y,z),(w,.13 if y>0 else .46,w*.94),c)
   beam((x,-2.41,z),(x,-.35,-.58*z),.218,6)
   beam((x,-1.86,z),(x*.48,-.29,z),.227,3)
   part('Framework/Brackets')
   for s in (-1,1):
    beam((x,2.05,z),(x+.78*s,3.11,z),.138,3)
    beam((x,2.4,z),(x,3.39,z+.83*s),.134,3)
    beam((x,2.82,z),(x,3.05,z+.64*s),.115,4)
    oval((x+s*.24,2.41,z+k*.073),(.045,.045,.043),11,10,6)
   wrap((x,2.06,z),Y,.196)
   beam((x-.73,2.907,z),(x+.73,2.907,z),.31,2,.167)
   beam((x,3.14,z-.71),(x,3.14,z+.71),.208,3,.16)
   for d in (-1,1):oval((x,3.14,z+d*.707),(.061,.061,.042),11)
   part('Framework/Stilts')
  beam((x,-.25,-3.81),(x,-.25,3.37),.28,2,.36)
 for k in [-1,1]:
  for y,h,c in [(-.42,.32,1),(2.99,.238,2),(3.2,.165,9),(3.32,.054,11)]:
   beam((-4.18,y,2.6*k),(4.18,y,2.6*k),.244,c,h)
  if not tea:
   part('Framework/Lattice')
   for z in np.linspace(-2.56,2.56,19):
    x=k*3.61
    beam((x,.04,z),(x,1.423,z),.273,C([2,3,6]),.114)
    beam((x,1.43,z),(x,3,z),.051,3)
    for y in [1.78,2.61]:
     beam((x,y-.12,z),(x,y+.12,z+.14),.034,5)
     beam((x,y+.12,z+.14),(x,y-.12,z+.284),.034,5)
   for y in [.2,1.4,1.665,2.1,2.47,2.87,3.12]:
    beam((x,y,-2.6),(x,y,2.6),.129,2,.118)
   beam((x,.28,0),(x,5.39,0),.173,3)
   for z in [-2.7,2.7]:beam((x,3.2,z),(x,5.55,0),.21,1)
   for z in np.arange(-1.73,1.8,.48):beam((x,3.21,z),(x,5.54-abs(z)*.83,z),.049,3)
   part('Framework/Back')
   for j in range(12):
    x=k*(.15+j*.296)
    beam((x,0,2.56),(x,2.97,2.56),.29,C([2,3,4]),.113)
    beam((x,1.15,2.44),(x,2.37,2.44),.27,13 if 2<=j<=8 else 2,.031)
   for y in [.4,1.15,2.28,2.52]:beam((0,y,2.39),(3.6*k,y,2.39),.16,1,.14)
   beam((0,.14,2.72),(3.57*k,2.76,2.72),.15,2)
   lantern((k*3.25,2.38,-3.3),.92)
 part('Framework/Floor')
 for x in np.arange(-3.91,3.99,.282):
  beam((x,-.095,-3.77),(x,-.095,3.256),.276,C([2,3,4]),.189)
  for z in [-3.6,3.11]:oval((x,0,z),(.028,.013,.028),7,6,4)
 for j in range(3):beam((-2.78,-.08-j*.14,-3.92-.34*j),(2.78,-.08-j*.14,-3.92-.34*j),.35,3,.16)
def spool(x,y,z,h=.28,c=9,r=.125):
 for dh in [0,h]:post((x,y+dh,z),(x,y+dh+.034,z),r*1.28,4,18)
 post((x,y+.035,z),(x,y+h,z),r,c,20)
 post((x,y+h,z),(x,y+h+.07,z),r*.39,2,10)
 for j in range(10):ring3((x,y+.044+(h-.063)*j/9,z),r,.008,c if j%4 else 12,n=18,m=4)
def bench():
 for x in [-2.01,2.01]:
  for z in [-3.33,-2.61]:
   beam((x,0,z),(x,.971,z),.138,2)
   beam((x,.29,z),(x*.76,.88,z),.082,3)
  beam((x,.18,-3.42),(x,.18,-2.51),.087,1)
 beam((-2.11,.31,-3.02),(2.11,.31,-3.02),.1,3)
 for z in np.arange(-3.423,-2.38,.26):beam((-2.39,.882,z),(2.39,.882,z),.255,4,.128)
def store():
 canopy();joinery()
 part('Dye/Bunting')
 for k in [-1,1]:
  for j in range(10):
   x=-3.53+.78*j;y=3.03-.28*(1-(x/3.6)**2);z=3.012*k
   post((x-.432,y,z),(x+.412,y,z),.026,5,6)
   if j not in (4,5) or k>0:
    drape((x-.325,y,z),(x+.325,y,z),.78+.13*sin(2*j),[9,10,11,14][j%4],True)
  for s in [-1,1]:post((3.91*s,3.08,k*3.012),(3.61*s,3.16,k*2.6),.061,3)
 part('CuttingBench/Cedar');bench()
 part('CuttingBench/PaperAndSilk')
 for j in range(5):spool(1.26+j*.21,.947,-2.728,h=.261+.061*sin(j*1.96),c=[9,14,11,41,16][j],r=.079)
 for j in range(3):
  z=-3.29+.26*j;x=-2+j*.08
  post((x,.998,z-.08),(x,1.01,z+.21),.1,[13,9,14][j])
  ring3((x,1.01,z+.214),.054,.009,2,Z)
 for j in range(9):plank((-.978,.956+.009*j,-2.968),(.674,.007,.801),13 if j%3 else 42,rot(.23+U(-.06,.06)))
 for j in range(27):
  x=U(-.54,1.1);z=U(-3.46,-2.66);y=.95+.0006*j
  face([[x,y,z],[x+U(.08,.31),y,z+U(-.11,.13)],[x+U(.15,.32),y+.006,z-.126]],C([14,13,9,11]),both=True)
 for j in range(5):
  a=U(-.21,.21)
  with frame((-.068,.987+j*.012,-2.657+j*.034),rot(a)):
   beam((-.512,0,0),(.71,0,0),.022,5,.012)
 for j in range(2):
  q=j*2-1;ring3((.59+.07*q,.997,-3.22),.059,.014,11,n=18)
  beam((.59+.034*q,.997,-3.242),(.59-.073*q,.998,-3.511),.025,31,.015)
 for j in range(3):
  sp=V([1.34+.221*j,1.061,-2.711])
  pipe([sp,(1.02,.986,-2.98-j*.04),(.41,.962,-3.47-j*.03),(.281,.89,-3.59),(.31,.22,-3.64)],.008,[9,14,11][j],5,smooth=True)
 part('Dye/Racks')
 for j in [-1,1]:
  x=j*2.624
  for z in [-1.48,.1,1.6]:
   beam((x,0,z),(x,2.293,z),.129,3)
   wrap((x,2.021,z),Y,.082,4)
  for y in [.36,.86,1.41,2.04]:
   beam((x-.29,y,-1.68),(x-.29,y,1.67),.487,2,.064)
   for z in np.linspace(-1.41,1.4,7):spool(x-.25,y+.036,z,.294,C([9,11,14,41,8,15]),.113)
def kettle():
 post((1,.04,-2.98),(1,.956,-2.98),.414,25,24)
 for h in [.12,.26,.4,.56,.72,.88]:
  for j in range(9):
   a=(j+.5*(int(h*7)%2))*tau/9
   if .3<h<.64 and sin(a)<-.72:continue
   with frame((1,0,-2.98)):segment(.387,.492,h-.08,h+.064,a,a+.677,C([26,29,54,55]),4)
 for j in range(9):
  a=pi*1.5+U(-.441,.441);p=polar(a)*.42+[1,.367,-2.98]
  oval(p,(.092,.078,.065),C([8,10,9]),7,4)
 for x in [.82,1.04,1.2]:
  post((x,.32,-3.71),(x,.4,-3.2),.064,6)
  post((x,.32,-3.73),(x,.32,-3.71),.044,4)
 for h in [1,1.09]:ring3((1,h,-2.98),.387,.047,7)
 oval((1,1.35,-2.98),(.39,.39,.311),16,28,14,rot(pi/2,X),.83)
 for h,w,c in [(1.62,.241,7),(1.66,.217,11),(1.705,.102,6)]:
  post((1,h-.021,-2.98),(1,h+.036,-2.98),w,c,24)
 pipe([(.72,1.26,-2.98),(.51,1.35,-2.98),(.38,1.611,-2.98),(.3,1.631,-2.98)],[.146,.113,.079,.076],7,14,smooth=True)
 ring3((1,1.5,-2.98),.43,.035,6,Z,31,8,0,pi)
 ring3((1,1.5,-2.98),.43,.048,4,Z,15,8,1.04,2.1)
 for j in range(3):
  x=-.38-.35*j
  post((x,.95,-3),(x,1.112,-3),[.083,.146],14,16)
  ring3((x,1.114,-3),.144,.014,12,n=20)
  post((x,1.11,-3),(x,1.117,-3),.128,1,16)
def tea():
 canopy('TeaRoof',True);joinery(True)
 part('Hearth')
 with frame((-.984,0,0),None,.647):
  with frame((0,.514,-1.604)):bench()
 for x in [-2.285,.316]:
  for z in [-3.195,-2.724]:beam((x,0,z),(x,.858,z),.094,2)
 kettle()
 for k in [-1,1]:
  part('Wool')
  lantern((k*3.28,2.253,-3.33),1.18)
  drape((k*1.11,3.051,-2.74),(k*2.87,3.051,-2.74),1.044,14,True)
  part('Seats')
  for j in [-1,1]:beam((k*2.32,.03,j*1.58),(k*2.32,.69,j*1.58),.21,2)
  beam((k*2.32,.65,-1.94),(k*2.32,.65,1.94),.72,3,.166)
  for z in [-1.11,0,1.11]:
   oval((k*2.32,.805,z),(.382,.428,.134),9,18,9,rot(pi/2,X),.57)
   ring3((k*2.32,.84,z),.385,.019,11,n=24)
 for x in [-1.84,0,1.84]:
  post((x,.02,2.39),(x,2.65,2.39),.119,3)
 for y in [.423,.69,1.022]:beam((-3.61,y,2.39),(3.61,y,2.39),.105,4)

