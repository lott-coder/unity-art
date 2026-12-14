from fixtures import *
def pennant(p,c,size,high=True):
 with frame(p,rot(-.23)@rot(-.18,Z),size):
  for s in (-1,1):
   a=V([0,1.18,0]);b=V([1.27*s,.34,.198]);q=V([.647*s,-.82,0]);d=V([0,-.491,-.136]);mid=V([0,.23,-.31])
   for u,w,l in [(a,b,c),(b,q,11),(q,d,9),(d,a,14)]:
    face([mid,u,w],l,both=True)
    post(u,w,.024,4,6)
   post(b,mid,.021,4)
   pipe([q,(s*.56,-1.26,-.34),(s*.91,-1.76,-.18),(s*.58,-2.22,.06)],[.083,.072,.064,.009],9,6,smooth=True)
   if high:
    for j in range(3):
     t=.44+.21*j
     post(mix(a,b,t)-Z*.022,mix(mid,b,t)-Z*.021,.026,13)
  post((0,1.18,-.034),(0,.231,-.328),.023,5)
  post((0,.231,-.328),(0,-.491,-.151),.023,5)
  flower((0,.21,-.36),.252,-Z,high)
def clothesline(a,b,dip,n,l=0):
 path=[]
 for j in range(37):
  t=j/36;path.append(mix(a,b,t)-Y*dip*4*t*(1-t))
 pipe(path,.037,5,7)
 for j in range(n):
  h=round((j+.72)/(n+.46)*36)
  p=path[h]
  if l==1:
   wrap(p,unit(V(b)-a),.067,3)
   pipe([p,p-Y*.57,p-Y*.861+X*.27,p-Y*1.22+X*.11],.057,9,7,smooth=True)
  elif l==2:lantern(p-.37*Y,.54)
  else:drape(path[h-1],path[h+1],U(.62,1.23),[9,14,11,14][j%4])
def postpole(p,h=1,c=2):
 x,y,z=p
 post((x,y-.661,z),(x,y+h,z),[.152,.117],c,10)
 post((x,y+h,z),(x,y+h+.062,z),.142,5,10)
 for z1 in [.33,.58,.81]:ring3((x,y+h*z1,z),.148,.018,5,Y,12,5)
def bankwork(i,r):
 if i==0:
  part('Moorings/OldQuay')
  for z in np.arange(-5.3,7.96,.368):
   width=min(r.at(z)[1]-.25,4.13)
   beam((-width,-.051,z),(width,-.051,z),.357,C([3,4,2]),.16)
   for k in (-1,1):oval((k*(width-.32),.036,z),[.039,.013,.039],7,6,4)
  for k in [-1,1]:
   path=[]
   for z in [-4.86,-1.86,1.14,4.14,7.14]:
    x=k*min(4.24,r.at(z)[1]-.147);postpole([x,0,z],1.15,6);wrap((x,.85,z),Y,.166,5)
    if path:clothesline(path[-1],[x,.82,z],.27,0)
    path.append([x,.82,z])
   post((-2*k,-.314,-5.66),(-2*k,-.314,8),.25,6,8)
  for j in range(4):spool(-3.15+.422*(j%2),.025,-.66+j*.52,.44,5,.244)
  part('Moorings/Abutments')
  for j in range(4):
   z=16.12+j*.291
   for s in [-1,1]:
    p=V([s*2.09,0,z])
    postpole(p,.83,6)
    wrap(p+.59*Y,Y,.143,5)
  part('Moorings/Towrope')
  path=[(7.6,.94,44.49),(4.18,1.18,47.32),(2.12,1.38,50.77),(.404,1.89,54.29),(.74,1.81,55.68)]
  for j,p in enumerate(path):
   postpole(V(p)-Y*(p[1]-r.at(p[2])[2]),p[1]-r.at(p[2])[2]+.113)
   if j:clothesline(path[j-1],p,.34,0)
   wrap(p,Y,.153,4)
  part('Source/Spillway')
  for j in range(19):
   x=U(-14,14);rock((x,2,164+U(-1.5,1.5)),(U(2,5),U(2,5.8),U(2.2,4.9)),C([25,26,29]),True,11)
  for j in range(22):
   x=U(-3.2,3.6)
   pipe([(x,6.64,165),(x*.78,6.241,161.31),(x,2.61,159.81),(x,2.124,158.24)],[.463,.316,.38,.61],C([34,35,36,37]),7,smooth=True)
  for j in range(28):
   rock((U(-4.91,5.12),2,157.92+U(-.81,.71)),(U(.42,.96),U(.18,.75),U(.26,.95)),C([27,29,30]),False,7)
 if i==1:
  part('Dyers/Slope')
  for s,seq in [(1,[8,12,16,20,23]),(-1,[46,50,54]),(-1,[62,66,70,74,78]),(1,[69,73,77])]:
   last=None
   for n,z in enumerate(seq):
    x,w,h=r.at(z);p=V([x+s*(w-.78),h,z])
    postpole(p,3.81);wrap(p+Y*3.318,Y,.127,4)
    if last is not None:clothesline(last,p+Y*3.32,.619,4,0 if n%2 else 1)
    last=p+Y*3.32
  part('Dyers/Clue')
  pole=V([r.b+.33,5,55.91]);postpole(pole,4.28)
  pennant(pole+Y*3.09-Z*.22,14,.69)
  for n in range(3):pipe([pole+[0,2.82,.116],pole+[.32,1.74,.33],pole+[.06,1.21,.54],pole+[.33,.31,1.22]+X*.15*n],[.061,.074,.069,.008],[9,11,14][n],6,smooth=True)
  part('Rigging/Launch')
  for t in np.arange(12)*pi/12:
   p=V(r.pos(143))+polar(t)*16.64
   if 1<=t<=2.1:p[2]-=1.27
   postpole(p,3.11)
   if t>0:clothesline(last,p+Y*2.99,.414,2,1)
   last=p+Y*2.99
  for j in range(9):
   z=[10,18,31,47,68,71,92,121,144][j];x,w,y=r.at(z);s=1 if j%2 else -1
   p=V([x+s*(w-.47),y,z]);top=p+Y*U(6.4,10.2)+Z*3.02+X*U(1.27,3.84)
   part('Spring/Silk'+str(j)+'/Body')
   with frame(scale=U(.61,1.24)):pennant(zero,[9,15,10,14][j%4],1)
   clay.job.node('Spring/Silk'+str(j),top);clay.job.keys['Kite'+str(j)]=['Spring/Silk'+str(j),'sway',3.21+j*.21,9+1.1*j]
   part('Spring/Tethers')
   pipe([p, mix(p,top,.55)+X*.326,top],.017,5,5,smooth=True)
   part('Winter/FrozenLines')
   pipe([p,p+Y*1.953,p+Y*1.801+Z*.87,p+Y*.361+Z*1.5],.048,35,6,smooth=True)
   pennant(p+Y*1.19,9,.53,False)
 if i==2:
  for j,z in enumerate([1,9,18,42,49,55,66,78,98,108,122,129,152]):
   x,w,h=r.at(z);s=1 if j%2 else -1;p=V([x+s*(w-.57),h,z])
   part('Pilgrimage/Cairns')
   for l in range(4):
    d=1.02-l*.14
    plank(p+Y*(.148+.279*l),[d,.29,d],C([26,27,29]),rot(.234*j+.051*l),.19)
   top=p+Y*1.196
   for rad in [.38,.46]:ring3(top+Y*.48,rad,.041,11,Z,24,7)
   post(top+Y*.49-X*.48,top+Y*.49+X*.48,.044,11)
   oval(top+Y*.49,.138,34)
  part('Pilgrimage/Clue')
  p=V([r.b-.21,r.y,55.69])
  path=[p-Y*.263,p+Y*1.43+X*.471,p+Y*3.141+Z*.528,p-X*.811+Y*3.77+Z*1.23,p-X*1.21+Y*3.31+Z*1.98,p-X*1.53+Y*2.38+Z*2.02]
  pipe(path,[.42,.37,.289,.143,.092,.035],6,11,smooth=True)
  for j in range(5):
   q=mix(path[3],path[-1],j*.22);u=q+V([U(-.39,.25),U(-.76,.26),U(-.42,.53)])
   post(q,u,[.058,.009],2);flower(u,.164,-Z,True)
def meadow(r,i):
 for j,z in enumerate([4,21,41,53,58,71,82,94,107,115,128,136,151]):
  x,w,h=r.at(z);s=C([-1,1])
  if (i==0 and z<18) or z in [115,41,53]:s=1 if i==0 else -1
  if z in [53,58,71,82]:s=-r.s
  if z==53:continue
  if z==115:continue
  p=V([x+s*(w+.42),h-.35,z])
  if j in [5,8,10,12] and not (i==1 and j==12):
   node='Trees/Pearl'+str(j)
   with frame(p,rot(U(-.89,.87)),U(.51,.86)):apricot(node)
   clay.job.node(node+'/Spring',active=False)
  part('Banks/Outcrop')
  rock(p-Y*.76,(U(1.8,2.51),1.262,U(1.9,3.12)),C([26,29,30]),True)
  part('Spring/Blooms')
  for n in range(14):
   q=p-X*s*U(1.051,2.341)+Z*U(-1.63,1.34)+Y*.35
   top=q+Y*U(.208,.421);post(q-Y*.24,top,.019,50,4)
   flower(top,U(.083,.157),unit(Y*.85-Z))
   oval((q+top)*.5,(.12,.056,.088),C([49,50,51]),6,4)
def mapsave(i):
 v.init(i);r=v.r;seed(524+i);job=start(names[i]);v.land(i)
 horizon(r,i);water(i);bankwork(i,r);meadow(r,i)
 from hillside import breakline
 breakline(r,i)
 job.node('Spring',active=False)
 if not i:job.node('SpringRill',active=False)
 job.node('Landmark',v.spot,v.ang,mesh=['Watermill','PaperHouse','StarPool'][i])
 # Seat on the right shoulder, with the hearth facing the trail.
 tea=V(r.pos(114,5.41));job.node('TeaHouse',tea,pi*.5-.19,mode='scale0.71',mesh='Teahouse')
 part('Foundations')
 for j in range(6):
  p=tea+V([U(-1.6,2.48),-1.486,U(-2.81,2.81)])
  rock(p,[2.16,1.521,2.63],26,False)
 if i==1:
  for z in [-.68,1.78,4.83,6.13]:
   for x in [6.43,9.8]:
    rock([x,-3.23,z],[3.51,3.01,3.6],26,True)
 part('Markers')
 for z,name in [(0,'Spawn'),(34,'Encounter1'),(58,'Fork'),(89,'Encounter2'),(114,'Tea'),(143,'Boss'),(23,'Retry1'),(77,'Retry2'),(130,'Retry3')]:
  job.node('Anchors/'+name,r.pos(z))
 job.node('Anchors/SideLanding',r.side(58,-r.s*2.5))
 job.node('Anchors/SideRejoin',r.side(82,-r.s*2.47))
 job.node('Anchors/Token',V(r.side(58))+Y*1.026)
 job.node('KeepsakeStand',r.side(58),-r.s*pi/2,mesh='KeepsakeStand')
 job.node('ReturnBell',r.pos(1,-3.26),-.691,mesh='ReturnBell')
 job.node('TeaBell',r.pos(115,-3.81),-.781,mesh='ReturnBell')
 job.node('SpringFont',r.pos(145,-13.614),-.831,active=False,mesh='SpringFont')
 for name,p,a,L in v.bridge_info(i):
  job.node(name+'Root',p,a,mesh='DryRoot')
  job.node(name+'Bridge',p,a,False,mesh='Bloom'+str(L))
  job.node('Anchors/'+name+'Plant',p-rot(a)@Z*.887)
  job.node('Anchors/'+name+'Exit',p+rot(a)@Z*(L+.67))
 # two inset collision patches are sewn to the platforms, separate from art and bosses
 if not i:
  part('Terrain/MillWalk')
  job.node('Terrain/MillWalk',mode='collider')
  with frame(v.spot,rot(v.ang)):
   face([[-3.382,.002,-7.42],[-3.382,.002,-2.734],[3.2,.002,-2.734],[3.2,.002,-7.42]],6)
 if i==2:
  part('Terrain/PoolWalk')
  job.node('Terrain/PoolWalk',mode='collider')
  with frame(v.spot):
   vv=[]
   for rr,yy in [(.016,.491),(2.83,.491),(3.06,.501),(3.33,.462),(3.69,.336),(4.02,.192),(4.28,.072),(4.53,.012)]:
    vv.append([polar(t)*rr+Y*yy for t in np.linspace(0,tau,65)])
   grid(vv,27,wrap=True)
   face(vv[0][:-1],27,True)
 # gameplay framing
 v.views(job,i)
 for l,(z,end) in enumerate([(1,12),(24,43),(48,58),(59,71),(79,96),(105,115),(126,143),(147,130)]):
  p=V(r.pos(z))+Y*.96;q=V(r.pos(end));front=unit((q-p)*[1,0,1])
  job.cam[l]=[job.cam[l][0],list(p+Y*2.9577-front*5.5625),list(p),54]
 job.cam.append(['Homeward',list(V(r.pos(119,-1))+Y*3.72+Z*5.46),list(V(r.pos(119,-1))+Y),54])
 job.cam.append(['High',[38,94,16],list(V(r.pos(78))),56])
 for z,end in [(39,46),(56,58),(117,112),(139,157)]:
  aim=V(r.pos(z))+Y*.96;front=unit((V(r.pos(end))-aim)*[1,0,1])
  if z==56:front=unit([r.s*.946,0,.32])
  job.cam.append(['Sight'+str(z),list(aim+Y*2.9577-front*5.5625),list(aim),54])
 job.cam.append(['Link',list(V(r.side(75))+Y*4-Z*5),list(V(r.pos(87))+Y*.22),54])
 for tag,pos,tgt,fov in [
 ('Canopy',V(r.pos(53))+Y*3.45-Z*2,V(r.side(58))+Y,44),
 ('Relic',V(r.side(58))-r.s*X*3.83+Y*2.25-Z*.6,V(r.side(58))+Y*1.21,42),
 ('Bridge',V(r.pos(58))+Y*3.15-r.s*X*.94+Z*.34,V(r.side(58))+Y*.69,49),
 ('Bay',V(r.pos(29))+Y*4.81-Z*6.62,V(r.pos(38))+Y*1.55,49),
 ('SpringLook',V(r.pos(126))+Y*5+Z*7,V(r.pos(114))+Y*2.67,48),
 ('Salute',V(r.pos(143))+Y*3.13-Z*4.78,V(r.pos(155))+Y*3.02,49),
 ('Wharf',V(r.pos(5))+Y*2.74-Z*3,V(r.pos(17))+Y*1.25,48),
 ('Beyond',V(r.pos(42))+Y*2.72-Z*3,V(r.pos(54))+Y*1.44,52)]:
  job.cam.append([tag,list(pos),list(tgt),fov])
 job.save()
if __name__=='__main__':
 for i in range(3):mapsave(i)

