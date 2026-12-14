def case():
 b='Pack';group('Casket')
 for r,c,a in [(20,52,27),(18.9,50,28.7),(14.2,51,33),(13.2,45,34.6)]:
  ps=[]
  for j in range(48):
   q=pi2*j/48
   ps.append((r*sin(q)*(1-.21*cos(q)),a-(1.5 if r<16 else .8)*cos(2*q),103.4+1.295*r*cos(q)))
  hose(b,c,ps,.91 if r>14 else .58,7,closed=True)
 for k in [-1,1]:
  for j in range(3):
   ps=[]
   for l in range(7):
    a=.41+l*.34
    ps.append((k*(15.7-j)*sin(a)*(1-.19*cos(a)),32.79+j*.8,104+(22-j*1.7)*cos(a)))
   twig(b,53 if j!=1 else 45,ps,.47)
  for j in range(4):
   a=.79+j*.54
   oval(b,51,(k*17.5*sin(a)*(1-.21*cos(a)),31.3,103.4+22.7*cos(a)),(1.21,1.36,1.14),9,6)
  for l in [0,1]:
   p=(k*19,23,93+l*17)
   oval(b,4,p,(2.51,5.5,3.3),11,6);oval(b,51,(k*21,23,p[2]),(1.25,2.6,1.92),8,6)
  hose(b,4,[(k*14,19,114),(k*16,10,121),(k*16,1,123)],2.54)
 ring(b,51,(0,37.39,103),8.95,12.5,.69,38,Q((1,0,0),pi/2))
 flower(b,(0,37.52,103),4.3,52,True)
 oval(b,50,(0,30,82),(5,2.5,4.1))
 flower(b,(0,32.5,82),3.33,36,True)
 for k in [-1,1]:
  hose(b,25,[(k*1,31,81),(k*3,31,75),(k*3,31,71)],.81)
  oval(b,51,(3*k,31,73),(1.5,1.66,1.44),9,5)
  hose(b,25,[(k*3,31,71),(k*4,32,64)],[1.46,2.5])
 group('SeedCarried')
 twig(b,29,[(0,42.4,96),(0,42.95,103),(0,41.89,110)],.72)
 for k in [-1,1]:oval(b,29,(2.5*k,42.42,104),(2.88,.72,1.46),10,5,Q((0,1,0),-k*.65),3)
 group('Scarf')
 for j in range(5):
  x=-31+(j-2)*2.05
  twig('Fringe',26,[(x,25,85),(x-1,26,78+abs(j-2))],.68)
 flower(E,(-15,-13.4,124),5.54)
def bud(b,pos,s):
 def P(x,y,z):return V(pos)+s*V((x,y,z))
 hose(b,31,[P(0,0,0),P(-1,0,4),P(1,0,10),P(2,0,15)],[.91*s,.81*s,.57*s,.38*s])
 for k in [-1,1]:
  pt=P(k*3.4,0,8+k*2)
  oval(b,30,pt,(s*4.7,s*1.16,s*2.2),11,6,Q((0,1,0),-k*.51),3)
 oval(b,29,P(2,0,15),(s*1.84,s*1.86,s*2.76),11,6,mi=3)
def token(a,b,pos,s):
 def P(x,y,z):return tuple(V(pos)+s*V((x,y,z)))
 def tube(c,ps,r,n=7,closed=False):hose(b,c,[P(*pt) for pt in ps],r*s,n,closed=closed)
 def ball(c,x,y,z,r):oval(b,c,P(x,y,z),(s*r,)*3,9,6)
 if a==1:
  # celadon foot and real bite out of the lip
  def chip(x,y,z,u,j):
   h=max(0,1-abs(u-2.57)/.245)*max(0,1-abs(z-8.5)/4)
   return (x*(1-.058*h)*s,y*(1-.058*h)*s,(z-2.84*h)*s)
  p=[(0,3.9,3.9),(.9,4,4),(1.45,3.91,3.91),(2.1,6,6),(4,8.4,8.4),(6.6,9.65,9.65),(8.3,10,10),(8.63,9.91,9.91),(8.48,9.25,9.25),(6,8.72,8.72),(4.32,7.67,7.67),(2.48,4.47,4.47)]
  lathe(b,15,p,64,pos,mi=2,fn=chip)
  for z,r,c in [(1,4,17),(6.16,9.61,16),(8.3,9.91,17),(8.65,9.74,51)]:
   tube(c,[tuple(u/s for u in chip(-r*sin(j*pi2/64),r*cos(j*pi2/64),z,j*pi2/64,0)) for j in range(64) if z!=6.16 or abs(j*pi2/64-2.57)>.24],.22,6,z!=6.16)
  for j in range(7):
   a=j*pi2/7;ball(17,8.94*sin(a),8.94*cos(a),5,.62)
  tube(49,[(-5.4,-7.74,5.7),(-4.3,-7.8,5),(-5.6,-6.1,3.9),(-3.8,-5.53,2.58)],.18)
  if b=='Tea':lathe(b,52,[(5.3,8,8),(5.42,8.2,8.2)],28,pos,mi=2,fn=lambda x,y,z,u,j:(s*x,s*y,s*z))
 if a==2:
  # silk on both sides of the bamboo ribs, two swallow tail forks
  for k in [-1,1]:
   pts=[(0,0,20),(9,.3,17),(25,2,23),(35,3,25),(32,2,14),(26,1,6),(15,.7,2),(7,.3,-3),(17,.8,-25),(6,.3,-19),(0,0,-11)]
   for j in range(len(pts)-1):
    A,B=pts[j:j+2];T=(5,-4,9);c=[26,15,16,19,27,25,15,16,19,25][j]
    def row(p):return [P(k*p[0],p[1]+v,p[2]) for v in (-.36,.36)]
    rr=[row(A),row(B),row(T)]
    if k<0:rr.reverse()
    M.add(rr+[rr[0]],c,b,2,close=False,cap=False)
    for n in range(2):
     v=[rr[j][n]for j in range(3)][::(-1 if n else 1)]
     t=len(M.v);M.v.extend(v);M.weights[b,1].extend(range(t,t+3));M.f.append((t,t+1,t+2));M.ma.append(0);M.uv.extend([((c%8+u)/8,1-(c//8+w1)/8)for u,w1 in [(.06,.06),(.92,.06),(.66,.95)]])
   tube(46,[(k*x,y,z) for x,y,z in pts],.52)
   tube(45,[(0,1,5),(k*17,2,9),(k*34,3,23)],.66)
   tube(45,[(k*12,.5,-21),(k*14,2,-27),(k*12,2,-33)],.29)
   for j in [-1,1]:oval(b,25,P(k*12+j*2.21,2,-29),(3*s,.57*s,1.39*s),8,5,Q((0,1,0),-.4*j))
   for v in [-1,1]:
    ball(15,k*5,-4+v*.55,9,3.12);ball(7,k*5,-4+v*2.31,9,2.01);ball(63,k*5-1,-4+v*4.1,10,.71)
  tube(46,[(0,1,-12),(0,1,21)],.79)
 if a==3:
  R=Q((1,0,0),pi/2)
  def disc(c,r,y,z):lathe(b,c,[(y*s,r*s,r*s),((y+z)*s,r*s,r*s)],52,pos,R)
  disc(49,15,-1.2,2.4);disc(56,12.8,-1.37,2.76)
  for r,c in [(14.55,51),(12.62,50),(10.52,51),(6.62,50),(2.5,51)]:
   ring(b,c,pos,s*r,s*r,s*(.43 if r<14 else .73),44,R)
   for v in [-1,1]:ring(b,c,P(0,1.41*v,0),r*s,r*s,.33*s,40,R)
  for j in range(32):
   u=pi2*j/32
   for v in [-1,1]:
    tube(51,[(r*sin(u),v*1.55,r*cos(u))for r in [(8.44 if j%4==0 else 9.54),10.55]],.2)
    if j%4==0:ball(51,11.63*sin(u),1.55*v,11.63*cos(u),.58)
  for v in [-1,1]:
   for u in [0,pi/4,pi/2,3*pi/4]:oval(b,51,P(0,1.76*v,0),(1.15*s,.37*s,(7 if u%(pi/2)==0 else 4.85)*s),8,4,Q((0,1,0),u))
   ball(18,0,2*v,0,1.72)
   tube(50,[(-7.6,v*2.3,-8),(0,v*2.65,0),(7.6,v*2.3,8)],.43)
  ring(b,51,P(0,0,16.6),2.5*s,2.5*s,.63*s,20,R)
