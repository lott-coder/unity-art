# Ran • storm gate zero | source modelling units = 1/1000 height, +Z toward spectator
from pathlib import Path
import numpy as np, math, json, os, struct, sys
from scipy.spatial.transform import Rotation as Rot
from scipy.interpolate import PchipInterpolator
from math import sin,cos,pi,sqrt
root=Path(__file__).resolve().parents[1]
cache=Path(os.environ.get('RAN_CACHE',root/'work'));cache.mkdir(exist_ok=True)
def v(*a):return np.array(a,float)
I=np.eye(3);X,Y,Z=I
def unit(a):return a/max(1e-9,np.linalg.norm(a))
def rx(a):return Rot.from_euler('x',a,degrees=True).as_matrix()
def ry(a):return Rot.from_euler('y',a,degrees=True).as_matrix()
def rz(a):return Rot.from_euler('z',a,degrees=True).as_matrix()
def basis(up,side):
 y=unit(up);z=unit(np.cross(side,y));return np.stack([np.cross(y,z),y,z],1)
def mix(a,b,k):return a+(b-a)*k
def rgb(c):return [int(c[i:i+2],16) for i in (0,2,4)]
ink='100E20';line='242037';nav='212039';sw='343351';plum='494566';scuba='17182C';mid='555777'
ice='FCF3DF';ash='B2ADC0';cream='FFE7C9';skin='FFDEC0';flush='DE8B81';lip='732F43'
silver='F1F1FF';shair='999ABD';snow='FFFFFF'; mint='88FFF0';cyan='13E5ED';sea='008995';petrol='005069';deep='06364F';foam='ADF9FF';gold='FF9124';sun='FFCB50';rust='AE4522'
# category alpha encodes shading response in the game shader
rest={};parts={};category='Wear'
def bone(name,p=(0,0,0),r=I):
 rest[name]=(np.array(p,dtype=float),r);return name
def geo(b,verts,faces,c,kind=1,weights=None,flip=False):
 key=category
 buf=parts.setdefault(key,[[],[],[],[]]);start=len(buf[0])
 if isinstance(b,tuple):b,off,rot=b;verts=np.asarray(verts)@rot.T+off
 p,r=rest[b];buf[0].extend(np.array(verts)@r.T+p)
 buf[1].extend([tuple(start+i for i in (f[::-1] if flip else f)) for f in faces])
 buf[2].extend([rgb(k)+[int(kind*50)] for k in ([c]*len(verts) if isinstance(c,str) else c)])
 buf[3].extend(weights or [{b:1}]*len(verts))
def tr(b,off=(0,0,0),rot=I):
 if type(b)==tuple:
  b,p,r=b;return b,p+r@off,r@rot
 return b,np.array(off),rot
def tube(b,rows,c,n=16,kind=1,w=None,power=1,closed=True):
 # profiles bottom to top. fields y rx rz [z x color]
 vs=[];fs=[];cs=[];ws=[];turn=2*pi/n; first=rows[0][0]>rows[-1][0]
 for i,row in enumerate(rows):
  y,dx,dz,*tail=row; z,x,col=(tail+[0,0,c][len(tail):])
  for j in range(n):
   a=turn*j;co=cos(a);si=sin(a)
   vs.append((x+dx*np.sign(co)*abs(co)**power,y,z+dz*np.sign(si)*abs(si)**power))
   cs.append(col)
   if w:ws.append(w(y))
   k=i*n+j;l=i*n+(j+1)%n
   if i:fs.append([k-n,k,l,l-n])
 if closed:fs.extend([list(range(n)),list(range(len(vs)-1,len(vs)-n-1,-1))])
 geo(b,vs,fs,cs,kind,ws,first)
def oval(b,p,size,c,n=12,r=I,kind=1,seg=8):
 a,d,e=size
 tube(tr(b,p,r),[(d*sin(t),a*cos(t),e*cos(t)) for t in np.linspace(-1.49,1.49,seg)],c,n,kind)
def box(b,p,size,c,r=I,kind=1,f=.12):
 a,d,e=np.array(size)/2
 tube(tr(b,p,r),[(-d,a*(1-f),e*(1-f)),(-d*(1-f),a,e),(d*(1-f),a,e),(d,a*(1-f),e*(1-f))],c,8,kind,power=.19)
def plate(b,points,c,kind=4,flip=False):
 geo(b,points,[list(range(len(points)))],c,kind,flip=flip)
def strand(b,path,widths,c,side=X,thick=.55,n=8,kind=1,weights=None,sub=1):
 # sculpt a tapered, twisting ribbon around a spline
 path=np.array(path,float); widths=np.array(widths);colors=[c]*len(path) if isinstance(c,str) else c
 if sub>1:
  t=np.arange(len(path));q=np.linspace(0,len(t)-1,(len(t)-1)*sub+1)
  path=PchipInterpolator(t,path)(q);widths=PchipInterpolator(t,widths)(q)
  colors=[colors[round(x)] for x in q]
  if weights:weights=[weights[round(x)] for x in q]
 vs=[];fs=[];cs=[];ws=[]
 for i,p in enumerate(path):
  up=path[min(i+1,len(path)-1)]-path[max(0,i-1)]; frame=basis(up,side)
  for j in range(n):
   t=2*pi*j/n
   vs.append(p+widths[i]*(frame[:,0]*cos(t)+frame[:,2]*thick*sin(t)));cs.append(colors[i])
   k=i*n+j;l=i*n+(j+1)%n
   if weights:ws.append(weights[i])
   if i:fs.append((k-n,k,l,l-n))
 fs+=[list(range(n)),list(range(len(vs)-1,len(vs)-n-1,-1))]
 geo(b,vs,fs,cs,kind,ws)
def seam(b,path,c=ink,size=1.35,side=X):
 strand(b,path,[size]*len(path),c,side,.95,5,4)
def disc(b,p,rad,d,c,r=I,kind=2,n=20):
 tube(tr(b,p,r),[(-d/2,rad*.9,rad*.9),(-d*.3,rad,rad),(d*.3,rad,rad),(d/2,rad*.94,rad*.94)],c,n,kind)
def two(a,b,k):
 k=np.clip(k,0,1)
 return {a:1-k,b:k}
def skeleton():
 bone('Hips',(0,531,0));bone('Chest',(0,652,0));bone('Head',(0,875,2))
 bone('Eyes',(0,918,2));bone('Mouth',(0,890,2));bone('Plume',(0,986,-59));bone('Spray',(0,955,-178))
 for s,l in [(-1,'R'),(1,'L')]:
  bone('Thigh'+l,(s*52,531,0));bone('Leg'+l,(s*58,294,4));bone('Boot'+l,(s*60,60,0))
  a=v(s*87,814,0);u=rz(s*20)
  bone('Arm'+l,a,u);bone('Wrist'+l,a-u@Y*166,u)
  bone('Coat'+l,(s*72,615,-26));bone('Tail'+l,(s*123,425,-105))
 bone('Grip',(-202,467,46));bone('Saya',(202,467,-60));bone('Lock',(202,467,-60))
skeleton()
def face():
 global category
 category='Portrait'
 # head y=0 at chin. facial ink follows sections including the narrowing jaw
 b='Head'
 profile=[(-2,4,6,36),(2,15,16,30),(9,27,26,24),(18,37,36,15),(29,44,44,9),(39,48,49,5),(51,50,52,2),(64,51,53,2),(81,51,52,1),(97,46,46),(109,36,35),(117,20,22),(119,6,8)]
 tube(b,profile,skin,40,3,power=.83)
 def f(x,y,extra=1):
  a,d,h=[np.interp(y,[r[0] for r in profile],[r[j] if j<len(r) else 0 for r in profile]) for j in (1,2,3)]
  return v(x,y,h+d*max(.01,1-(abs(x)/a)**(2/.83))**(.83/2)+extra)
 for s in [-1,1]:
  oval(b,(48*s,35,-2),(10,17,9),skin,12,rz(-17*s),3)
  oval(b,(53*s,35,2),(5,11,6),flush,10,rz(-17*s),3)
  disc(b,(s*54,26,8),4,6,sun,rx(90))
  strand(b,[(s*54,24,7),(s*55,17,7),(s*54,10,7)],[1,3,1],cyan)
  def patch(coords,c,delta=1.4,bb='Eyes'):
   # strip in face space
   pts=[];fs=[]
   for i,(x,ya,yb) in enumerate(coords):
    for y in (ya,yb):
     p=f(x*s,y,delta)
     if bb=='Eyes':p-=43*Y
     pts.append(p)
    if i:fs.append((i*2-2,i*2,i*2+1,i*2-1))
   geo(bb,pts,fs,c,4,flip=s<0)
  patch([(7,40,42),(14,36,47),(25,34,51),(34,37,51),(40,47,48)],flush,.85)
  patch([(8,42,43),(14,38,46),(23,36.5,49),(30,37,50),(36,40,49),(39,46,47)],snow,1.6)
  def iris(x,y,dx,dy,c,z):
   patch([(x+dx*sin(t),y-dy*cos(t),y+dy*cos(t)) for t in np.linspace(-1.5,1.5,13)],c,z)
  iris(24,44,8.1,8,ink,2.2);iris(24,44,6.6,7,petrol,2.7);iris(24.4,41,5.5,4,cyan,3.1);iris(24,45,3.1,5.3,ink,3.5);iris(27,46.5,2.25,1.85,snow,4.3);iris(21,39.3,1.6,1.1,snow,4.1)
  patch([(7,41,42),(14,45,49),(22,48,53),(31,48,55),(37,45,54),(44,53,54)],ink,4.65)
  patch([(32,41,44),(38,42,51),(42,49,50)],ink,4.5)
  patch([(15,37.5,38),(23,35.8,36.9),(32,37,38.7),(36,39,41)],lip,3.4)
  patch([(8,54,55),(15,55,59),(30,62,66),(38,63,66),(44,62,63)],line,2,'Head')
  patch([(10,51,52),(18,53,54.3),(28,57,58)],flush,1,'Head')
  for i in range(3):
   q=26+3.3*i;patch([(q,29,30),(q+2,32,32.5)],flush,1.7,'Head')
 # nose, cupid's bow
 strand(b,[f(0,44,-2),f(0,33,-1),f(0,27,3),f(0,24,0)],[2,3.5,4,1],[skin,skin,skin,flush],X,1.28,8,3)
 seam(b,[f(-2,25,4),f(0,24,3.6),f(2,25,3.7)],lip,.62,Y)
 for coords,c in [([(-10,13,12),(-4,14,12.9),(1,14,12.6),(5,13,12),(10,13,12)],lip),([(-5,10,9),(1,8,7),(6,10,9)],flush)]:
  ps=[f(x,y,2)-15*Y for x,y,j in coords]+[f(x,j,2)-15*Y for x,y,j in coords[::-1]]
  plate('Mouth',ps,c,4,True)
def hair():
 global category
 category='Whitecap';b='Head'
 tube(b,[(19,26,16,-33),(24,44,32,-28),(52,57,48,-17),(76,59,60,-5),(93,55,56,-9),(108,45,44,-12),(119,32,29,-10),(124,16,15,-10),(125,4,4,-10)],shair,24)
 for s in [-1,1]:
  for i in range(7):
   t=i/6;a=.94+1.83*t
   D=v(s*sin(a),0,cos(a));T=v(cos(a),.06,-s*sin(a))
   path=[(0,117,-13),D*38+Y*112-Z*8,D*56+Y*90-Z*7,D*61+Y*(63+t*21)-Z*7,D*60+Y*(42+t*11)-Z*9,D*(78 if i<2 else 57)+Y*(40+(i%3)*7)-Z*16]
   strand(b,path,[5,12,14,15,12,.42],silver if i%3!=2 else 'CACBE3',T,.49,8,1,sub=2)
  strand(b,[(s*43,81,27),(s*53,60,22),(s*48,39,27),(s*43,20,33),(s*44,1,44),(s*53,-12,46)],[9,11,8,6,4,.3],silver,X,.6,8,1,sub=2)
 for path,widths,col in [
 ([(3,111,34),(-17,104,49),(-30,83,53),(-43,62,48),(-59,48,36),(-78,55,16)],[6,17,20,17,9,.3],silver),
 ([(12,94,54),(1,112,48),(-14,97,59),(-19,75,62),(-30,59,59),(-45,52,48)],[3,10,13,11,6,.2],'FEFEFF'),
 ([(18,86,54),(29,107,42),(39,96,41),(48,75,39),(61,59,29),(76,63,21)],[3,8,12,11,6,.3],silver),
 ([(9,93,51),(8,77,62),(2,61,62),(-6,48,60),(-15,36,55)],[10,10,7,4,.2],silver),
 ([(10,92,53),(23,100,54),(31,85,53),(32,66,52),(40,54,42)],[1,6,6,5,.1],silver)]:
  strand(b,path,widths,col,X,.56,8,1,sub=2)
 for i in range(2):
  p=(-40-5*i,87-10*i,57-i*3)
  box(b,p,(26,8,8),ink,ry(-25)@rz(-14),4);box(b,np.array(p)+Z*2,(24,5,9),gold,ry(-25)@rz(-14),2)
 # turbine hair clasp, negative space between locks
 p=(0,111,-58)
 for i,(rad,d,c) in enumerate([(39,32,ink),(36,37,nav),(30,39,gold),(16,42,rust),(9,46,sun)]):
  disc(b,p,rad,d,c,rz(90),2,32)
 for s in [-1,1]:
  for a in range(0,360,40):
   box(b,np.array(p)+s*20*X+rx(a)@Y*23,(3,15,4),ink,rx(a+14))
 # windward plume in two deforming lengths
 for i,(off,height,length,down,w) in enumerate([(-6,34,253,102,20),(-22,16,218,163,30),(11,20,239,207,26),(24,25,192,154,21),(-7,-6,165,140,20),(8,47,202,92,13),(-15,49,153,65,9)]):
  path=[(0,0,0),(off,height*.69,-44),(off*1.38,height,-92),(off*1.7,height-24,-length*.67),(off*1.4,-down*.49,-length*.86),(off*1.18,-down*.81,-length+11),(off*1.2,-down,-length+6-i*4)]
  cols=[silver,silver,silver,silver if i%3 else shair,foam if i!=5 else silver,cyan if i!=5 else silver,sea if i!=5 else silver]
  strand('Plume',path,[8,w*.65,w,w*.88,w*.63,w*.39,.25],cols,v(1,.14,0),1.04,10,1,[two('Plume','Spray',k) for k in (0,0,.2,.69,1,1,1)],2)

def jacket():
 global category
 category='StormJacket'
 b='Chest'
 tube(b,[(-82,75,54),(-38,64,48),(-10,56,45),(23,58,47),(54,67,54,3),(79,78,63,9),(94,79,66,9),(120,78,59,3),(147,85,47),(162,81,37),(174,45,32),(185,31,26)],nav,24,w=lambda y:two('Hips',b,(y+65)/110))
 tube(b,[(154,31,30),(184,27,25),(229,26,24)],skin,16,3)
 # cropped jacket is cut open along the front
 for s in [-1,1]:
  path=[]
  for i,(h,r,d,gap) in enumerate([(62,86,62,.91),(78,89,77,.91),(108,89,74,.79),(138,91,60,.63),(159,94,45,.46),(171,75,38,.44),(181,41,30,.38)]):
   pts=[v(s*r*sin(t),h,d*cos(t)-3) for t in np.linspace(gap,pi+.02,15)]
   path.append(pts)
  for i in range(len(path)-1):
   for j in range(14):
    pts=[path[i][j],path[i][j+1],path[i+1][j+1],path[i+1][j]]
    plate(b,pts,ice if i else cream,1,s<0)
  for size,col,z in [(4,ink,0),(2.2,silver,3)]:
   seam(b,[p[0]+z*Z for p in path],col,size)
  seam(b,path[0],line,2,Y)
  seam(b,[p[1] for p in path],ash,1)
  seam(b,[p[2] for p in path[3:]],ink,1)
  seam(b,[path[1][j] for j in range(2,14)],ash,1,Y)
  plate(b,[path[2][1],path[1][3],path[1][5]],ash,1)
 tube(b,[(165,43,33),(171,57,40),(183,67,49),(204,72,61,3),(210,74,63,3),(213,68,58,3),(211,57,49)],sea,16,power=.78,closed=False)
 tube(b,[(208,74,63,3),(211,75,64,3),(213,74,63,3),(211,64,54)],deep,16,closed=False)
 for s in [-1,1]:
  for u in [184,204]:disc(b,(s*40,u,51+(u-184)*.38),4,4,sun,ry(30*s)@rx(90),2,10)
  seam(b,[(s*28,173,36),(s*53,194,45),(s*66,203,36)],petrol,2)
 tube('Hips',[(-39,78,53),(-16,92,63),(18,94,65),(50,88,62),(79,79,55),(93,70,51)],sw,20)
 tube('Hips',[(62,84,60),(66,88,64),(99,79,57),(101,76,56)],ink,20)
 tube('Hips',[(67,89,65),(71,90,66),(96,82,60),(98,79,58)],gold,24,2)
 for a in range(35,351,36):
  r=ry(a);p=v(sin(a*pi/180)*87,82,cos(a*pi/180)*64)
  box('Hips',p,(14,36,10),rust,r)
  box('Hips',p+r@Z*5,(10,32,8),gold,r)
 for k,(w,h,c) in enumerate([(46,38,ink),(41,33,silver),(30,23,line),(16,9,sun)]):
  box('Hips',(0,82,65+k*3),(w,h,9),c,kind=2)
def legs():
 global category
 category='Breakwater'
 for s,l in [(-1,'R'),(1,'L')]:
  b='Thigh'+l;k='Leg'+l;foot='Boot'+l
  tube(b,[(46,32,44),(12,49,60),(-22,51,62),(-55,48,58),(-101,44,51),(-146,38,44),(-189,31,36),(-213,30,35),(-235,30,34,3),(-251,30,33),(-271,31,34,-2),(-292,34,38,-5),(-316,32,36,-6),(-353,26,30,-5),(-414,21,23),(-465,21,23)],'282641',16,w=lambda y:two(b,k,(-y-207)/60) if y<0 else two(b,'Hips',y/65))
  tube(b,[(16,49,61),(-20,56,65),(-50,53,64),(-57,51,61)],sw,16)
  tube(b,[(-46,54,65),(-53,54,65),(-56,52,63)],line,16)
  plate(b,[(s*43,-64,23),(s*40,-100,26),(s*32,-142,28),(s*32,-86,39)],plum,1)
  tube(k,[(-57,35,39,-6),(-78,39,46,-4),(-99,37,44,-3),(-155,29,34),(-198,26,28)],ash,12,power=.8)
  tube(k,[(-72,39,43,-5),(-84,40,48,-3),(-102,36,43,-3),(-159,27,34),(-183,26,32)],ice,12,power=.8)
  for col,w,z in [(line,16,0),(cyan,11,2)]:
   strand(k,[(0,-85,44+z),(0,-103,41+z),(0,-148,36+z),(0,-189,32+z)],[w,w*.83,w*.62,w*.5],col,X,.34,6,2)
  box(k,(0,-68,36),(45,52,18),ice,rx(-11))
  box(k,(0,-94,46),(19,11,9),petrol,kind=2)
  tube(k,[(-163,28,33),(-174,32,38),(-194,30,36),(-200,24,32)],cream,10)
  tube(foot,[(-45,40,72,28),(-34,41,72,28),(-16,38,69,25),(-8,35,60,20),(2,34,49,10),(16,32,36),(40,29,32)],nav,16,power=.68)
  tube(foot,[(-60,40,74,28),(-54,41,75,28),(-40,42,74,28),(-37,40,73,28)],gold,16,2,power=.64)
  tube(foot,[(-43,42,75,28),(-38,42,75,28),(-34,40,74,28)],ink,16,power=.64)
  for j in range(4):box(foot,(0,-56,73-j*29),(82,7,6),ink)
  for j in range(3):box(foot,(0,22-15*j,29+15*j),(67,13,19),sw,rx(-30)@rz((-1)**j*8))
  for u in [-1,1]:disc(foot,(u*33,3,-3),12,6,petrol,rz(90),2,12);disc(foot,(u*37,3,-3),7,5,sun,rz(90),2,10)
def sleeves():
 global category
 category='Typhoon'
 for s,l in [(-1,'R'),(1,'L')]:
  b='Arm'+l;w='Wrist'+l
  tube(b,[(29,12,16),(23,32,32),(8,43,45),(-19,44,46),(-55,42,45),(-83,45,48),(-113,54,57),(-140,62,59),(-158,54,52),(-172,40,39),(-175,30,29)],ice,16)
  tube(b,[(-40,44,47),(-48,44,47),(-72,45,48),(-77,46,49)],sea,16)
  tube(b,[(-75,46,49),(-78,46,49)],petrol,16)
  # folded shadow wedges and two stitched sleeve bars
  for a in range(0,360,60):
   t=tr(b,rot=ry(a))
   plate(t,[(-25,-141,55),(8,-110,55),(21,-95,47),(-3,-124,60)],ash,1)
   plate(t,[(-19,-145,57),(16,-157,52),(-15,-164,50)],ash,1)
  for i in range(2):box(b,(s*44,-58,-4+i*11),(4,21,6),ice,rx(18))
  oval(w,(0,1,0),(34,33,32),ice)
  tube(w,[(8,28,27),(-17,26,26),(-68,20,20),(-130,16,17),(-165,15,16)],skin,12,3)
  tube(w,[(5,36,36),(-21,33,33),(-30,31,30),(-33,29,28)],nav,14)
  tube(w,[(-88,22,21),(-100,24,23),(-136,21,20),(-171,20,21),(-188,15,15)],line,12)
  tube(w,[(-91,25,23),(-101,25,24),(-112,23,22)],sw,12)
  disc(w,(23*s,-102,0),10,6,sun,rz(90),2,10)
def coat():
 global category
 category='GaleTails'
 for s,l in [(-1,'R'),(1,'L')]:
  b='Coat'+l;t='Tail'+l
  def loc(u,q):
   return v(s*(4+92*sin(u*1.94)+q*(19+34*u)),-u*412+60*q*u,-18-u*217+q*(26+58*sin(u*pi*.82))+15*sin(u*pi*2)+q*q*9)
  for j in range(6):
   qs=np.array([j,j+1])/3-1
   for i,(a,e) in enumerate(zip([0,.09,.21,.34,.5,.62,.69,.726,.757,.79,.9],[.09,.21,.34,.5,.62,.69,.726,.757,.79,.9,1])):
    pts=[];ws=[]
    for xx,q in [(a,qs[0]),(a,qs[1]),(e,qs[1]),(e,qs[0])]:
     u=xx+q*(.071*xx if xx<.85 else .16*(xx-.4))
     pts.append(loc(u,q));ws.append(two(b,t,(u-.3)/.24))
    geo(b,pts,[[0,1,2,3]],ice if i in [6,8] else [deep,petrol,sea,sea,'00A8AF',sea][j],1,ws,s<0)
def build():
 face();hair();jacket();legs();sleeves();coat()

def packed():
 pts=[];fs=[];cs=[];what=[];ws=[]
 names=list(rest.keys())
 for title,(vs,f,c,w) in parts.items():
  for face in f:
   for i in range(1,len(face)-1):fs.append((len(pts)+face[0],len(pts)+face[i],len(pts)+face[i+1]))
  pts.extend(vs);cs.extend(c)
  what.extend([title]*len(vs));ws.extend(w)
 ids=np.zeros((len(pts),4),np.int32);weights=np.zeros_like(ids,dtype='f')
 for i,row in enumerate(ws):
  for j,(name,wt) in enumerate(row.items()):ids[i,j]=names.index(name);weights[i,j]=wt
 pts=np.array(pts);fs=np.array(fs,'i')
 a,b,c=pts[fs].transpose(1,0,2);vn=np.cross(b-a,c-a);good=np.linalg.norm(vn,axis=-1)>1e-6
 fs=fs[good];vn=vn[good];norm=np.zeros_like(pts)
 for col in fs.T:np.add.at(norm,col,vn/np.maximum(.00001,np.linalg.norm(vn,axis=1))[:,None])
 norm/=np.maximum(.0001,np.linalg.norm(norm,axis=1))[:,None]
 return pts,norm,np.array(cs,np.uint8),ids,weights,fs,np.array(what)
def matrices(pose):
 out=[]
 for k,(p,r) in rest.items():
  v0,r0=pose.get(k,(p,r))[:2];s=pose.get(k,(p,r))[2:]
  R=r0@(np.diag(s[0]) if s else I)@r.T
  out.append(np.column_stack((R,v0-R@p)))
 return np.array(out)
class Viewer:
 def __init__(self,data):
  import moderngl as gl
  self.gl=g=gl.create_standalone_context()
  self.prog=pr=g.program(vertex_shader='''#version 330
 uniform mat4 pose[80]; uniform mat3 view; uniform vec4 window;uniform float edge;
 in vec3 pos; in vec3 normal;in vec4 color; in vec4 weight;in vec4 id;
 out vec3 N;out vec4 C;
 void main(){mat4 m=pose[int(id.x)]*weight.x+pose[int(id.y)]*weight.y+pose[int(id.z)]*weight.z+pose[int(id.w)]*weight.w;
 vec3 p=view*(m*vec4(pos,1)).xyz; N=normalize(view*mat3(m)*normal);C=color;
 float k=color.w>3.5?0.0:1.0;
 p+=N*k*edge;p.z-=edge*0.55;
 gl_Position=vec4((p.xy-window.xy)/window.zw*2,-p.z/4000,1);
 }''',fragment_shader='''#version 330
 in vec3 N;in vec4 C;out vec4 result;uniform float edge;
 void main(){vec3 n=normalize(N);float a=C.w;
 if(edge>0){ if(a>3.5)discard;result=vec4(.055,.04,.10,1);return;}
 float t=dot(n,normalize(vec3(0.52,0.82,0.46)));
 vec3 c=C.rgb;
 vec3 sh=mix(c*vec3(.48,.50,.68),vec3(.23,.15,.30),.16);
 vec3 f=t<-.33?sh*.69:t<.16?sh:c;
 if (a>1.5&&a<2.5&&t>.80) f=mix(c,vec3(1.,1.,.88),.42);
 if (a>2.5) f=a>3.5 || t>-.19?c:c*vec3(.87,.66,.71);
 if(a<2.5&&n.z<.22&&n.y>-.25&&n.x<-.17)f=mix(f,vec3(.37,.82,1),.31);
 result=vec4(f,1);
 }''')
  p,n,c,ids,w,fs,_=data
  buf=g.buffer(np.column_stack([p,n,c/[255,255,255,50],w,ids]).astype('f').tobytes())
  self.va=g.vertex_array(pr,[(buf,'3f 3f 4f 4f 4f','pos','normal','color','weight','id')],g.buffer(fs.tobytes()))
  self.fb=None
 def draw(self,pose={},view=I,window=(0,530,950,1130),width=850,bg=(.74,.78,.82),edge=1.85):
  from PIL import Image
  g=self.gl;pr=self.prog
  m=np.tile(np.eye(4),(80,1,1));m[:len(rest),:3]=matrices(pose)
  pr['pose'].write(m.transpose(0,2,1).copy().astype('f'));pr['view'].write(view.T.copy().astype('f'));pr['window'].value=window
  h=round(width*window[3]/window[2]);size=(width*2,h*2)
  if self.fb is None or self.fb.size!=size:
   if self.fb:self.fb.release()
   self.fb=g.simple_framebuffer(size)
  fb=self.fb;fb.use();fb.clear(*bg)
  g.enable_only(2|4);g.cull_face='front';pr['edge'].value=edge;self.va.render()
  g.disable(4);pr['edge'].value=0;self.va.render()
  img=Image.frombytes('RGB',size,fb.read()).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
  return img.resize((width,h),Image.Resampling.LANCZOS)
def sheet(imgs,n,dest=None):
 from PIL import Image
 x,y=imgs[0].size;im=Image.new('RGB',(x*n,y*((len(imgs)+n-1)//n)),'#BFC7CF')
 for i,a in enumerate(imgs):im.paste(a,(x*(i%n),y*(i//n)))
 if dest:im.save(root/'预览'/dest)
 return im
def modeltest():
 build()
 data=packed();print(len(data[0]),len(data[5]))
 q=Viewer(data)
 sheet([q.draw(view=ry(a),window=(0,518,690,1110),width=408) for a in [0,48,90,180]],4,'volume.png')
 sheet([q.draw(view=ry(a),window=(0,918,226,201),width=400,edge=.91) for a in [0,48,77]],3,'face.png')


def equipment():
 global category
 category='NoZero'
 b='Grip'
 h=tr(b,rot=rz(-90))
 tube(h,[(-151,10,11),(-145,13,12),(-124,11,10),(28,11,10),(48,13,12)],nav,12)
 for x in range(-132,26,15):
  for s in [-1,1]:
   box(b,(x,0,9*s),(7,22,4),plum,rz(29),1)
   box(b,(x-5,0,9*s),(6,22,4),ink,rz(-29),1)
 for x,r,d,c in [(-148,15,8,sun),(-136,13,5,sea),(33,15,12,gold),(43,39,8,ink),(48,37,5,silver),(51,30,4,petrol),(55,22,8,gold)]:
  disc(b,(x,0,0),r,d,c,rz(-90),2,12)
 for s in [-1,1]:
  box(b,(48,s*35,0),(11,16,24),line,kind=2)
  box(b,(50,s*36,0),(10,7,26),gold,kind=2)
 # one continuous honed edge 1020.4 mm, wrapped thickness & a sharply raised kissaki
 pts=[];colors=[];fs=[]
 rings=[(0,1),(18,1),(140,1),(333,.98),(567,.94),(798,.9),(923,.85),(977,.74),(1004,.42),(1020,.012)]
 for i,(d,q) in enumerate(rings):
  for j,(dy,z,col) in enumerate([(13,0,ink),(12,4,nav),(9,4,'204569'),(7,4.8,cyan),(3,5.4,foam),(2,6,petrol),(-5,4,'459EBA'),(-6,4,silver),(-13,0,snow),(-6,-4,silver),(-5,-4,'459EBA'),(2,-6,petrol),(3,-5.4,foam),(7,-4.8,cyan),(9,-4,'204569'),(12,-4,nav)]):
   pts.append((d+55,dy*q+12*(d/1020)**2+10*max(0,.85-q),z*q));colors.append(col)
   if i:
    k=i*16+j;l=i*16+(j+1)%16;fs.append((k-16,l-16,l,k))
 geo(b,pts,fs,colors,4)
 for s in [-1,1]:
  for x in (84,93,102,218,565):
   box(b,(x,3+12*((x-55)/1020)**2,5.7*s),(3,17,.7),snow,rz(-32),4)
 category='Floodgate'
 b='Saya'
 # three-sided guide. Front shutter and quick release at mouth rotate independently about lower rail
 def rail(b,ym,zm,dh,dw,c,kind=1):
  rows=[]
  for x in [-1038,-1018,-929,-768,-553,-325,-139,-35,0]:
   a=12*(x/1020)**2;rows.append((x,dh,dw,zm,-a-ym))
  tube(tr(b,rot=rz(-90)),rows,c,10,kind,power=.26)
 rail(b,0,-13,20,5,scuba);rail(b,-18,0,4,17,nav);rail(b,18,0,4,17,sw)
 rail(b,0,-8,14,2,deep);rail(b,0,-5,2,1,sea,4)
 # The shutter pivots at y=-22. It never changes length.
 rail('Lock',0,14,19,4,nav);rail('Lock',11,18,2.3,1,sea,4)
 for x in [-1030,-1009,-968,-918,-235,-117,-82,-12]:
  col=sun if x in (-1009,-918,-82,-12) else plum
  d=12*(x/1020)**2
  for s in [-1,1]:box(b,(x,d+20*s,0),(13,8,37),col,kind=2)
  box('Lock',(x,d,18),(13,44,6),col,kind=2)
  box(b,(x,d,-16),(12,44,6),col,kind=2)
 for j in range(3):box('Lock',(-179+j*18,0,19),(7,29,3),ice,rz(-28))
 box('Lock',(-17,0,22),(29,35,9),rust,kind=2)
 disc('Lock',(-16,0,29),14,8,gold,rx(90),2,8)
 disc('Lock',(-16,0,34),8,4,sun,rx(90),4,8)
 # gloved palm, articulated curling knuckles, thumb saddle. wrist sockets sit 24 mm above each grip
 for l in ['R','L']:
  category='Gloves'
  b=bone('Hand'+l,*rest['Grip' if l=='R' else 'Saya'])
  a=1 if l=='R' else -1
  radius=11 if a==1 else 20
  oval(b,(0,radius+6,1),(30,15,20),nav,12,seg=7)
  oval(b,(-8,radius+12,0),(22,16,20),line,12,seg=6)
  for i in range(4):
   x=19-i*12
   path=[(x,radius+8,6*a),(x+2,radius+3,(radius+4)*a),(x+1,-3,(radius+6)*a),(x-1,-radius-3,(radius+1)*a),(x-3,-radius-3,(-6+i)*a)]
   strand(b,path,[6.8,7.6,7,6.5,4.3],['3A3854',plum,nav,scuba,nav],X,1.12,8,1,sub=2)
   oval(b,(x,radius+6,(radius+6)*a),(4.9,4,4.6),ash if i<2 else mid,8,seg=4)
  strand(b,[(-12,radius+13,-6*a),(11,radius+10,-(radius+2)*a),(23,2,-(radius+6)*a),(23,-radius+1,-(radius+2)*a),(17,-radius-6,0)],[12,11,9.2,8.6,5],sw,X,1.1,9)
  box(b,(0,radius+21,4*a),(24,4,20),petrol,kind=2)
  box(b,(0,radius+24,4*a),(12,3,13),gold,rz(-5),2)
def detail():
 global category
 category='Pen'
 # Ink under the swept fringe, temple clips, turbine and sleeves
 for s in [-1,1]:
  for i in range(3):
   path=[(s*(15+i*5),119,-12),(s*(37+6*i),103,-29+i*12),(s*(48+5*i),76,-20+i*12),(s*(54+4*i),64,-26+i*12)]
   strand('Head',path,[.2,1.6,.8,.1],shair,X,1,5,4)
  for i in range(3):
   path=[(s*55,75,26),(s*(58+4*i),61-4*i,21-i*10),(s*(63+5*i),53-4*i,12-i*10),(s*(82-i*2),54-6*i,4-i*10)]
   strand('Head',path,[4,8,5,.2],silver,Y,.65,7)
  strand('Head',[(s*42,52,37),(s*46,34,38),(s*44,11,39),(s*50,-9,42),(s*58,-18,41)],[6,7,5,3,.3],silver,sub=2)
  for i in range(2):
   a=tr('Arm'+('R' if s==-1 else 'L'),rot=ry(s*(35+75*i)))
   strand(a,[(-27,-132,51),(-14,-125,57),(9,-112,54),(16,-95,46)],[.2,2.2,4,.25],line,Y,.5,5,4)
   strand(a,[(-19,-14,41),(-23,9,40),(-7,25,31),(8,28,21)],[.2,.95,1.2,.1],line,Y,.85,5,4)
 # coast guard insignia on back
 for r,d,c in [(32,-63,deep),(29,-65,sea),(23,-67,ice),(16,-69,sea),(9,-71,ice)]:disc('Chest',(0,112,d),r,4,c,rx(90),4,24)
 for i in [-1,1]: box('Chest',(i*25,105,-74),(7,42,5),sea,rz(-28),4)
 for j in range(3):
  strand('Plume',[(0,8,-30),(-17,36,-76),(-39-j*5,21+j*4,-126),(-37-j*7,-11+j*6,-180),(-27-j*6,-95+j*17,-249-j*8)],[3,11-j*2,14-j*2,8-j,.2],silver if j else shair,Y,.38,8,1,[two('Plume','Spray',k) for k in [0,0,.35,.9,1]],2)
def allmeshes():
 build();equipment();detail()
if __name__=='__main__':modeltest()

