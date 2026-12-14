from stars import *
def rock(p,size,c=27,snow=True,n=10):
 with frame(p,rot(U(-pi,pi))):
  xx,yy,zz=size
  co,si=angles(n);w=np.random.uniform(.8,1.17,len(co));w[-1]=w[0]
  bulge=U(-.33,.33);tilt=U(-.26,.26)
  vs=[]
  for h,s in [(-1,.47),(-.42,.906),(.22,1),(.7,.84),(.92,.53),(.99,.31),(1,.005)]:
   a=np.stack([(co*w*s+bulge*h)*xx,(h+co*s*tilt)*yy,si*w*s*zz],1)
   vs.append(a)
  grid(vs,c,True,wrap=True);face(vs[0][:-1],c)
  if snow:
   g=V(vs[3:])*[1.067,1.053,1.067]+Y*.015
   g[0,:,1]-=(si+1)*.081*yy
   grid(g,C([36,37,37,38]),True,wrap=True)
def conifer(p,h):
 with frame(p,rot(U(0,tau)),h):
  post((0,-.17,0),(0,.91,0),[.049,.013],6,7)
  for j in range(5):
   b=.18+j*.156;r=.225-j*.028;n=13
   co,si=angles(n)
   w=np.array([U(.89,1.28) for i in co]);w[-1]=w[0]
   def row(h,s):
    return np.stack([co*w*r*s,h+(1-w)*.27*s,si*w*r*s],1)
   for c,s,t in [(C([48,49,17]),1,0),(C([35,36,37]),.88,.06)]:
    vs=[row(b+t-.018,s*.67),row(b+t,s),row(b+.153+t,s*.483),row(b+.316+t*.42,s*.01)]
    grid(vs,c,True,wrap=True);face(vs[0][:-1],c)
def tuft(p,h):
 with frame(p,rot(U(0,pi)),h):
  for j in range(7):
   t=j*2.4;d=polar(t);e=polar(t+.5*pi);q=d*U(.17,.61)+Y*U(.49,1.31)
   v=V([[-e*.081-Y*.071+d*.12,e*.081-Y*.071+d*.12],[q*.46+Y*.13-e*.081,q*.46+Y*.13+e*.081],[q,q+e*.004]])
   c=C([51,52,53,61,62]);grid(v,c);grid(v,c,True)
def paving(x,y,z,d,c,angle=0):
 with frame((x,y,z),rot(angle)):
  t=U(.06,.22);x,h,z=V(d)*.5
  contour=V([[-x+t*x,0,-z],[x*.89,0,-z],[x,0,-z*.55],[x*.94,0,z*.7],[x*.81,0,z],[-x*.67,0,z],[-x,0,z*.63],[-x,0,-z*.53]])
  contour*=np.random.uniform(.919,1.055,contour.shape);top=contour*.938+Y*h
  face(top,c,True);grid([np.vstack([p,p[0]]) for p in (contour-Y*h,contour+Y*.38*h,top)],c,True,wrap=True)
def trails(r,i,secondary,a,b,row):
 part('Weathering/Side' if secondary else 'Weathering/Path')
 for z in np.arange(a,b-.1,1.64):
  B=min(z+1.64,b)
  zs=np.linspace(z,B,7)
  band=[]
  for t in zs:
   x,w,h=row(t)
   ww=(1.26 if secondary else 2.14)+.164*sin(t*1.749)+.18*cos(t*.861)
   if not secondary:
    f=min(abs(t-s) for s in [34,89,143]);ww=min(w*.88,ww+6*exp(-(f*.117)**2))
   band.append([[x+ww*u+h0,h+.026+.003*sin(t*1.27+u),t] for u,h0 in [(-1,-.14*sin(2*t)),(-.76,.03),(0,0),(.76,0),(1,.22*cos(1.18*t))]])
  # continuous ground texture
 for z in np.arange(a+.42,b-.22,.69 if i==2 else 1.31):
  x,w,y=row(z);s=C([-1,1])
  if i==0 and z<8:continue
  flat=min(abs(z-b) for b in [34,89,143])<8.8 and not secondary
  slope=(row(z+.22)[2]-row(z-.22)[2])/.44
  if not flat and i==2 and slope>.075 and not secondary:
   for j in [-1,1]:
    paving(x+j*.883,y-.093,z,(1.816,.273,.729),C([27,28,29,30]))
   for j in [-1,1]:
    post((x+1.54*j,y+.046,z-.189),(x+1.54*j,y+.046,z+.23),.026,11,6)
  else:
   for j in range(1 if flat else 3):
    xx=x+U(-1.7,1.7) if not flat else x+s*U(4.5,8.6)
    d=U(.21,1.2)
    paving(xx,y-.044,z+U(-.104,.104),(d,.157,d*U(.44,.87)),C([[59,58,56,30],[57,59,61,56],[29,28,31,63]][i]),U(-.25,.25))
  if flat:continue
  for s in [-1,1]:
   if not secondary and 52<z<64 and s==r.s:continue
   if secondary and z<62 and s==-r.s:continue
   if z>79 and secondary:continue
   p=V([x+s*(w-U(.06,.56)),y-.13,z])
   if U(0,1)<.43:rock(p,[U(.41,1.44),U(.19,.57),U(.45,1.31)],C([26,29,30,28]),True,8)
   if U(0,1)<.62:tuft(p-X*s*.481+Y*.164,U(.34,.78))
   for l in range(3):
    v=p-X*s*U(.3,1.35)+Y*.13
    oval(v,[U(.054,.233),U(.031,.116),U(.093,.415)],C([29,28,30,63,31]),6,3,rug=.2)
 for z in np.arange(a+2,b-1,5.1):
  x,w,h=row(z)
  for s in (1,-1):
   if (not secondary and s==r.s and 52<=z<=85) or secondary:continue
   if 106<z<130 or 49<z<63 or 74<z<81:continue
   if not secondary and ((i==0 and z<18) or (34<z<50 and i==0 and s<0) or (i==1 and z<=11 and s>0) or (109<z<121 and s>0)):continue
   p=V([x+w*s,h,z]);d=U(1.7,4.62)
   if i==0 and s<0:d*=.46
   part('Banks/Crag'+str(int(z/44)))
   rock(p+X*s*(d*1.17)-Y*d*.65,(d,d*U(.79,1.69),d*U(.61,1.36)),C([26,29,25,27,17]),True,10)
   if U(0,1)<.35 and z<132 and ((s!=r.s or not 43<z<88) and not 44<z<65):
    conifer(p+X*s*(d+.216)-Y*.42,U(4.9,9.65))
   for j in range(3):rock(p+X*s*U(.48,1.91)+Z*U(-1.83,1.83)-.61*Y,(U(.62,1.53),U(.41,1.68),U(.45,1.46)),C([25,26,29,30]),True,8)
def horizon(r,i):
 part('Vista/Shoulders')
 for s in [-1,1]:
  for j in range(19):
   z=U(-17,185);zz=max(r.lo,min(z,r.hi))
   x,w,y=r.at(zz);xx=x+s*U(46,72)
   if i==0:xx=x+s*U(39,59)
   w=U(9,21);h=U(12,31)
   if i==1 and s<0:h*=.53
   p=V([xx,y-10,z])
   rock(p,(w,h,w*.86),C([17,18,25,29]),True,11)
   for l in range(4):
    q=V([xx-s*U(.4,.79)*w,y+.39*h-9,z+U(-5,5)])
    rock(q-18*Y,(6.21,19.17,6.24),25,True,8)
    conifer(q,U(5.6,15.71))
  for j in range(26):
   x=s*U(54,131);z=U(-62,258)
   rock((x,-22,z),(U(16,39),U(28,78),U(20,42)),C([28,29,30,31,63]),True,10)
 for j in range(16):
  rock((U(-65,65),-22,C([U(-68,-32),U(194,231)])),(U(15,34),U(38,76),U(14,31)),C([28,30,31,63]),True,12)
 part('Vista/Cloudsea')
 if i:
  for j in range(52):
   x=U(-69,69);z=U(-28,196)
   oval((x,-14,z),(U(11,37),U(1.21,3.82),U(4.4,12)),C([31,35,36]),8,5,rug=.14)
 for j in range(5):
  part('Skydrift/Wisp'+str(j));x=C([-1,1])*U(34,57);z=U(12,170);y=r.at(min(z,159))[2]+U(10,19)
  for n in range(6):
   oval((x+U(-6,6),y+U(-.28,1.1),z+U(-3,3)),(U(2,9),U(.89,1.76),U(1.2,3.96)),C([36,37]),13,7,rug=.043)
  clay.job.keys['Wind'+str(j)]=['Skydrift/Wisp'+str(j),'x',16+3*j,3.4+.24*j]
def water(i):
 if not i:
  for root,c,y in [('WinterRill',34,-.86),('SpringRill',33,-.94)]:
   part(root)
   for x in range(-60,60,12):
    for z in range(-41,205,12):
     face([(x,y,z),(x,y,z+12),(x+12,y,z+12),(x+12,y,z)],c)
   for j in range(860):
    x=U(-28,28);z=U(-5,169)
    if c==34:
     pts=[(x,y+.01,z),(x+U(-1.3,1.2),y+.017,z+.45),(x+U(-1.3,1.2),y+.013,z+1.05)]
     pipe(pts,[.009,.023,.001],C([33,35,36]),4)
    else:
     oval((x,y+.006,z),(U(.4,1.61),.018,U(.051,.21)),C([32,34,35]),6,3)
 else:face([(-140,-19,-81),(-140,-19,291),(140,-19,291),(140,-19,-81)],35)

