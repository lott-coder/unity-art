from clay import *
import clay
def flower(p,s,axis=Z,high=False):
 with frame(p,pose(axis),s):
  for j in range(5):
   a=j*tau/5
   oval((.534*cos(a),.534*sin(a),.077),(.54,.385,.16),[45,46,46,47,45][j],9 if high else 5,6 if high else 3,rot(a,Z)@rot(-.23,Y))
   if high:
    d=V([cos(a),sin(a),0]);post(d*.076+.17*Z,d*.355+.33*Z,.017,12,5);oval(d*.355+.33*Z,.047,11,6,4)
  oval(.21*Z,.236,11,8,5)
def wrap(p,axis,r,num=5,c=5):
 with frame(p,pose(axis)):
  for j in range(num):ring3((0,0,.038*(j-.5*num)),r,.022,c,Z,16,6)
  for j in (-1,1):
   pipe([(r*cos(t),r*sin(t),.018*num*sin(t+j*.5)) for t in np.linspace(pi,tau,17)],.018,4,6)
  for j in (-1,1):
   pipe([(0,-r,0),(.086*j,-r-.03,-.04),(.082*j,-r-.09,.012),(0,-r-.022,.026),(.03*j,-r-.14,-.16)],.021,5,6,smooth=True)
def icicle(p,h,w):
 with frame(p):
  pipe([(0,.05,0),(0,-h*.14,0),(.07*w,-h*.61,0),(-.1*w,-h,0)],[w,w*.92,w*.48,.001],36,7)
  pipe([(0,.0,-w*.9),(0,-h*.39,-w*.74),(-w*.06,-h*.91,-w*.17)],[w*.21,w*.111,.002],38,4)
def segment(r1,r2,y0,y1,a,b,c,n=5,bev=.016):
 # sector cut from dressed stone in XZ
 vs=[]
 for t in np.linspace(a,b,n+1):
  ps=V([[r1+bev,y0],[r2-bev,y0],[r2,y0+bev],[r2,y1-bev],[r2-bev,y1],[r1+bev,y1],[r1,y1-bev],[r1,y0+bev],[r1+bev,y0]])
  vs.append(ps[:,0,None]*polar(t)+ps[:,1,None]*Y)
 grid(vs,c,wrap=True)
 face(vs[0][:-1],c,True);face(vs[-1][:-1],c)
def mill():
 part('Frame/BoulderShoes')
 for k in [-1,1]:
  z=k*1.55
  for s in [-1,1]:
   x=1.38*s
   part('Frame/BoulderShoes')
   for j,(h,w,c) in enumerate([(-1.44,1.16,25),(-.91,.99,26),(-.45,.83,29),(-.15,.75,30)]):
    plank((x,h,z),(w,[1,.6,.43,.24][j],w*.89),c,rot(U(-.08,.08)),.22)
   part('Frame/CrossBraces')
   beam((x,-.3,z),(0,2.42,z),.364,2,.315)
   beam((x,-.14,z),(.21*s,1.68,z),.17,3,.26)
   for y in [.23,1.84]:wrap((s*1.38*(2.42-y)/2.72,y,z),[-x,2.72,0],.222,4,5 if y>1 else 6)
   beam((x,.39,z),(0,.39,z),.24,6,.21)
   beam((x,-.3,z),(x,-.3,z+.96*k),.22,6)
   beam((x,.03,z+.87*k),(0,1.81,z),.16,3)
   part('Frame/Bearing')
   beam((s*.592,2.065,z),(s*.592,3.132,z),.097,7)
   for y in [2.17,2.34,2.94,3.1]:
    post([s*.592,y-.032,z],[s*.592,y+.038,z],.095,11,8)
   for y in (2.18,2.39,2.98):
    post((s*.52,y,z-.44),(s*.52,y,z+.44),.066,7,10)
    for d in [-1,1]:oval((s*.52,y,z+.428*d),(.084,.086,.051),11,10,5)
  part('Frame/CrossBraces')
  beam((0,-1.77,z),(0,2.16,z),.39,6,.35)
  for h,c,d,w in [(.11,6,.285,.383),(.41,3,.186,.388),(1.85,4,.224,.33)]:beam((-.95,h,z),(.95,h,z),d,c,w)
  part('Frame/Bearing')
  for h,w,d,c in [(2.02,1.92,.22,1),(2.21,1.66,.22,3),(2.335,1.53,.074,11),(2.85,1.41,.17,7),(3,1.63,.15,4),(3.10,1.3,.066,2)]:
   beam((-w*.5,h,z),(w*.5,h,z),.76,c,d)
  for j in [-1,1]:
   box((j*.448,2.61,z),(.255,.55,.75),2)
  for pos,rad,c in [(1.43,.48,7),(1.875,.429,15),(1.944,.342,11)]:
   post((0,2.6,z),(0,2.6,k*pos),rad,c,32)
  for j in range(12):
   a=j*pi/6;oval((.391*cos(a),2.6+.391*sin(a),k*1.9),(.037,.037,.045),12)
  for j in range(5):
   y=-.69+.071*j;ring3((0,y,z),.24,.021,55,n=16)
 part('Rotor/Axle')
 post((0,0,-2.09),(0,0,2.09),.25,6,32)
 for k in [-1,1]:
  for pos,rad,c in [(2.08,.236,3),(2.107,.17,11),(2.129,.112,7)]:
   post((0,0,k*(pos-.063)),(0,0,k*pos),rad,c,16)
  flower((0,0,2.133*k),.09,Z*k,True)
  z=.66*k
  part('Rotor/Hoops')
  with frame((0,0,z),rot(pi/2,X)):
   for j in range(16):
    a=j*pi/8
    for r1,r2,w,c in [(3.117,3.408,.096,2+j%3),(2.71,2.9,.09,2+(j%2))]:
     segment(r1,r2,-w,w,a+.002,a+pi/8-.002,c,6)
   for u in [2.728,2.89,3.132,3.383]:
    ring3((0,k*.097,0),u,.019,5,Y,96,6)
  part('Rotor/Hub')
  for pos,rad,h,c in [(z,.741,.22,6),(z+.12*k,.66,.184,9),(z+.222*k,.54,.09,2),(z+.279*k,.394,.1,15)]:
   post((0,0,pos-h/2),(0,0,pos+h/2),rad,c,48)
   ring3((0,0,pos+k*h*.5),rad*.938,.035,11,Z,48)
  for j in range(16):
   a=j*pi/8
   def P(r,t=a,h=z):return V((r*cos(t),r*sin(t),h))
   oval(P(.523,a,z+.29*k),.054,12,9,5)
   part('Rotor/Spokes')
   beam(P(.397,a,z-.136*k),P(3.48,a,z-.136*k),.162,3+j%2,.15,Z)
   beam(P(.736,a,z-.142*k),P(2.8,a+pi/8,z-.143*k),.085,2,.12,Z)
   for u in [.839,2.63,3.04]:
    beam(P(u-.038,a,z-.136*k),P(u+.038,a,z-.136*k),.19,6,.187,Z)
   beam(P(3.05),P(3.467),.177,15,.264,Z)
   for u in [2.81,3.235,3.379]:
    post(P(u),P(u,a,z+.158*k),.047,11,8)
   part('Rotor/Ladles')
   vs=[P(r,a+t,z) for r,t in [(3.047,.09),(3.56,.08),(3.62,.29),(3.19,.27)]]
   face(vs,15,both=True)
   for l in range(3):
    u=3.24+.117*l
    beam(P(u,a+.099,z),P(u+.04,a+.28,z),.039,18,.054,Z)
   if k==1:
    for u,v,t1,t2 in [(3.047,3.56,.09,.08),(3.047,3.19,.09,.27),(3.19,3.62,.27,.29)]:
     p1=P(u,a+t1,0);p2=P(v,a+t2,0)
     R=pose(p2-p1,Z)
     plank((p1+p2)*.5,[.072,1.392,np.linalg.norm(p2-p1)+.03],6 if v<3.3 else 3,R)
     beam(P(v,a+t2,-.746),P(v,a+t2,.746),.084,5)
    for d in [-1,1]:
     for u in [.112,.263]:
      oval(P(3.48,a+u,d*.711),(.044,.044,.042),11,7,5)
 part('Frozen/BlueIce')
 for j in range(104):
  a=U(3.96,5.56);k=C([-1,1]);u=U(3.23,3.51)
  p=(u*cos(a),2.6+u*sin(a),k*.741)
  icicle(p,U(.099,.61),U(.026,.075))
 for k in [-1,1]:
  for j in range(20):
   x=U(-2.26,2.26)
   oval((x,-.85,k*U(.6,1.34)),(U(.34,.82),.088,.26),C([34,35,36]),9,4,rug=.11)
 part('Thawed/Foam')
 for j in range(47):
  x=U(-1.95,1.95);oval((x,U(-.94,-.66),U(-1.11,1.1)),(U(.05,.27),U(.04,.16),.13),C([34,35,37]),7,4)
 part('Frame/Jetty')
 for j in range(14):
  beam((-3.51,-.092,-2.86-.34*j),(3.29,-.092,-2.86-.34*j),.336,2+j%3,.208)
 for x in (-3,-1.5,1.5,3):
  beam((x,-.31,-2.66),(x,-.31,-7.65),.23,6)
  for z in [-3,-6.8]:
   post((x,-2.41,z),(x,.276,z),.182,6);wrap((x,.119,z),Y,.19,4)
