from clay import *
import clay as m
def init(i):
 global r,k,g,bx,fp,geo,scale,focus,spot,ang
 r=Route(i);k=r.s;g=r.g;bx=r.b;fp=r.f
 geo=['Watermill','Papercraft','Orrery'][i]
 spot=[[-11.5,0,42],[7.66,0,2.92],[-3,23,158.06]][i];ang=[-1.04,1.36,0][i];focus=V(spot)+Y*2.7
def land(i,gray=False):
 for secondary in [False,True]:
  key='Return' if secondary else 'Main'
  choose=r.branch if secondary else r.at
  for j,(a,b) in enumerate([(54,85)] if secondary else ([(-6,8),(16,r.hi)] if i==0 else [(r.lo,r.hi)])):
   sub='Terrain/'+key+str(j)
   part(sub)
   m.job.node(sub,mode='floor')
   def row(z):
    x,w,y=choose(z)
    if secondary and z>=79:
     f=(z-79)/6;x-=k*f*3.1
    return x,w,y
   zs=np.arange(a,b+.01,.5);rows=[]
   for z in zs:
    x,w,y=row(z);pts=[]
    for l in range(-12,13):
     u=l/12
     edge=abs(u)**5
     q=(.03*sin(1.53*z+l*.63)+.028*sin(z*.71-l*.21)+.012*sin(z*2.1+l))*(.23+edge*3.2)
     if (not secondary and min(abs(z-s) for s in [34,89,143])<9) or secondary:q*=.54
     if 54<=z<=62 or i==0 and 6<=z<=18:q*=.03
     if i==2 and z>153.52 and not secondary:
      rr=hypot(x+w*u+3,z-158.06)
      q+=float(np.interp(rr,[0,2.79,3.2,3.65,4.23,4.54],[.418,.41,.313,.196,.016,0]))
     pts.append([x+w*u,y+q,z])
    rows.append(pts)
   rows=np.array(rows)
   if not gray:
    start,last=(54,85) if secondary else (r.lo,r.hi)
    uv=np.stack(np.meshgrid(np.linspace(.001,.999,25),.001+.998*(zs-start)/(last-start)),2).reshape(-1,2)
    grid(rows,0,True,tex=(uv*8-.032)/.936)
    iterator=[]
   else:iterator=range(0,len(rows)-1,10)
   for idx in iterator:
    h=rows[idx:idx+11]
    # distinct textures with feathered edges handled by dirt strips
    for l in range(0,24,6):grid(h[:,l:l+7],[30,61,27][i],True)
   part('Terrain/'+key+'Bluff')
   for s in [-1,1]:
    rim=rows[:,0 if s<0 else -1];z=rim[:,2];depth=[3.8,25,43][i]
    big=np.sin(z*.41)*.56+np.sin(z*1.121)*.27
    def ledge(y,d,u):
     return rim+np.stack([s*(d+u*big),y+.31*u*big,0*z],axis=1)
    layers=[rim,ledge(-.24,.084,.14),ledge(-.61,-.015,.22),ledge(-1.07,-.21,.34),ledge(-1.46,-.13,.44),ledge(-2.9,.38,.8),ledge(-depth,2.7,2.3)]
    for l,c in enumerate([29,26,25,29,25,24]):
     for idx in range(0,len(rows)-1,16):grid(np.stack(layers[l:l+2])[:,idx:idx+17],c,s<0)
   for end in [rows[0],rows[-1]]:
    grid([end,end-Y*[3.8,22,42][i]],25,end[0,2]==b)
   if not gray:
    from trim import trails
    trails(r,i,secondary,a,b,row)
def views(job,i):
 for z,end in [(1,12),(24,43),(48,58),(59,71),(79,96),(105,115),(126,143),(147,130)]:
  a=V(r.pos(z));q=V(r.pos(end));v=unit((q-a)*[1,0,1]);job.cam.append(['Way'+str(z),list(a+Y*4.6-v*6),list(a+v*3+Y*1.1+(q[1]-a[1])*Y*.3),54])
 job.cam+=[['Fork',r.pos(53,-k*3)+Y*4.3,V(r.pos(58,k*8))+Y*.6,55],['Return',V(r.side(69))+4.4*Y-6*Z,V(r.side(78)),54]]
 for tag,a,b in [('Front',0,0),('Side',pi/2,0),('Rear',pi,0),('Plan',0,pi/2-.001),('Hero',[.58,.69,.45][i],[.25,.32,.59][i]),('Back',2.55,.22)]:
  job.cam.append([tag,focus+rot(ang-a)@rot(b,X)@(-Z*14.1),focus,(-5.5 if tag not in ('Hero','Back') else 46)])
 for l,(p,v) in enumerate([[((0,2.6,-1.6),(1.98,1,-2.94)),((-1.96,-.176,-.74),(-1.42,.84,-1.75))],[((3.44,2.65,-2.68),(2.6,.7,-2.8)),((.15,1.1,-3.1),(-1.45,1.76,-2.39))],[((0,.6,0),(1,6,-4.9)),((2.9,.7,1),(2.26,1.2,-2.64))]][i]):
  aim=spot+rot(ang)@p;job.cam.append(['Detail'+str(l),aim+rot(ang)@v,aim,45])
 job.cam=[[n,list(a),list(b),s] for n,a,b,s in job.cam]
def bridge_info(i):
 return ([('Main',V([0.,0,8]),0,8)] if i==0 else [])+[('Side',V([bx,r.y,58]),k*pi/2,g)]
def grey(i):
 init(i);job=start(names[i]+'Grey');seed(i)
 land(i,True)
 for name,p,a,L in bridge_info(i):
  with frame(p,rot(a)):
   part('Bridges');box((0,-.14,L/2),(3.55,.28,L),5)
   part('Roots');oval((1.33,.25,-.8),(.42,.64,.63),1)
 part('Token');oval(V(r.side(58))+Y,(.55,1,.55),12)
 part('Tea');box(V(r.pos(114,5))+2*Y,(5,4,5),3)
 with frame(spot,rot(ang)):
  part(geo)
  if i==0:
   for k1 in (1,-1):
    ring3((0,2.6,k1*.66),3.34,.28,3,Z,36)
    for a in np.arange(8)*tau/8:post((0,2.6,k1*.66),(3.36*cos(a),2.6+3.36*sin(a),.66*k1),.11,3)
    for s in (1,-1):post((0,2.6,k1*1.55),(1.38*s,-.8,k1*1.55),.24,1)
   post((0,2.6,-2),(0,2.6,2),.42,7)
  if i==1:
   for k1 in (1,-1):
    for s in [-3.6,-1.2,1.2,3.6]:post((s,0,2.6*k1),(s,3.46,2.6*k1),.18,3)
    for v in range(5):
     a=k1*.74*v;b=a+k1*.74
     beam((0,roof(0,a),a),(0,roof(0,b),b),8.84,16,.23)
   box((0,-.4,0),(7.4,.8,7),6)
  if i==2:
   post((0,-.4,0),(0,.5,0),4.25,28,44)
   for s in (1,-1):pipe([(0,.23,3.1),(0,2.1,3.3),(2*s,4.82,3),(4.5*s,6.1,3)],[.66,.54,.35,.1],6)
   ring3((0,3.75,2.31),1.58,.117,11,Z)
 views(job,i);job.save()
if __name__=='__main__':
 for i in range(3):grey(i)

