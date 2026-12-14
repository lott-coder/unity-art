from snow import *
drifts();horizon()
for j in range(3):
 nm=K+'/Hoar'+str(j+1)
 thaws.remove(nm)
for j in range(4):
 nm=node(B+'/SpringWind'+str(j),(0,0,.63))
 for i in range(14):
  a=i*.76;p=V(cos(a)*(1+j*.39),R(.9,5.9),sin(a)*(1+j*.36)+.63)
  petals(p,unit(V(R(-1,1),R(-1,1),R(-1,1))),R(.052,.109),Petal if i%2 else Pink)
seed=node(B+'/Harvest',(0,1.47,-.39))
for i in range(28):
 a=i*2.4;p=V(.283*cos(a),1.47+R(-.27,.29),.283*sin(a)-.39);egg(p,.035 if i<21 else .072,Glow,8)
node('Cues')
for nm,p in [('Iris',(12,-5.93,32)),('Lift',(38,5,46)),('Valleys',(0,21,18)),('Trail',(57,7,45)),('Rest',(27,6,52)),('Title',(44,5,44))]:
 node('Cues/'+nm,p)
def pos(n):return V(nodes[n]['pos'])-(V(nodes[n.rsplit('/',1)[0]]['pos']) if '/' in n else V(0,0,0))
def take(clip):
 sleep=clip=='Slumber';idle=sleep or clip=='SpringIdle';travel=clip=='EndingTravel';T=6 if idle else 18
 def f(n,k,*keys):
  def fix(t,v):
   if k=='S':v=V(1,1,1)*v
   if k=='F':v=[v]
   if k=='P':v=pos(n)+V(v)
   return (t,v)
  anim(clip,n,k,[fix(t,v) for t,v in keys],idle)
 def scale(n,r):f(n,'S',(0,r),(T,r))
 for n in thaws:
  if idle:scale(n,1 if sleep else 0)
  else:f(n,'S',(0,1),(4.9,1),(7.35,0),(18,0))
 for i in range(1,4):
  n=F+'/Valley'+str(i)+'/Spring'
  if idle:scale(n,0 if sleep else 1)
  else:f(n,'S',(0,0),(6.51+i*.71,0),(7.8+i*.71,1),(18,1))
 if idle:scale(F+'/Meadow',0 if sleep else 1)
 else:f(F+'/Meadow','S',(0,0),(7.31,0),(10.22,1),(18,1))
 if idle:scale(seed,0)
 else:
  f(seed,'S',(0,0),(.26,1.31),(.9,1.05),(1.59,0),(T,0))
  f(seed,'P',(0,V(.31,-.36,-1.41)),(.63,Y*.43-Z*.21),(1.49,Y*2.7+Z*1.4),(T,Y*2.7))
 for j in range(4):
  nm=B+'/SpringWind'+str(j)
  if idle:scale(nm,0 if sleep else 1)
  else:f(nm,'S',(0,0),(1.33+j*.23,0),(2.82+j*.23,1),(T,1))
  f(nm,'R',*[(k,V(14*sin(k*pi/3),k*(j+1)*30,6*sin(k*pi/3))) for k in range(T+1)])
  nm=D+'/Tea/Embers/Curl'+str(j)
  f(nm,'P',*[(k*.25,V(.089*sin(k*pi/4-j),.052*sin(k*pi/2+j),.052*cos(k*pi/4+j))) for k in range(T*4+1)])
  f(nm,'S',*[(k*.25,.88+.248*cos(k*pi/4-j)) for k in range(T*4+1)])
 for j in range(2):
  n=D+'/Kites/Soar'+str(j)
  f(n,'R',*[(k*.5,V(0,8*sin(k*pi/3+j),6*sin(k*pi/6+j))) for k in range(T*2+1)])
  f(n,'P',*[(k*.5,V(.38*sin(k*pi/6+j),.273*sin(k*pi/3+j),.24*cos(k*pi/6+j))) for k in range(T*2+1)])
 f(D+'/Stars/Asterism','R',*[(k,V(0,60*k,0)) for k in range(T+1)])
 f(D+'/Stars/Asterism','S',*[(k*.5,.81+.22*cos(k*pi/3)) for k in range(T*2+1)])
 f(F+'/Drifts','P',*[(k,V(3*sin(k*pi/3),.44*sin(k*pi/3),0)) for k in range(T+1)])
 def lift(t):
  if idle:return 0
  return np.interp(t,[0,4.2,4.67,5,5.6,6.2,6.91,7.35,7.83,8.51,10,18],[0,0,-.17,.14,1.65,4.04,5.75,5.51,5.62,5.6,5.6,5.6])
 def move(t):return min(12,max(0,t-10.33)*1.76) if travel else 0
 frames=np.linspace(0,T,int(30*T)+1)
 f(A,'P',*[(t,Z*move(t)) for t in frames[::1]])
 f(B,'P',*[(t,Y*(lift(t)+(.104*sin((t-10.5)*pi*1.2) if travel and 10.5<t<17.11 else 0))) for t in frames])
 f(F,'P',(0,Y*(-5.6 if idle and not sleep else 0)),(T,Y*(-5.6 if idle and not sleep else 0)))
 f(B+'/Belly','S',*[(k*.5,V(1+.023*sin(k*pi/6),1+.033*sin(k*pi/6)-.053*(0 if sleep else 1 if idle else lift(k/2)/5.6),1)) for k in range(T*2+1)])
 for j,(leg,up,p,q) in enumerate(legs):
  if idle:
   f(leg,'F',(0,0 if sleep else 100),(T,0 if sleep else 100))
   f(leg,'P',(0,Y*(0 if sleep else -5.6)),(T,Y*(0 if sleep else -5.6)))
   f(up,'R',(0,V(0,0,0)),(T,V(0,0,0)));continue
  stride=[];bend=[];shoulder=[]
  for t in frames:
   z,y=0,0
   if travel:
    for k in range(3):
     st=10.03+[.52,0,2.08,1.54][j]+k*3.09
     if st>17.2:continue
     end=min(st+.92,17.86);g=min(1,max(0,(t-st)/(end-st)))
     z+=(12-z if st+3.09>17.2 else move(end+1.1)-z)*g*g*(3-2*g)
     y+=1.325*sin(pi*g)**2
   stride.append((t,Y*y+Z*(z-move(t))))
   bend.append((t,max(0,min(100,(lift(t)-y)*100/5.6))))
   shoulder.append((t,V((13 if j%2 else -16)*sin(pi*max(0,min(1,(t-4.41-.21*(j%2))/2.77)))-(z-move(t))*6,0,0)))
  f(leg,'P',*stride);f(leg,'F',*bend);f(up,'R',*shoulder)
 for j,(n,p,w) in enumerate(snow):
  start=3.33+(j%6)*.116
  if idle:scale(n,1 if sleep else 0);f(n,'P',(0,w*0),(T,w*0))
  else:
   f(n,'P',(0,w*0),(start,w*0),(start+.45,w*2.65+Y*1.58),(start+.91,w*5.25-Y*.27),(start+1.82,w*8.51-Y*12),(T,w*9-Y*13))
   f(n,'S',(0,1),(start+.34,1),(start+1.83,0),(T,0))
 for j,s in enumerate(['R','L']):
  n=H+'/Orb'+s+'/Lids'
  if sleep:f(n,'F',(0,0),(T,0))
  elif idle:f(n,'F',(0,100),(3.51,100),(3.69,0),(3.96,100),(6,100))
  else:f(n,'F',(0,0),(1.43+j*.082,0),(1.94,48),(2.17,37),(2.71,100),(3.29,100),(3.66,3),(4.37,85),(6.99,100),(12,100),(12.22,0),(12.64,100),(T,100 if travel else 68))
  n=H+'/Ear'+s;sign=(-1)**j
  if idle:f(n,'R',(0,V(0,0,0)),(1.72,V(2.5,0,sign*2)),(2.76,V(-1,2,sign*(-4 if j else -1))),(3.13,V(-2,-1,sign*1.46)),(6,V(0,0,0)))
  else:f(n,'R',*[(t,V(x,0,z*sign)) for t,x,z in [(0,0,0),(1.27,1,0),(2.5,-9,8),(3.3,-6,5),(3.83,11,-18),(4.21,-5,5),(4.7,3,-8),(6.8,-9,-12),(7.57,5,3),(10,0,0),(13,-4,4),(16,5,-7),(18,0,0)]])
 f(H+'/Muzzle','F',*[(j*.5,50-50*cos(j*pi/6)) for j in range(2*T+1)])
 if idle:
  f(H,'P',(0,Y*0),(2.76,Y*.21+Z*.19),(5.48,Y*0),(6,Y*0))
  f(H,'R',(0,Y*0),(2.72,X*-1.32),(5.33,X*.24),(6,X*0))
 else:
  f(H,'P',(0,Y*0),(1.87,Y*.26),(3.09,Y*.69+Z*.63),(3.92,Y*.24),(4.8,-Y*.45),(6.34,Y*.53+Z*.58),(7.4,Y*.17),(10,Y*.33),(13.3,Y*(.51 if travel else -.43)+Z*.49),(17,Y*.19),(18,Y*.33))
  f(H,'R',*[(t,V(x,y,z)) for t,x,y,z in [(0,0,0,0),(2.85,-4,3,0),(3.38,1,-5,-3),(3.71,5,7,7),(4.12,0,-6,-4),(4.53,1,2,2),(4.91,5,0,0),(6.78,-6,0,0),(7.34,-1,0,0),(10,-3,0,0),(12.52,-1,-4,2),(14,-5 if travel else 9,6,0),(17,-2,0,0),(18,-2,0,0)]])
for clip in ['Slumber','SpringIdle','EndingTravel','EndingStay']:take(clip)
