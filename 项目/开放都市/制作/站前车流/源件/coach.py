from fleet_design import *
import sys, json, numpy as np
from collections import defaultdict
draft='--draft' in sys.argv
density=32 if '--fine' in sys.argv else 24
A=np.array
X=A([1.,0,0]);Y=A([0.,1,0]);Z=A([0.,0,1.])
def unit(x):return x/max(1e-8,np.linalg.norm(x))
def tone(c,k):return ''.join('%02x'%min(255,round(k*i)) for i in bytes.fromhex(c[:6]))+c[6:]
# Alpha is a discrete surface code. UV uses upper-left atlas measurements.
def code(c,i):return c+'%02x'%i
p=code('ffffff',20);top=code('ffffff',40);stripe=code('ffffff',60)
head=code('fff9db',80);tail=code('e13441',100);stop=code('9d2038',120);sign=code('ffffff',140)
metal=code('dbe5dc',160);inner=code('ffffff',180);plate=code('ffffff',200);printcol=code('ffffff',220)
dark='101828';coal='292939';mid='52546a';brass='e5ac62';gasket='1c2131'
sides=(-1,1)
def face(pts,col,n=None,uv=None):
 v=A(pts,dtype=float);uv=list(uv) if uv is not None else [(992,991)]*len(v)
 if len(v)==4 and np.linalg.norm(v[0]-v[-1])<1e-6:v=v[:-1];uv=uv[:-1]
 cross=np.cross(v[1]-v[0],v[2]-v[0])
 if np.linalg.norm(cross)<1e-8:return
 if n is not None and cross@A(n)<0:v=v[::-1];uv=uv[::-1]
 out[part].append((np.round(v,6).tolist(),col,uv))
def quad(pts,c,n,box=None):
 if box:
  x,y,w,h=box;face(pts,c,n,[(x,y+h),(x+w,y+h),(x+w,y),(x,y)])
 else:face(pts,c,n)
def plane(o,u,v,c,n=None,box=None):
 o=A(o);u=A(u)/2;v=A(v)/2
 quad([o-u-v,o+u-v,o+u+v,o-u+v],c,n if n is not None else np.cross(u,v),box)
def band(l,m,col,center):
 for i in range(len(l)):
  j=(i+1)%len(l);f=[l[i],l[j],m[j],m[i]]
  face(f,col,np.mean(f,axis=0)-center)
def oblong(w,d,rad=0,n=2):
 a=min(w/2,d/2,rad)
 for i,(x,z) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
  for m in range(n+1 if a else 1):
   ang=(i+m/n)*pi/2
   yield x*(w/2-a)+a*cos(ang),z*(d/2-a)+a*sin(ang)
def shell(o,u,v,rings,col,seg=2,cap=True):
 # profiles along axis cross(u,v) with width, depth, radius, offset, wall hue
 o=A(o);N=np.cross(u,v);last=None
 for w,d,r,f,c in rings:
  pts=[o+x*u+y*v+N*f for x,y in oblong(w,d,r,seg)]
  if last is None:
   if cap:face(pts,col,-N)
  else:band(last,pts,c or col,o+N*((prev+f)/2))
  last=pts;prev=f
 face(pts,col,N)
def case(o,w,h,d,c,r=.02,be=.008,seg=2):
 b=min(be,r*.7,h*.4,d*.25,w*.25)
 if r==0 or b<.0001:shell(o,X,-Z,[(w,d,r,-h/2,None),(w,d,r,h/2,None)],c,seg)
 else:shell(o,X,-Z,[(w-b*2,d-b*2,r-b,-h/2,None),(w,d,r,b-h/2,tone(c,.73)),(w,d,r,h/2-b,None),(w-b*2,d-b*2,r-b,h/2,None)],c,seg)
def rod(a,b,r,c,n=6,r2=None):
 a=A(a);b=A(b);v=unit(b-a);u=unit(np.cross(v,Y if abs(v[1])<.95 else Z));q=np.cross(v,u)
 ring=[cos(i*tau/n)*u+sin(i*tau/n)*q for i in range(n)]
 l=[a+r*i for i in ring];m=[b+(r if r2 is None else r2)*i for i in ring]
 band(l,m,c,(a+b)/2);face(l,c,-v);face(m,c,v)
def oval(o,w,h,d,c,n=10,m=6):
 last=None
 for i in range(m+1):
  al=-pi/2+i*pi/m
  l=[A(o)+.5*A([w*cos(tau*j/n)*cos(al),h*sin(al),d*sin(tau*j/n)*cos(al)]) for j in range(n)]
  if i in [0,m]:
   if i==0:first=l[0]
   else:
    for j in range(n):face([last[j-1],last[j],l[0]],c,l[0]-o)
  elif i==1:
   for j in range(n):face([first,l[j-1],l[j]],c,first-o)
  else:band(last,l,c,o)
  last=l
def tile(x,y,z,w,h,s,c,box=None):plane((x,y,z),-s*X*w,Y*h,c,s*Z,box)
def badge(o,w,h,s,c,box=None):plane(o,Z*s*w,Y*h,c,s*X,box)
def profile():
 # trapezoidal shoulders and inset wheel wells. Cut around the tire envelope, including at steering height
 global surface
 free=r+.046;zs=[-L+.066,-L+.116,-L+.207,j,k,L-.226,L-.123,L-.069]
 for z in (a,b):zs.extend([z+free*cos(i*pi/16) for i in range(17)]+[z-free-.022,z+free+.022])
 zs=sorted(set(round(i,6) for i in zs))
 def surface(z):
  f=max(0.,(abs(z)-L+.226)/.164);wid=W-(.146 if t==0 else .104)*f*f
  hh=h-((.10 if t!=2 else .055)*max(0.,(z-k)/max(.21,L-k))**1.48+.05*f**3 if z>k else .039*f**2)
  return wid,hh
 def base(z):
  q=min(abs(z-a),abs(z-b))
  return r+sqrt(max(0,free**2-q*q)) if q<free+.00001 else .204
 for s in sides:
  last=None
  for z in zs:
   w,y=surface(z);v=base(z)
   cross=[(s*(W-.276),v,z),(s*(w-.015),v,z),(s*w,v+.026,z),(s*w,y-.108,z),(s*(w-.014),y-.048,z),(s*(w-.053),y-.014,z),(s*(w-.108),y,z),(0,y+.009,z)]
   if last:
    for i,co in enumerate([dark,tone(p,.62),p,tone(p,.94),p,p,p if z<j or last[0][2]>=k else coal]):
     face([last[i],last[i+1],cross[i+1],cross[i]],co,[ -Y,s*X-Y,s*X,s*X,s*X+Y,Y,Y][i])
   last=cross
   if z in (zs[0],zs[-1]):
    sig=1 if z>0 else -1
    face(cross[1:]+[(0,.204,z)],p,sig*Z)
  for z in [a,b]:
   ring=[(s*(W-.275),r+free*sin(i*pi/16),z+free*cos(i*pi/16)) for i in range(17)]
   face(ring+[(s*(W-.275),.20,z-free),(s*(W-.275),.20,z+free)],dark,s*X)
   for i in range(16):
    def arc(f,dr,dx):return (s*(W+dx),r+(free+dr)*sin(f*pi/16),z+(free+dr)*cos(f*pi/16))
    for rr,dd,R,D,co in [(0,-.014,.006,.005,coal),(.006,.005,.024,.009,tone(p,.72)),(.024,.009,.038,.0005,p)]:
     face([arc(i,rr,dd),arc(i+1,rr,dd),arc(i+1,R,D),arc(i,R,D)],co,s*X)
  case((s*(W-.036),.226,(a+b)/2),.082,.092,b-a-free*2-.044,ink,.018)
 case((0,.239,0),W*2-.546,.148,2*L-.224,dark,.064)
def loft():
 global part
 w=W-.056;U=W-(.142 if t!=2 else .105)
 for s in sides:
  F=A([s*w,h,k]);B=A([s*w,h,j]);T=A([s*U,H,K]);R=A([s*U,H,J])
  for u,v,z in [(F,T,1),(B,R,-1)]:
   if t==2 and z<0:continue
   rod(u-Z*z*.043,v-Z*z*.033,.059,p,8,.051)
   rod(u-X*s*.052,v-X*s*.045,.033,gasket,6)
  rod(B,F,.038,ink,6)
  rod(R,T,.034,ink,6)
  if t!=2:
   for pos,dp,wid in [(-.25,-.035,.05),(j+.372,J+.154-(j+.372),.027)]:
    rod((s*w,h,pos),(s*U,H,pos+dp),wid,gasket,6)
    rod((s*(w+.031),h,pos),(s*(U+.031),H,pos+dp),wid*.47,ink,6)
  part='Windows'
  quad([B,F,T,R],'496985',s*X,(0,0,1024,1024))
  part='Body'
 for z,d,f in [(1,k,K),(-1,j,J)]:
  part='Windows' if z>0 or t!=2 else 'Body'
  quad([(w*z,h,d),(-w*z,h,d),(-U*z,H,f),(U*z,H,f)],'486987' if part=='Windows' else dark,z*Z,(0,0,1024,1024))
  part='Body'
  rod((-w,h,d),(w,h,d),.03,gasket,8)
  rod((-U,H,f),(U,H,f),.03,ink,6)
 roof=1.54 if t==0 else 1.553 if t==1 else 2.055
 shell((0,H,(J+K)/2),X,-Z,[(2*U+.06,K-J+.068,.08,-.019,ink),(2*U+.105,K-J+.113,.103,.006,ink),(2*U+.112,K-J+.125,.104,.029,top),(2*U+.084,K-J+.086,.12,.054,top),(2*U-.034,K-J-.018,.11,roof-H-.012,top),(2*U-.204,K-J-.204,.09,roof-H,top)],top,4)
 if t==1:
  case((0,1.564,-.145),.71,.055,.375,ink,.066)
  shell((0,1.584,-.145),X,-Z,[(.683,.342,.037,0,None),(.604,.295,.042,.147,None),(.561,.253,.036,.176,None)],code('ffedb3',140),3)
 if t==2:
  case((0,1.504,-.823),1.810,1.448,2.643,top,.064,.042,3)
  case((0,2.228,-.823),1.820,.064,2.662,metal,.045,.02)
def wheels():
 global part
 for s in sides:
  for front,z in [('F',b),('R',a)]:
   part='Wheel'+front+('R' if s>0 else 'L')
   o=A([s*(W-.122),r,z]);piv[part]=o.tolist()
   n=density
   def at(dx,f,i):return o+A([s*dx,f*r*cos(i*tau/n),f*r*sin(i*tau/n)])
   last=None
   for dx,f,col in [(-.1,.72,dark),(-.1,.92,rub),(-.07,1,rub),(.069,1,dark),(.096,.949,'222030'),(.105,.827,rub),(.101,.786,'3c3747'),(.104,.707,rub),(.112,.67,metal),(.112,.59,metal),(.098,.54,mid)]:
    l=[at(dx,f,i) for i in range(n)]
    if last is None:face(l,dark,-X*s)
    else:band(last,l,col,o)
    last=l
   face(l,dark,X*s)
   if not draft:hub(o,s)
 part='Body'
def fleet(tid):
 global t,L,W,r,a,b,h,j,k,H,J,K,out,part,piv
 t=tid;L,W,r,a,b,h,j,k,H,J,K=spec[t]
 out=defaultdict(list);part='Body';piv={}
 profile();loft();wheels()
 if not draft:trim();inside();lights();contact()
 for key,fs in out.items():
  if key in piv:
   for i,(points,c,uv) in enumerate(fs):fs[i]=(np.round(A(points)-piv[key],6).tolist(),c,uv)
 return dict(parts=out,origins=piv)


def hub(o,s):
 def disc(x1,x2,r1,r2,c,n):rod(o+s*x1*X,o+s*x2*X,r1,c,n,r2)
 disc(.097,.115,.096,.086,metal,12)
 disc(.115,.118,.063,.061,ink,12)
 disc(.118,.12,.038,.037,brass if t!=2 else metal,8)
 n=[6,9,5][t]
 for j in range(n):
  ang=tau*j/n
  def pt(rr,off,dx):
   return o+X*s*dx+rr*r*(cos(ang+off)*Y+sin(ang+off)*Z)
  d=[.255,.106,.244][t]
  face([pt(.235,-d,.113),pt(.593,-d*.53,.113),pt(.593,d*.73,.113),pt(.235,d,.113)],metal,s*X)
  face([pt(.245,-d,.113),pt(.593,-d*.53,.113),pt(.593,-d*.53,.099),pt(.245,-d,.099)],mid)
  if t==0:
   face([pt(.357,-.05,.114),pt(.541,-.045,.114),pt(.541,.049,.114),pt(.357,.05,.114)],mid,s*X)
 # offset inflation valve, plus a sidewall paint mark
 face([pt(.738,.22,.106),pt(.794,.22,.106),pt(.794,.54,.106),pt(.738,.54,.106)],'79747b',s*X)
 face([pt(.738,.59,.107),pt(.80,.59,.107),pt(.80,.66,.107),pt(.738,.66,.107)],brass,s*X)
def trim():
 for s in sides:
  # inner body line, door seams and rain gutter
  x=s*(W+.003)
  if t!=2:
   for z1,z2 in [(a+.03,-.24),(-.24,k-.051)]:
    dx=(z1+z2)/2
    if t==1:
     badge((x,.765,dx),z2-z1,.078,s,'203957')
     badge((x,.696,dx),z2-z1,.024,s,top)
     badge((x,.648,dx+.08),min(.76,z2-z1-.1),.011,s,metal)
    badge((x,.335,(-.404 if z1==a+.03 else .392)),.731,.026,s,tone(p,.69))
   for zz,end in [(a+.041,.691),(-.24,.257),(k-.051,.697)]:
    dz=zz-.051
    rod((x,end,dz),(x,h-.08,zz),.0057,ink,4)
   for z in [a+.322,-.10]:
    case((x,h-.115,z),.032,.055,.203,ink,.015,.005,1)
    case((x+s*.021,h-.108,z),.023,.032,.173,metal,.01,.004,1)
   if t==1:
    badge((x+.006*s,.754,.423),.782,.111,s,'ffffff',(9,373,1006,123))
    # angular roof box lettering following the slope
    for z1 in [s]:
     quad([(u*.265,1.594,-.145+z1*.176) for u in [z1,-z1]]+[(u*.265,1.72,-.145+z1*.156) for u in [-z1,z1]],sign,Z*z1,(4,509,435,86))
   z=J+.1
   rod((s*(W-.194),H+.076,z),(s*(W-.194),H+.076,K-.041),.008,'aba3a1',5)
   for n0 in range(9):
    def bonnet(u):
     z=k+.047+(L-.246-k)*u/9;return (s*(.43+.07*u/9),surface(z)[1]+.004,z)
    rod(bonnet(n0),bonnet(n0+1),.004,tone(p,.77),4)
  else:
   # two-piece van: break between cargo box and short cab
   for z in [.535,1.976]:
    rod((x,.268,z),(x,h-.087,z),.009,ink,5)
   rod((s*.829,h,.56),(s*.82,H,.56),.069,p,6)
   case((x,.897,.732),.049,.057,.213,ink)
   case((x+.025*s,.904,.732),.026,.026,.188,metal)
   badge((s*.907,1.518,-.823),2.39,.797,s,printcol,(2,9,1017,340))
   badge((s*.907,1.012,-.823),2.53,.114,s,p)
   badge((s*.907,.913,-.823),2.51,.036,s,brass)
   badge((s*.908,2.09,-.823),2.55,.048,s,p)
   for zz in [-2.091,.442]:case((s*.902,1.497,zz),.024,1.404,.031,metal,.006,.002,1)
   case((s*.559,1.461,-2.147),.038,1.312,.042,mid,.006,.002,1)
   case((s*.559,1.461,-2.172),.016,1.303,.016,metal,.005,.002,1)
   for k2 in [1.,1.904]:case((s*.789,k2,-2.15),.18,.052,.048,metal,.01,.002,1)
   case((s*.456,1.023,-2.178),.189,.053,.042,ink,.009,.003,1)
   case((s*.58,1.425,-2.183),.052,.023,.023,'88858a',.006,.002,1)
   case((s*.624,1.167,-2.168),.116,.126,.047,accent,.01,.002,1)
   for xz in [.293,.587,.815]:case((s*xz,2.256,-.815),.049,.008,2.457,top,.013,.003,2)
  # side mirror, reflected sky, cowl
  m=[.97,1.,1.02][t];mz=k-.166;my=h+(.112 if t!=2 else .213)
  rod((s*(W-.077),h+.012,mz-.016),(s*(m-.0945),my,mz),.029,ink,7)
  case((s*(m-.0975),my,mz),.192,.119 if t!=2 else .218,.115,p,.043,.023,3)
  case((s*(m-.0975),my,mz-.032),.195,.119 if t!=2 else .218,.068,gasket,.032,.015,2)
  tile(s*(m-.0975),my,mz-.067,.146,.073 if t!=2 else .161,-1,'94b2c7')
  # windshield wipers
  aa=h+.045;bb=h+.079;dh=(k-K)/(H-h)
  rod((s*.36-.244,aa,k-.045*dh+.018),(s*.36+.205,bb,k-.079*dh+.018),.011,ink,6)
  rod((s*.36+.097,h+.004,k+.031),(s*.36,aa+.017,k-.062*dh+.017),.009,gasket,5)
 if t!=2:
  # driver-side filler cap
  x=W+.004
  for zz,rr,c in [(a-.473,.071,tone(p,.51)),(a-.473,.065,p)]:
   rod((x-.008,.554,zz),(x+(.003 if rr<.07 else 0),.554,zz),rr,c,12)
 if t==0:
  # inset roof seam, antenna shoe, short glass-aerial cowling
  case((0,1.533,-1.197),.094,.014,.231,ink,.042,.005,3)
  case((0,1.446,-1.432),1.423,.053,.159,top,.064,.024,3)
  rod((-.384,.954,-1.74),(.129,1.03,-1.688),.013,ink)
  rod((.129,1.03,-1.688),(.25,.929,-1.761),.014,ink)
 if t==2:
  case((0,1.481,-2.15),.019,1.423,.023,ink,.005)
  tile(.275,1.544,-2.159,.489,.479,-1,'ffffff',(12,18,344,322))
  tile(-.269,1.548,-2.159,.509,.227,-1,'ffffff',(362,57,647,243))
  case((0,2.151,-2.158),1.766,.031,.041,p)
def lights():
 def panel(x,y,z,w,g,s,c,rad=.022,d=.026):
  shell((x,y,z),X*s,Y,[(w,g,rad,-d,None),(w,g,rad,-.006,None),(w-.011,g-.011,max(.002,rad-.005),0,None)],c,2)
 def lens(x,y,z,rr,s,c,n=18):
  rod((x,y,z-.016*s),(x,y,z),rr,c,n,rr*.967)
 for s in sides:
  # wrap bumpers, inset sill, rub strips, plate
  case((0,.329,s*(L-.124)),2*W-.047,.206,.234,p,.111,.031,4)
  case((0,.282,s*(L-.116)),2*W-.031,.07,.229,ink,.099,.013,3)
  panel(0,.326,s*(L-.003),.937,.121,s,gasket,.044)
  if t==1:case((0,.402,s*(L-.108)),2*W-.016,.034,.208,metal,.098,.009,3)
  yplate=.429 if s>0 else .537 if t!=2 else .363
  panel(0,yplate,s*(L-.001),.382,.199,s,dark,.019,.075)
  tile(0,yplate,s*L,.353,.173,s,code(['40ffff','80ffff','c0ffff'][t],200),(1,603,168,78))
  if s<0 and t!=2:
   panel(0,.676,-L+.04,.489,.036,-1,metal,.012,.04)
   if t==0:tile(0,.764,-L+.054,.217,.072,-1,'ffffff',(778,785,220,70))
  if s<0 and t==2:
   case((0,.74,-L+.061),1.755,.062,.106,metal,.032)
   panel(0,2.048,-L+.029,.554,.087,-1,gasket,.023,.045)
   panel(0,2.048,-L+.025,.489,.054,-1,stop,.016)
 if t!=2:
  y=H-.057;zz=J+(j-J)*.057/(H-h)-.025
  panel(0,y,zz,.46,.064,-1,ink,.017,.09)
  panel(0,y,zz-.002,.419,.035,-1,stop,.011)
 gh=.61 if t==0 else .638 if t==1 else .771
 panel(0,gh,L-.039,.917 if t!=2 else .786,.216 if t!=2 else .191,1,ink,.06,.052)
 for v in range(4):panel(0,gh+(v-1.5)*.041,L-.032,.806 if t!=2 else .726,.013,1,metal if t==1 or v==2 else mid,.005)
 lens(0,gh,L-.023,.077,1,metal,12);lens(0,gh,L-.021,.051,1,'235560',12)
 for s in sides:
  # directional lamps and indicators
  if t==0:
   for end in sides:
    x=s*.566;yy=.626 if end==1 else .66
    for rad,dz,c in [(.162,.048,ink),(.148,.038,metal),(.13,.032,gasket),(.119,.028,head if end==1 else tail),(.081,.023,'b5cfe1' if end==1 else stop),(.059,.019,head if end==1 else stop)]:
     lens(x,yy,end*(L-dz),rad,end,c,20)
    lens(x-.036,yy+.041,end*(L-.016),.022,end,'fffff9' if end==1 else code('ff9d82',120),9)
    panel(x,.392,end*(L-.001),.14,.044,end,accent if end==1 else red,.015)
  else:
   for end in sides:
    x=s*.595;yy=(.671 if t==1 else .789) if end>0 else (.664 if t==1 else .512)
    panel(x,yy,end*(L-.033),.449,.193,end,ink,.025,.117)
    panel(x,yy,end*(L-.028),.431,.164,end,metal,.022)
    panel(x,yy,end*(L-.024),.41,.148,end,gasket,.016)
    for d in range(2):
     panel(x+s*(d*.147-.119),yy,end*(L-.019),.138,.127,end,head if end==1 else tail if d else stop,.012)
     panel(x+s*(d*.147-.119),yy+.035,end*(L-.015),.125,.022,end,code('ffffff',80) if end==1 else code('fa746c',120 if d==0 else 100),.007)
    panel(x+.151*s,yy,end*(L-.018),.082,.133,end,accent,.009)
    if end>0:panel(s*.588,.341,L-.001,.176,.061,1,metal,.019)
  badge((s*(W+.004),.621 if t!=2 else .768,b+.419),.083,.039,s,accent)
def contact():
 global part
 part='Footprint'
 plane((0,.028,0),X*(2*W+.49),Z*(2*L+.63),'161620',Y,(0,0,1024,1024))
 for s in sides:
  # optical diffuser lobes, authored in front of the lens
  flareW=[.63,.826,.796][t];lightY=[.626,.671,.789][t]
  tile(s*(.566 if t==0 else .547),lightY,L+.012,flareW,.582 if t==0 else .446,1,'ff7c18',(0,0,1024,1024))
  plane((.567*s,.03,L+1.38),X*1.752,Z*3.486,'ffffc4',Y,(0,0,1024,1024))
 part='Body'

def inside():
 # driver's head, hands and wheel target in vehicle-local metres
 x=.37;y=[1.202,1.226,1.571][t];z=[.027,.127,1.115][t]
 cloth=['755065','343452','28535c'][t];hair=['482c32','23253a','50363d'][t]
 skin=['f4bd94','e0a37d','edb282'][t]
 for s in sides:
  case((x*s,h+.047,z-.137),.547,.425,.183,ink,.083,.048,2)
  case((x*s,h+.078,z-.098),.485,.31,.12,'5c6276',.048,.035,2)
  case((x*s,y-.064,z-.179),.319,.23,.143,mid,.054,.041,2)
  if t==1:case((x*s,y-.038,z-.177),.331,.118,.156,'bcb3a7',.046,.025,2)
  if t!=2:
   case((x*s,h+.117,-.986 if t==0 else -.86),.276,.161,.154,mid,.053,.043)
 if t!=2:case((0,h+.041,-.974 if t==0 else -.856),1.23,.139,.21,ink,.054,.034)
 case((0,h+.037,k-.286),1.369,.135,.327,coal,.051,.032)
 case((x,h+.089,k-.343),.439,.134,.21,mid,.054,.044)
 rod((0,H-.015,K+.027),(0,H-.123,K+.066),.016,ink)
 case((0,H-.113,K+.066),.228,.081,.048,gasket,.021)
 if t==1:
  case((-.48,h+.151,k-.244),.262,.125,.063,ink)
  tile(-.48,h+.153,k-.208,.224,.084,1,'f9b560',(460,510,546,84))
 # three-quarter body seen above waistline
 case((x,y-.372,z),.411,.397,.244,cloth,.079,.061,3)
 rod((x,y-.271,z),(x,y-.088,z+.014),.075,skin,9,.064)
 for s in sides:
  face([(x+s*.12,y-.176,z+.071),(x,y-.248,z+.142),(x+s*.095,y-.286,z+.15)],'f5dabc',Z)
  oval((x+.132*s,y-.011,z),.045,.09,.064,skin,7,4)
 # UV-mapped face across the front of a sculpted head
 steps=14;last=None
 for i,(dy,rx,rz,sz,uvy) in enumerate([(-.148,.046,.053,.054,239),(-.115,.096,.091,.033,211),(-.067,.123,.114,.018,186),(.009,.128,.122,.009,140),(.083,.126,.126,0,84),(.133,.096,.088,0,39),(.154,.032,.037,0,8)]):
  curr=[(x-rx*sin(l*pi/steps),y+dy,z+sz+rz*cos(l*pi/steps)) for l in range(-7,8)]
  if last:
   for m in range(14):
    # front only, hair wraps the side profile
    p0=256*t+4+248*m/14
    quad([last[m],last[m+1],curr[m+1],curr[m]],inner,A(last[m])-A([x,y,z]),(p0,764+uvy,248/14,prev-uvy))
  last=curr;prev=uvy
 oval((x,y+.023,z-.051),.295,.316,.242,hair,12,8)
 oval((x,y+.113,z-.003),.313,.132,.274,hair,12,6)
 for ss in sides:
  rod((x+.121*ss,y+.102,z+.038),(x+.132*ss,y-.022,z+.037),.034,hair,6,.009)
 for m in range(4):
  rod((x-.092+m*.057,y+.108,z+.079),(x-.069+m*.052,y+.037+(m%2)*.018,z+.131),.037,hair,6,.006)
 if t!=0:
  hat=ink if t==1 else '296663'
  oval((x,y+.135,z),.341,.153,.312,hat,12,6)
  case((x,y+.122,z+.112),.325,.034,.216,hat,.075,.013)
  tile(x,y+.153,z+.153,.08,.033,1,brass)
 else:
  oval((x,y-.061,z-.187),.18,.24,.169,hair,9,6)
 # steering column and arms
 cw=A([x,h+.148,z+.439]);vu=unit(Y+Z*.42)
 rod(cw,(x,h,k-.267),.037,ink,8)
 rod(cw-Z*.024,cw+Z*.016,.06,coal,10)
 for i in range(16):
  def rimpos(angle):return cw+.169*(X*cos(angle)+vu*sin(angle))
  rod(rimpos(i*tau/16),rimpos((i+1)*tau/16),.017,gasket,5)
 for s in sides:
  hand=cw+X*(s*.159)+vu*.059
  elbow=A([x+.226*s,y-.373,z+.211])
  rod([x+.17*s,y-.26,z],elbow,.086,cloth,8,.059)
  rod(elbow,hand,.064,cloth,8,.037)
  rod(hand,hand-.036*Z,.047,'fff0de',8)
  if s>0:rod(cw-X*.165,cw+X*.165,.022,coal)
  oval(hand,.096,.116,.089,skin if t!=1 else 'f5e9cf',8,5)


