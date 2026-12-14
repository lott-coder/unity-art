from saddle import *
gains=[];thaws=[]
def gain(k,id,p):
 nm=node(id,p,False);gains.append((k,nm));return nm
def ice(id,p):
 nm=node(id,p);thaws.append(nm);return nm
def lamp(p,r=.23):
 p=V(p);rod(p,p-Y*r*1.4,.018,End);p=p-Y*r*2.51
 egg(p,(r,r*1.25,r),Peach,22)
 for i in range(8):
  q=i/3.5-1;tor(p+Y*q*r,Y,r*sqrt(1-(q/1.25)**2),r*.046,Red,22,5)
 for i in range(8):
  a=i*pi/4;w=V(cos(a),0,sin(a));stroke([p+w*r*.59+Y*r,p+w*r,p+w*r*.59-Y*r],r*.037,Glow,5)
 for s in [-1,1]:
  rod(p+Y*s*r*1.04,p+Y*s*r*1.31,r*.58,End);tor(p+Y*s*r*1.13,Y,r*.58,.022,Brass)
 egg(p-Y*r*1.47,r*.22,Gold,12);stroke([p-Y*r*1.51,p-Y*r*1.9,p+X*r*.22-Y*r*2.31],[.021,r*.19,r*.12],Red)
def roof(id,w,d,h,rise,main):
 # curved rafters and offset rows of weathered half-pipe tiles
 node(id+'/Eaves')
 def surf(x,a,s):
  return V(x,h+rise*(1-a)**1.59+.29*(x/w)**4,s*a*d)
 for i in np.linspace(-w+.12,w-.12,11):
  for s in [-1,1]:
   q=[surf(i,a,s)-Y*.115 for a in np.linspace(0,1,8)];tube(q,.105,Timber,9,True)
 for s in [-1,1]:
  for i in range(7):
   a=(i+.5)/7;beam(surf(-w,a,s)-Y*.39,surf(w,a,s)-Y*.39,2*d/7+.07,.112,Walnut)
  stroke([surf(x,1,s)-Y*.15 for x in np.linspace(-w,w,10)],.158,Red,12,27,cap=True)
  count=round(w*6.42);m=2*w/count
  for j in range(count):
   x=-w+(j+.5)*m
   for i in range(ceil(d/.47)):
    a=i/ceil(d/.47);b=(i+1)/ceil(d/.47)
    def tile(k,l):return surf(x+m*.55*sin(k),l,s)+Y*(.12*cos(k)+.068*(l-a)/(b-a))
    v=[[tile(k,l) for k in np.linspace(-1.62,1.62,7)] for l in np.linspace(max(0,a-.027),b,4)]
    grid(v,pick([Tile,Tile,Indigo,Slate]),s==1,False)
    if i==ceil(d/.47)-1:
     q=surf(x,1,s)+Y*.094
     rod(q-Z*.024,q+Z*.025,.141,Slate,13);tor(q+s*.034*Z,Z,.092,.01,Bronze,13,5);egg(q+s*.041*Z,.038,Straw,8)
 for s in [-1,1]:
  stroke([surf(s*w,abs(a),copysign(1,a))+Y*.065 for a in np.linspace(-1,1,11)],.12,Bronze,10,32,cap=True)
 stroke([surf(x,0,1)+Y*.129 for x in np.linspace(-w-.12,w+.12,14)],.176,Tile,14,32,cap=True)
 for s in [-1,1]:
  q=surf(s*w,0,1)+Y*.14
  stroke([q,q+X*.31*s+Y*.06,q+X*.425*s+Y*.41],[.21,.136,.036],Gold,10);egg(q+X*.424*s+Y*.45,.095,Red)
 ice(id+'/SnowRoof',(0,h+rise,0))
 for s in [-1,1]:
  for i in range(35):
   x=R(-w,w);a=R(.03,.98)
   if s==1 and a>.32 and x>-.15:continue
   egg(surf(x,a,s)+Y*.148,(R(.25,.61),R(.112,.256),R(.24,.45)),pick([Snow,Flake]),12)
  for i in range(13):
   q=surf(R(-w,-w*.4),1,s);egg(q+Y*.19,(.23,.129,.15),Snow,12)
   stroke([q,q-Y*.24,q-Y*R(.34,.74)],[.093,.064,.003],Ice,6,5)
 node(id)
 for s in [-1,1]:
  for k in [-1,1]:
   x=s*(w-.61);z=k*(d-.63);p=V(x,0,z)
   beam(p,p+Y*(h+.12),.246,.246,Timber)
   box(p+Y*1.4,(.27,2.8,.27),name='Pillar')
   for y,c,r in [(.11,Slate,.224),(.27,Gold,.166),(h-.64,Gold,.17),(h-.39,Red,.207)]:
    rod(p+Y*(y-.064),p+Y*(y+.071),r,c,10)
   for j in range(4):tor(p+Y*(h-.97+.065*j),Y,.175,.032,Straw,14,6)
   beam(p+Y*(h-1.24),p+Y*(h-.36)-X*s*.874,.135,.161,Walnut)
   beam(p+Y*(h-1.24),p+Y*(h-.36)-Z*k*.84,.164,.185,Cedar)
   plank(p+Y*(h-.25),(.66,.27,.49),Red)
   rod(p+Y*(h-.25)+Z*k*.18,p+Y*(h-.25)+Z*k*.284,.079,Gold)
  z=s*(d-.65);beam((-w+.1,h-.48,z),(w-.1,h-.48,z),.23,.25,Walnut)
  lamp((s*(w-.47),h-.24,d-.14),.231)
def screen(p,w,h,framecol=Walnut):
 p=V(p);plank(p,(w,h,.086),Milk)
 for j in [-1,1]:
  k=p+Z*.09+X*j*w*.5;beam(k-Y*h*.51,k+Y*h*.51,.13,.117,framecol)
  plank(p+Z*.09+Y*j*h*.5,(w+.21,.115,.128),framecol)
 for j in range(1,7):beam(p-Y*h*.5+X*(j/7-.5)*w+Z*.05,p+Y*h*.5+X*(j/7-.5)*w+Z*.05,.036,.033,Red,0)
 for j in [-1,0,1]:plank(p+Z*.076+Y*j*.25*h,(w,.04,.04),Red,.006)
def curtain(p,col):
 x,y,z=p
 for i in range(5):
  a=x+(i-2)*.677
  plank((a,y-.39,z),(.645,.81,.046),col)
  for j in range(6):plank((a+(j-2.5)*.099,y-.725,z+.027),(.058,.019,.005),Milk,0)
  rose((a,y-.417,z+.045),Z,.172,Peach if col==Jade else Poppy)
def stove():
 # brick firebox, charred upper courses and ash opening
 u=V(1.28,0,.48)
 for j in range(7):
  for i in range(13):
   a=(i+.5*(j%2))*2*pi/13;w=V(sin(a),0,cos(a))
   if j<4 and w[2]>.82:continue
   plank(u+w*.532+Y*(.074+.146*j),(.252,.139,.188),pick([Brick,Bark,End] if j<5 else [Char,Crack]),.018,(cr(Y,w),Y,w))
 egg(u+Y*.367,(.469,.64,.49),Char,22)
 for i in range(6):
  a=u+V(R(-.21,.21),.108,R(.28,.54));rod(a,a+Z*.251+Y*.086,.066,End,8)
 for h,r,c in [(1.03,.524,Char),(1.16,.33,Coal),(1.23,.32,Brass)]:tor(u+Y*h,Y,r,.063,c,30)
 q=u+Y*1.413;egg(q,(.427,.335,.427),Slate,28);egg(q+Y*.306,(.278,.063,.278),Coal,23);egg(q+Y*.39,.072,Gold)
 tube([q+X*.372*cos(a)+Y*(.158+.572*sin(a)) for a in np.linspace(0,pi,23)],.043,End,9)
 stroke([q-X*.3,q-X*.561+Y*.09,q-X*.67+Y*.322,q-X*.811+Y*.349],[.151,.092,.085,.096],Slate,13)
 tor(q-X*.811+Y*.349,X,.084,.019,Gold,16)
 gain(1,D+'/Tea/Embers',u)
 for i in range(9):
  a=u+V(R(-.24,.24),.144,.47+R(0,.036));stroke([a,a+Y*.133,a+X*.074+Y*R(.243,.405)],[.046,.073,.004],pick([Glow,Peach,Gold]),7,6)
 for j in range(4):
  p=q-X*.817+Y*(.425+.216*j)
  node(D+'/Tea/Embers/Curl'+str(j),p)
  stroke([p,p+V(.05,.104,.013),p+V(-.078,.238,.05),p+V(.011,.41,.024)],[.008,.034,.029,.004],Mist if j%2 else Flake,8,17)
def kite(p,r,col):
 p=V(p);a=p+Y*r;b=p-Y*r*.83;c=p-X*.654*r;d=p+X*.654*r;v=p+Z*.119
 for e,f,k in [(a,c,col),(c,b,Parch),(b,d,col),(d,a,Milk)]:
  panel([e,f,v],k);panel([e,v,f],k)
  rod(e,f,r*.022,Red,6);rod(e,v,.014,Straw,6)
 rose(v+Z*.01,Z,r*.28,Poppy)
 for s in [-1,1]:
  stroke([b,b+V(s*.13,-.33,.1)*r,b+V(.18+s*.17,-.62,.11)*r,b+V(.27+s*.103,-1,.16)*r],[.032,.052,.038,.012],col,6,13)
def stalls():
 frame((-5.36,0,-11.42))
 h=node(D+'/Cottage',(0,0,0));roof(h,3.53,2.66,3.48,1.7,True)
 box((0,1.6,0),(5.98,3.2,4.16))
 for s in [-1,1]:
  for j in range(14):
   plank((0,.119+.221*j,s*2.02),(5.76,.225,.16),pick([Cedar,Elm,Timber]))
   beam((s*2.89,.119+.221*j,-2.03),(s*2.89,.119+.221*j,2.03),.167,.219,Elm)
  screen((s*1.73,1.73,2.13),1.39,1.34)
  for j in range(6):beam((s*2.94,.4+j*.411,-2),(s*2.94,.4+j*.411,2),.09,.074,Walnut)
 for i in range(7):beam((-.64+i*.212,.016,2.12),(-.64+i*.212,2.58,2.12),.202,.164,Red)
 for y in [.29,1.97,2.47]:plank((0,y,2.24),(1.59,.104,.08),Walnut)
 tor((.39,1.19,2.27),Z,.119,.029,Gold);rose((0,1.77,2.32),Z,.264,Gold)
 rod((-2,3,-.91),(-2,5.61,-.91),.333,Brick,10)
 for y in [5.4,5.65]:rod((-2,y,-.91),(-2,y+.121,-.91),.466,Char,10)
 for s in [-1,1]:
  frame((s*9.64,0,-4 if s<0 else -3.1),-s*pi/2)
  h=node(D+('/Tea' if s<0 else '/Kites'));roof(h,3.08,2.16,3.49,1.04 if s<0 else 1.49,False)
  box((0,1.27,.0),(5.11,2.54,3.14))
  for j in range(14):plank((0,.109+.217*j,-1.5),(5,.225,.164),pick([Cedar,Elm]))
  screen((-.9,1.86,-1.39),2.35,1.51)
  curtain((0,3.14,1.85),Jade if s<0 else Felt)
  plank((-.91,.895,1.12),(2.81,.125,.87),Honey)
  for i in range(19):beam((-2.22+i*.147,0,1.44),(-2.22+i*.147,.875,1.44),.146,.114,Elm,.009)
  for j in [.09,.763]:plank((-.926,j,1.517),(2.83,.086,.08),End)
  if s<0:
   for i in range(7):
    p=V(-1.81+(i%4)*.431,.979,1.31-(i//4)*.339)
    egg(p,(.186,.03,.175),Turq,15)
    rod(p+Y*.032,p+Y*.142,[.079,.132],Sugar,18);rod(p+Y*.141,p+Y*.148,.118,Timber,18);tor(p+Y*.146,Y,.129,.013,Jade,18)
   for x in [-1.86,.06]:
    a=V(x,0,2.36);rod(a,a+Y*.41,.118,Walnut);rod(a+Y*.41,a+Y*.49,.312,Honey,18);box(a+Y*.25,(.535,.5,.535))
   stove()
  else:
   for j in range(3):
    kite((1.47-j*1.49,1.83,.86-j*.53),.855,[Turq,Gold,Poppy][j])
    a=V(-1.99+j*.51,1,1.21)
    rod(a,a+Y*.34,.113,[Poppy,Jade,Parch][j])
    for i in range(6):tor(a+Y*(.04+i*.05),Y,.116,.015,Milk,12,5)
   for j in range(2):
    p=V(-.96+j*2.3,6.83+2.49*j,1.33);gain(2,h+'/Soar'+str(j),p)
    kite(p,1.16,Turq if j else Poppy)
    stroke([(0,3.77,1.4),p*.54+Y*1.15,p],.018,Cream,6)
 frame((0,0,12.32));roof(D+'/Departure',2.68,1.12,4.32,.843,False)
 for s in [-1,1]:
  lamp((1.55*s,3.81,-.9),.225)
  beam((s*2.1,3.71,-.51),(s*1.5,3.71,-.93),.114,.133,End)
 plank((0,3.71,-.74),(1.44,.57,.201),Red)
 plank((0,3.71,-.86),(1.31,.46,.088),Jade)
 rose((0,3.71,-.942),-Z,.207,Milk)
 for j in range(6):
  for s in [-1,1]:egg((s*(.286+j*.055),3.71+.03*sin(j*1.32),-.92),.026,Gold,8)
 frame((-8.51,0,7.62))
 h=node(D+'/Stars');box((0,1,0),(4,2,3.3))
 for i in range(8):
  a=i*pi/4;u=V(cos(a),0,sin(a));beam(u*1.83,u*1.15+Y*2.25,.226,.248,Walnut)
  for y in [.28,1.41,2]:tor(u*(1.83-y*.297)+Y*y,Y,.169,.034,Gold,14)
 for y,c in [(.44,Timber),(1.51,Walnut),(2.06,Bronze)]:tor(Y*y,Y,1.83-y*.29,.12,c,36)
 p=Y*3.82
 for a in [Z,Y+.41*X,Y-.58*Z+X*.43]:tor(p,a,1.826,.081,Brass,56,10)
 for j in range(52):
  a=j*pi/26;w=X*cos(a)+Y*sin(a);rod(p+1.754*w,p+w*(2.08 if j%4==0 else 1.94),.04,Gold,6)
 u=unit(X+.66*Y+.44*Z)
 rod(p-u*1.56,p+u*1.36,[.151,.33],Indigo,24)
 for a in [-1.55,-.81,.83,1.35]:tor(p+u*a,u,.262+.06*a,.064,Brass)
 rod(p+u*1.35,p+u*1.412,.316,Azure,24)
 gain(3,h+'/Asterism',p)
 for j in range(15):
  q=p+V(R(-1.52,1.52),R(-.71,1.93),R(.58,1.94))
  for axis in [X,Y,Z]:egg(q,V(.043,.043,.043)+axis*R(.13,.32),Glow,9)
 frame()

def petals(p,w,r,c):
 x,y,z=basis(w)
 for j in range(5):
  a=j*pi*.4;u=x*sin(a)+y*cos(a);v=x*cos(a)-y*sin(a)
  b=p+u*r*.6+z*r*.21
  q=[p,b+v*r*.36,b+u*r*.42+v*r*.184+z*r*.13,b+u*r*.38+z*r*.12,b+u*r*.43-v*r*.18+z*r*.13,b-v*r*.36]
  panel(q,c);panel(q[::-1],c)
 egg(p+z*r*.19,(r*.19,r*.137,r*.19),Gold,6,3)
def woodline(points,rads):
 m=31;pts=spline(points,m);rad=spline(rads,m);dirs=np.gradient(pts,axis=0);dirs/=np.linalg.norm(dirs,axis=1,keepdims=True);axis=basis(dirs[0])[0]
 rings=[];starts=R(0,pi)
 for i,w in enumerate(dirs):
  axis=unit(axis-w*(w@axis));v=cr(w,axis);a=arc(48)+i*.024
  peaks=1+.075*np.sin(7*a+starts)+.051*np.sin(11*a+.18*i)+.035*np.cos(17*a)
  rings.append(pts[i]+rad[i]*peaks[:,None]*(np.cos(a)[:,None]*axis+np.sin(a)[:,None]*v))
 grid(rings,Bark)
 for j in range(36 if rads[0]>.48 else 13):
  a=random.randrange(48);i=random.randrange(15);k=random.randrange(i+6,31)
  stroke([rings[t][a] for t in range(i,k,2)],[.002,.056*rads[0],.036*rads[0],.001],pick([Crack,Crack,End,Elm]),6,11)
def apricot():
 node(K,(0,0,.66));box((0,1.5,.66),(1.8,3,1.79))
 woodline([(0,-.25,.64),(.21,.61,.64),(.18,1.27,.51),(-.22,2.05,.61),(-.31,2.63,.87),(.16,3.44,.82)],[1.19,.87,.705,.72,.76,.52])
 for i in range(12):
  a=i*pi/6;d=X*cos(a)+Z*sin(a)
  woodline([V(0,1.13,.64),d*.64+V(.18,.42,.61),d*1.13+V(.21,.19,.64),d*1.73+V(0,-.05,.77)],[.31,.335,.196,.017])
 for j in range(4):
  tube([V(.15+.795*cos(a),1.19+j*.076+.11*cos(a),.57+.749*sin(a)) for a in arc(52)],.045,Straw if j%2 else Gold,7)
 for s in [-1,1]:
  a=V(s*2.11,3.42,.14);lamp(a,.207)
  stroke([(0,2.54,.64),a+V(-.35*s,.12,.15),a],[.298,.14,.081],Crack,11,19)
 for j in range(8):
  a=j*pi*.25;w=X*cos(a)+Z*sin(a);q=V(0,0,.67)+w*1.585
  beam(q+Y*.115-cr(Y,w)*.64,q+Y*.115+cr(Y,w)*.64,.238,.23,Slate)
 # low preparation bench with embroidered cloth, pegs, needles & coloured reels
 node(K+'/Outfit',(-1.16,0,-.84));box((-1.21,.45,-.88),(1.51,.9,.73))
 for x in [-1.84,-.58]:
  for z in [-1.08,-.66]:beam((x,0,z),(x,.81,z),.092,.092,End)
 plank((-1.21,.797,-.88),(1.63,.105,.774),Honey)
 plank((-1.32,.864,-.88),(.706,.033,.784),Jade)
 plank((-1.32,.633,-1.26),(.706,.464,.053),Jade)
 rose((-1.32,.61,-1.301),-Z,.175,Poppy)
 for j in range(3):
  p=V(-1.87+j*.169,.86,-.883);rod(p,p+Y*.283,.069,[Red,Turq,Gold][j],14)
  for i in range(2):rod(p+Y*(i*.276),p+Y*(i*.276+.028),.091,Straw,12)
 tor((-.76,1.096,-.812),Z,.267,.026,Gold)
 for k,(basept,end,branch) in enumerate([((-.14,2.71,.76),(-2.92,4.64,.26),(-4.32,5.48,-.64)),((-.24,2.96,.85),(2.57,4.23,.38),(4.04,5.86,-.51)),((-.03,3.02,.82),(.64,5.89,1.17),(-.55,7.77,2.16))],1):
  node(K+'/Bough'+str(k),basept);a=V(basept);b=V(end);c=V(branch)
  woodline([a,(a+b)*.5+V(-.59 if k==1 else .49,-.348,.15),b,(b+c)*.5+V(.19,.26,.13),c],[.531,.422,.294,.203,.089])
  ends=[]
  def sprig(p,v,r,l):
   u=p+v*.46+V(R(-.16,.16),R(-.09,.15),R(-.148,.148));q=p+v
   stroke([p,u,q],[r,.72*r,r*.29],pick([Bark,Crack,End]),8 if l else 6,8)
   if l==0:
    ends.append((u,q));egg(q,.057,Bud,7,4);return
   for s in [-1,1]:
    t=unit(cr(v,Z if abs(unit(v)@Z)<.89 else Y))
    sprig(q,v*R(.51,.84)+V(R(-.315,.36),R(.012,.29),R(-.48,.48))+s*t*R(.27,.51),r*.53,l-1)
  for i in range(11):
   q=b+(c-b)*(i/11);a=i*2.413
   sprig(q,V(1.17*cos(a),R(.18,1.29),1.33*sin(a)),.113,2)
  ice(K+'/Hoar'+str(k),b)
  for u,q in ends:
   egg(u+Y*.055,(.18,.089,.152),Snow,8,5);stroke([u+Y*.05,q+Y*.025],[.052,.028],Ice,5,4)
  gain(k,K+'/Blossom'+str(k),b)
  for u,q in ends:
   for j in range(8):
    p=q+V(R(-.29,.29),R(-.18,.234),R(-.28,.28));h=unit(p-q)
    if j==1:lock(q,p-Y*.19,h,.084,Leaf)
    petals(p,h,R(.114,.235),pick([Petal,Pink,Coral,Petal]))
def edges():
 ice(D+'/Frost',(0,0,0))
 for j in range(230):
  z=R(-14.77,13.44);w=min(12.65,22.6+z,21.7-z)
  x=R(-w,w)
  if abs(x)<3.92 or abs(z+4)<1.36 or (x<-4.31 and z>3) or (x>6 and -5<z<.6):continue
  egg((x,-.061,z),(R(.47,1.48),R(.09,.275),R(.43,1.53)),pick([Snow,Ice,Snow]),13)
 for j in range(14):
  s=(-1)**j
  for i in range(7):egg((s*R(2.43,2.85),.038,R(14.1,17.91)),(.239,.128,.3),Snow,9)
 node(D+'/Planters')
 for x,z in [(-6.4,2.53),(6.64,.87),(4.74,9.34),(-4.7,-6.73),(6.77,-7.8),(8.39,7.63),(-8,-8.4)]:
  p=V(x,0,z);box(p+Y*.32,(1.03,.67,1.03))
  rod(p,p+Y*.63,[.436,.61],Timber,15)
  for r in [.134,.49,.619]:tor(p+Y*r,Y,.444+r*.25,.041,Bronze,16)
  for a in arc(14)[:-1]:
   w=V(cos(a),0,sin(a));beam(p+.446*w,p+.614*w+Y*.65,.079,.083,Elm)
  egg(p+Y*.614,(.57,.093,.57),Bark)
  for j in range(16):
   a=R(0,6.28);w=V(cos(a),0,sin(a));q=p+Y*R(.83,1.25)+w*R(.26,.56)
   lock(p+Y*.58,q,unit(Y+w),.119,pick([Pine,Moss,Jade]))
   if j%4==0:egg(q,.093,Poppy,10)
 node(D+'/Marks')
 for name,p in [('Spawn',(0,.032,-8.42)),('Map',(0,.032,15.16)),('Apricot',(0,.032,-1.91)),('LiPo',(-6.43,0,-4)),('ALing',(6.43,0,-3.31)),('Shuo',(-6.34,0,5.53)),('SpringSeed',(0,1.47,-.39))]:
  node(D+'/Marks/'+name,p)
