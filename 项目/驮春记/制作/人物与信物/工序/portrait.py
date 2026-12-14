def smooth(values,a):
 j=min(len(values)-2,max(0,int(a)));u=a-j
 x,y,z,w=[values[max(0,min(len(values)-1,j+n))] for n in (-1,0,1,2)]
 return y+.5*u*((z-x)+u*(2*x-5*y+4*z-w+u*(3*(y-z)+w-x)))
def spline(ps,n=3):
 return [tuple(smooth(v,j/n) for v in zip(*ps))for j in range((len(ps)-1)*n+1)]
def flow(b,c,ps,r,steps=4,n=9,flat=1,mi=0):
 hose(b,c,spline(ps,steps),[smooth(r,j/steps)for j in range((len(ps)-1)*steps+1)] if isinstance(r,list) else r,n,mi,flat)
def facegeo():
 group('Face')
 # horizontal contour at jaw, cheek, orbit and brow
 wx=[1,1.09,.975,.927][i]
 pr=[(129.6,.45,1,-9),(130.5,4,5.86,-6.84),(132,7.45,9.28,-5.26),(134,10.67,11.6,-3.79),(136,12.84,13.85,-2.05),(138,14.5,14.83,-1.38),(140,15.76,15.67,-.92),(142,16.69,16.36,-.47),(144,16.99,16.48,-.16),(146,17.06,16.71,.12),(148,17.24,16.88,.05),(150,17.36,17.14,.05),(152,17.62,17.37,.13),(154,17.78,17.45,.34),(158,17.24,17.03,.66),(162,15.34,15.46,1),(165,11.32,11,1),(167,3,3,1)]
 def profile(z):
  j=next((j for j in range(len(pr)-1) if pr[j+1][0]>=z),len(pr)-2)
  return [smooth(l,j+(z-pr[j][0])/(pr[j+1][0]-pr[j][0])) for l in list(zip(*pr))[1:]]
 def dx(z):
  return wx+[0,.12,.044,-.046][i]*exp(-((z-136)/5)**2)
 def mod(x,z):
  a=abs(x)
  def g(u,v,r,w):return exp(-((a-u)/r)**2-((z-v)/w)**2)
  return (.74*g(6.7,145,4.6,3.4)-.84*g(9.3,141,4.84,2.5)-.5*g(6,149.6,4.8,1.35)
   -[1.89,1.74,1.51,2.5][i]*g(0,143.36,1.76,4.26)-[2.05,2.68,1.84,2.77][i]*g(0,141.05,1.89,1.52)
   -.91*g(1.61,140.71,1.05,.86)-.35*g(1,138.79,.66,1)-.86*g(0,137.08,3.3,1.46)-.7*g(0,133.31,3.4,1.3))
 def surf(x,z):
  r,d,dy=profile(z)
  return dy-d*sqrt(max(.001,1-(x/(r*dx(z)))**2))+mod(x,z)
 rows=[]
 for z,r,d,dy in spline(pr,4):
  row=[]
  for l in range(112):
   a=pi2*l/112;x=-r*dx(z)*sin(a)
   row.append((x,dy+d*cos(a)+(mod(x,z) if cos(a)<0 else 0),z))
  rows.append(row)
 M.add(rows,9,H,112)
 def line(b,c,xz,yy,r,n=8):
  flow(b,c,[(x,surf(x,z)-yy,z) for x,z in xz],r,4,n)
 # curved lower lip, shallow cupid's bow and nasolabial corners
 for k in [-1,1]:
  line(H,11,[(k*.68,140.45),(k*1.28,140.59),(k*1.93,140.56)],.065,[.043,.142,.039])
  line(H,10,[(0,137.18),(k*.72,137.31),(k*1.72,137.21),(k*2.8,137.64)],.08,[.2,.31,.24,.04])
  oval(H,8,(k*16.36*wx,-.4,142.37),(2.85,2.38,4.73),18,10)
  oval(H,10,(k*17.24*wx,-2.25,142.42),(1.5,.71,2.84),16,8)
  flow(H,8,[(k*x*wx,y,z)for x,y,z in [(16,-2.6,145),(17.4,-2.81,146),(18.71,-2.4,144),(18.42,-2.1,142),(17.1,-2.42,139)]],[.38,.56,.54,.45,.2])
  oval(H,51,(k*17.85*wx,-2.66,138.92),(.98,.94,1.37),11,7)
  if i!=3:oval(H,t,(k*17.85*wx,-2.66,136.75),(.84,.91,1.45),11,7)
 line('Mouth',12,[(-2.47,137),(-1.03,136.68),(0,136.53),(1.04,136.78),(2.45,137.21)],.19,[.04,.31,.41,.33,.04])
 line(H,1,[(-2.95,137.53),(-1.66,137.04),(0,136.98),(1.65,137.14),(2.81,137.67)],.31,[.04,.14,.16,.14,.05])
 line('Mouth',14,[(-1,136.48),(-.36,136.41),(.65,136.42)],.57,[.03,.087,.012])
 for k in [-1,1]:
  b='Eye'+key(k);ex=6.87*wx;ey=[145.03,144.16,145.26,145.25][i];rx=[4,3.53,4.28,4.04][i];rz=[2.65,1.75,3.19,2.06][i]
  def bright(u):return max(0,1-u*u)**.74
  def edge(u,v):
   x=k*(ex+rx*u);z=ey+u*(.62 if i!=1 else -.27)+rz*bright(u)*(v+.1)
   return x,surf(x,z)-.14-1.21*bright(u)*(1-v*v),z
  # conform the iris and its painted radial spokes to the corneal bulge
  if i!=1:
   rr=[]
   for j in range(17):
    rr.append([edge((l/32*1.998-.999)*k,j/8-1) for l in range(33)])
   M.add(rr,14,b,33,mi=2,close=False,cap=False)
   def point(a,r,D):
    u=(r*cos(a)*.56-.064);v=max(-1,min(1,.13+r*sin(a)*.97))
    x,y,z=edge(u,v);return x,y-D,z
   for c,sz,d in [(0,1,.06),([3,11,46,16][i],.91,.111),(7,.61,.16)]:
    rings=[[point(pi2*l*k/36,sz*(1-.996*j/9),d)for l in range(36)]for j in range(10)]
    M.add(rings,c,b,36,2,cap=False)
   for j in range(15):
    a=pi*1.14+j*.16
    hose(b,45 if j%2 else 51,[point(a,r,.17)for r in (.65,.74,.83)],[.013,.064,.012],5)
   for u,v,r,c in [(-.21*k,.48,.54,63),(.12*k,.65,.19,63),(.14*k,-.51,.239,28)]:
    x,y,z=edge(u,v);oval(b,c,(x,y-.275,z),(r,.52*r,r),10,6,mi=3)
   for v in [1,-1]:
    ps=[];rs=[]
    for l in range(21):
     u=l*.1-1;x,y,z=edge(u,v)
     ps.append((x,y-.056,z));rs.append(.064+bright(u)*(.36 if v>0 else .111))
    hose(b,0 if v>0 else 11,ps,rs,10)
    if v==1:
     flow(b,0,[ps[14],ps[17],ps[19],(k*(ex+rx+.96),ps[-1][1]+.82,ps[-1][2]+1.61)],[.35,.49,.34,.022],4)
     line(b,10,[(x,z+.87)for x,y,z in ps[3:-2:3]],.075,[.015,.14,.157,.16,.11,.02])
   for j in range(2):
    x,y,z=edge(.68+.16*j,1)
    hose(b,0,[(x,y-.27,z),(x+k*1.04,y+.45,z+.98-j*.22)],[.25,.02],7)
  else:
   line(H,1,[(k*x,144+z)for x,z in [(3,.16),(5,1.13),(7,1.53),(9,1.2),(11,.3)]],.115,[.08,.39,.52,.38,.098])
   for n in range(3):line(H,10,[(k*10,143-n*.94),(k*11.5,142.9-n*.89),(k*13,143.6-n*.96)],.09,[.03,.21,.026])
  zs=[150.53,151.31,151.22,150.09] if i!=3 else [149.41,150.36,151.24,150.52]
  line('Brow'+key(k),h,[(k*x,y)for x,y in zip([3.41,5.85,8.62,11.42],zs)],.19,[.18,.58,.45,.046] if i!=3 else [.53,.88,.51,.07])
  if i in [0,2]:
   for xx,z in [(9.46,140.6),(10.5,141.1),(11.5,140),(8.71,140.01)]:
    oval(H,11,(k*xx,surf(xx,z)-.04,z),(.183,.142,.146),8,4)
  if i in [1,3]:
   ring(H,51,(k*7,-19.3,144.8),5.55,5.32,.38,42,Q((1,0,0),pi/2))
   flow(H,49,[(k*12.2,-19.3,145),(k*17.3,-9,146),(k*18.2,-1,145)],.32)
 if i in [1,3]:flow(H,51,[(-1.6,-19.35,145),(0,-19.88,146.11),(1.6,-19.35,145)],.37)
 group('Hair')
 # gathered strands from nape toward loop
 for j in range(-8,9):
  q=j*.183+.05
  pts=[]
  for l,(r,z) in enumerate([(10,133.15),(15,136.1),(18.5,141),(20,148),(20.4,155),(17.75,162),(11,167),(4,170)]):
   a=q+sin(l*.94+j*.31)*.128+l*.033
   pts.append((sin(a)*r,3.1+cos(a)*r,z+1.03*cos(q*3+l*.5)))
  flow(H,h,pts,[.44,1.51,2.61,2.98,2.9,2.92,2.18,.84],4,11)
  if j%2:
   flow(H,[1,62,1,56][i],[(x+2.46*sin(q),y+2.46*cos(q),z)for x,y,z in pts[2:7]],[.021,.174,.21,.146,.021],4,7)
 if i<3:
  for k in ([-1,1]if i==2 else [1]):
   r=[10.6,13,7.65][i];x0=13*k if i==2 else 0
   for j in range(11):
    pts=[]
    for l in range(8):
     a=pi2*j/11+l*.26;q=pi*(l+.24)/7.6
     pts.append((x0+r*sin(a)*sin(q),9+r*cos(a)*sin(q),167-1.07*r*cos(q)))
    flow(H,h,pts,[.58,1.46,1.99,2.19,2.29,1.99,1.62,.62],3,10)
 for k in [-1,1]:
  for j in range(3):
   pts=[(k*(11+j),-6+j*3,166),(k*(15+j*1.4),-9+j,159),(k*(16+j*1.72),-8+j*1.41,152),(k*(14.88+j*1.88),-9+j,146),(k*(15.47+j*2.08),-10.6+j,141-j),(k*(17.64+j*1.91),-11.9+j,138.11-j*1.6),(k*(16.6+j*2.84),-12.78+j,135.1-j)]
   flow(H,h,pts,[1.1,3.31,2.8,1.89,1.48,.84,.048],4,10)
   if j<1:flow(H,1 if i==0 else h,[(x,y-1.77,z)for x,y,z in pts[1:-1]],[.037,.27,.14,.11,.013],4,6)
 # scalloped locks crossing the hairline, secondary streaks
 for j,(x0,x1,z1) in enumerate([(-3,-16,146),(-3,-13,150),(-4,-7,152.45),(-4,2.6,151.9),(-2,10,149.1),(2,14,149.92),(5,16,146)]):
  if i==2:x1=(j-3)*4.65;x0=x1*.7;z1=150.3-abs(j-3)*.24
  if i==1:x1=(-1 if j<3 else 1)*(12+abs(j-3)*1.24);x0=0;z1=152-abs(j-3)
  if i==3:z1-=1
  pts=[]
  for a,z,d in [(0,170,6),(.14,168,12),(.37,164,16),(.55,160,18),(.7,156,18.22),(.86,(z1+155)/2,18.38),(1,z1,18.08)]:
   x=x0*(1-a)+x1*a+sin(pi*a)*(-1.92 if i==0 else 0);pts.append((x,-d+.029*x*x,z))
  flow(H,h,pts,[1,2.36,3.75,3.89,3.01,1.86,.038],5,14,.72)
  for dr in [-1,1]:
   pts2=[(x+dr*r*.64,y-r*.69,z+.08)for (x,y,z),r in zip(pts[1:],[2.41,3.88,3.98,3.14,1.86,.074])]
   flow(H,[1,62,1,56][i],pts2,[.027,.12,.21,.24,.16,.027],4,7)
 if i==0:
  for (x,y,z),r in [((17,-15,158),5.45),((12.66,-16.18,162.65),3.46),((19.65,-13.89,152.84),2.8)]:
   flower(H,(x,y,z),r,35)
   for l in range(7):
    q=l*pi2/7;oval(H,29,(x+cos(q)*r*.31,y-r*.35,z+sin(q)*r*.31),(.29,.27,.31),8,4)
  for k in [-1,1]:
   flow(H,51,[(k*11,11,167),(k*15,9,171),(k*17,8,174)],.38,3)
   oval(H,18,(k*17,8,174),(1.25,1.65,2.8),14,9,Q((0,1,0),k*.64))

