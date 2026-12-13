from harbour import *
teal='256884';blue='152d4b';black='0a1833';ice='70e3ed'
def arcade():
 group('Gallery/Slab')
 box(0,-.27,0,13.2,.46,29,'0b203c')
 group('Gallery/Mosaic','Floor')
 for j in range(-9,9):
  for k in range(-20,20):
   x,z=j*.718,k*.718
   pts=[(x,-.002,z),(x,-.002,z+.706),(x+.706,-.002,z+.706),(x+.706,-.002,z)]
   tone=rand(.84,1.13)
   def paint(a,b):
    e=.19+.22*cos((a+b*.3)*1.34)+.34*sin(.94*b-.3*a)+.33*exp(-abs(a+b)*.7)
    return mul(mix('102042','12638a',max(0,min(1,e))),tone)
   face(pts,[paint(a,b) for a,y,b in pts])
 group('Gallery/BrassRail')
 for s in [-1,1]:
  x=6.13*s;box(x,.094,0,.46,.2,28,blue)
  for d in [0,.29,.43,1.24]:
   box(s*(5.94-d),.001,0,.039,.008,27.9,'55919a' if d<.35 else '367088',False)
  for y in [.87,.32]:
   for start,end in ([(-13.65,-1.5),(1.5,13.6)] if s>0 else [(-13.65,13.6)]):rod((x,y,start),(x,y,end),.037,'d3a75b',8)
  for j in range(-9,10):
   z=1.5*j
   if j==0 and s>0:continue
   rod((x,.13,z),(x,.94,z),.057,brass,7)
   ball((x,.96,z),.082,gold,6)
   if j<9 and not(s>0 and j==-1):
    ring(V(x,.26,z+.75),Z*.734,Y*.56,.027,'ad8f57',22,0,pi)
    for k in range(1,4):
     p=V(x,.39,z+k*.375)
     rod(p-Y*.18,p+Y*(.29 if k!=2 else .44),.014,'2e7483',5)
 for j,z in enumerate([-13.5,-9.3,-5.4,-2.4,2.4,5.5,9,13.5]):
  group('Gallery/Ribs')
  p=V(0,.26,z)
  for x in [-6.48,6.48]:
   box(x,.2,z,.48,.55,.59,teal)
  for d in [-.19,.19]:
   for r,w,c in [(6.7,.396,black),(6.665,.283,blue),(6.451,.043,teal),(6.33,.022,'b28a58')]:
    ring(p+Z*(d+np.sign(d)*(6.71-r)*.02),X*r,Y*r,w,c,56,0,pi)
  for t in np.linspace(0,pi,57)[:-1]:
   a=V(cos(t),sin(t),0);b=V(cos(t+pi/56),sin(t+pi/56),0)
   face([p+a*6.302-Z*.185,p+a*6.302+Z*.185,p+b*6.302+Z*.185,p+b*6.302-Z*.185],'183458')
   if j%2==0:
    disk(p+a*6.53-Z*.22,X*.046,Y*.046,'396486',8)
  for s in [-1,1]:
   q=V(s*5.91,2.17,z)
   group('Gallery/Sconces')
   rod(q-0.11*Y,q+.11*Y,.15,brass,10);rod(q-.23*Y,q+.23*Y,.111,'ffd77a',10,sh=False)
   for d in [-1,1]:rod(q+d*.21*Y,q+d*.266*Y,.144,navy,10)
   for dx in [-.065,.065]:rod(q-Y*.22+Z*dx-X*s*.11,q+Y*.22+Z*dx-X*s*.11,.011,'784534',5)
   group('Gallery/Halos','Light')
   glow(q-X*.17*s-Z*.08,(Z+X*.6)*.51,Y*.68,'ffae47',.38,22)
 group('Gallery/Stringers')
 for t in np.arange(1,8)*pi/8:
  q=V(6.54*cos(t),6.54*sin(t)+.26,0)
  rod(q-Z*13.61,q+Z*13.61,.08,navy,7)
 # off-axis end observatory, thick gasket and illuminated porthole
 frame(-2.54,3.13,12.8,-24)
 group('Gallery/Oculus')
 for z in [-.36,.36]:
  for i,(r,w,c) in enumerate([(4.03,.96,black),(4,.68,'133557'),(3.95,.052,teal),(3.64,.065,'9d7b52'),(3.33,.08,'1b839d'),(3.14,.053,'69ffff')]):
   ring(V(0,0,z+np.sign(z)*i*.013),X*r,Y*r,w,c,72)
 for j in range(72):
  a=j*pi/36;b=a+pi/36
  v=V(cos(a),sin(a),0);u=V(cos(b),sin(b),0)
  for r,c in [(3.089,'0b4267'),(4.029,black)]:
   face([v*r-Z*.36,v*r+Z*.36,u*r+Z*.36,u*r-Z*.36],c)
  if j%3==0:
   disk(v*3.813-Z*.44,X*.062,Y*.062,'79dee7' if j%9==0 else '4380a7',10)
 for s in [-1,1]:
  for j,(w,h,c) in enumerate([(1.4,.29,blue),(1.26,.37,teal),(1.13,.45,blue),(.93,.51,navy),(.84,.58,'214165')]):box(3.28*s,-3.13+sum([.29,.37,.45,.51,.58][:j])+h/2,0,w,h,.93,c)
  for k in [-.24,0,.24]:box(3.28*s+k,-2.22,-.488,.035,1.54,.046,teal)
 frame()
def reef():
 group('Tank/Basalt')
 for j in range(2):
  group('Tank/Silver'+str(j));drift(1.41,.4,.79,1,j*pi)
  for k in range(54):
   x=rand(-14,5);p=V(x,2.66+j+sin(x*.7)*.5+rand(-.4,.4),rand(18,21));v=X*rand(.15,.39);n=Y*.086
   face([p-v,p+n,p+v,p-n],['14588d','5ec5ce','2878a6','104578']);face([p-v*.85,p-v*1.51+n,p-v*1.51-n],'3378a3')
 group('Tank/Basalt')
 for k in range(86):
  x,z=rand(8,15)*choose([-1,1]),rand(-18,20)
  h=rand(.28,2.6)
  ball((x,-1.36,z),(rand(.55,2.5),h,rand(.8,2.1)),choose(['163c5e','194966','102c52','0a2341']),6)
 for j in range(3):
  group('Tank/Kelp'+str(j));drift(.115,.046,.096,2,j*.9)
  for k in range(33):
   s=choose([-1,1]);x=s*rand(8,11.6);z=rand(-15,17);h=rand(1.3,4.8)
   root=V(x,-1.27,z)
   for a in [-1,0,1]:
    pts=[root+V(.46*t*a+.29*sin(t*5+j),h*t*(1-abs(a)*.24),.31*cos(t*6+j)+a*t) for t in np.linspace(0,1,10)]
    for m,(p,q) in enumerate(zip(pts,pts[1:])):
     d=V(.097,0,.089)*sin((m+1)*pi/10);c=mix('0d3650','1b878a',m*.078)
     face([p-d,p+d,q+d*.74,q-d*.74],[mul(c,.53),c,c,mul(c,.67)])
 # shoals in currents outside the walking envelope
 for j in range(6):
  s=1 if j>2 else -1
  group('Tank/School'+str(j));drift(1.31,.39,2.6,1,j*.87)
  mid=V(s*rand(10,14),rand(2.04,4.53),[-8,4,12][j%3])
  for k in range(31):
   u=rand(-1,1);p=mid+V(rand(-.71,.71),rand(-.61,.61)*(1-abs(u)*.62)+sin(u*3)*.27,u*4.5)
   d=rand(.13,.41);v=Z*d*(-1 if j%2 else 1);n=Y*d*.27
   c=choose(['7dced8','478bac','2d6f94','3179a3','9dffff'])
   face([p-v,p+n,p+v,p-n],[teal,c,c,'28537b'])
   face([p-v*.79,p-v*1.47+n,p-v*1.47-n],c)
 for j in range(4):
  group('Tank/Bubbles'+str(j),'Mist')
  drift(.17,.89,.097,2,j*1.78)
  for k in range(56):
   p=V(choose([-1,1])*rand(7.5,17),rand(.4,8),rand(-12,16))
   r=rand(.012,.075)
   ring(p,(X+Z*.68)*r,Y*r,r*.25,'b7fff885',10,0,4.75)
 # ray glides between portal and western window
 p=V(-11.4,3.54,6.31)
 group('Tank/Manta','Ink',p)
 def fin(u,v):
  t=abs(u)
  return p+V(u*1.41+(v-.5)*1.82*(1-.86*t),.27*(1-v*v)-.36*t+.54*t**3+.47*u+.81*(v-.5)*(1-t),u*1.92-(v-.5)*1.73*(1-.86*t)-.96*t)
 for i in range(24):
  for j in range(6):
   u=i/12-1;v=j/6
   pts=[fin(u+a/12,v+b/6) for a,b in [(0,0),(0,1),(1,1),(1,0)]]
   face(pts,mix('092342','23637b',.23+.34*abs(u)+.28*v))
   if j==5:face([pts[1],pts[2],pts[2]+Y*.046,pts[1]+Y*.046],'76d4d3')
 path([fin(0,0)+V(-2.55*t,.1*sin(t*6),1.72*t) for t in np.linspace(0,1,14)],.024,'0b2544')
 drift(1.24,.25,-1.16,1,.96)
 vv=np.asarray(A.g['v'])[:,:3]-p
 wing=np.minimum(1,np.abs((vv[:,0]+vv[:,2])/3.1))**2
 for sign in [-1,1]:
  shape('Stroke'+str(sign),np.outer(wing,Y*.53*sign),lambda t:.5+sign*.5*sin(3*t))
def caustics():
 for k in range(3):
  group('Prism/LightPool'+str(k),'Mist');drift(.21,0,.26,2,k*1.8)
  for j in range(21):
   p=V(rand(-5.6,5.6),.008+k*.002,rand(-8,10));glow(p,X*1.45,Z*1.96,'3eebff',rand(.045,.17),14)
  for j in range(75):
   p=V(rand(-5.4,5.4),.016+k*.001,rand(-8,10));s=rand(.25,.73)
   for n in range(4):
    a=n*1.57+rand(-.4,.4);d=V(cos(a),0,sin(a));v=V(-sin(a),0,cos(a))
    face([p,p+d*s*.57+v*.019,p+d*s+v*.12,p+d*s*.43-v*.023],['49ffff63','53efff25','46c9fa00','37d7f631'])
  group('Prism/Shafts'+str(k),'Mist');drift(.36,0,.264,1,k)
  for j in range(10):
   p=V(rand(-16,-8),-.5,rand(-13,16));q=p+V(3,13,-1.7);v=(X+Z)*rand(.13,1.34)
   face([p-v,p+v,q+v*.6,q-v*.6],['31e6f800','66ecff07','48e7ff21','38d2ff08'])
def gallery():
 begin(2);sky('Deep',-39);arcade();reef();caustics()
 light('Skylight',(-4,8,3),'8fdfff',1.06);light('Cove',(3,2.9,-3),'9cbdff',1.41,7);light('Coral rim',(-2,3,3),'68e8f3',.93,6)
 finish()
if __name__=='__main__':gallery()


