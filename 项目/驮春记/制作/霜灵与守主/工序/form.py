import numpy as np, math, random,pickle,sys,os
from math import *
from scipy.interpolate import CubicSpline
from design import names
V=np.asarray; sides=(-1,1); X=(1,0,0);Y=(0,1,0);Z=(0,0,1)
def unit(a):return a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-8)
def bone(n,p,par='Body'):
 global b
 bones[n]=(par,V(p,dtype=float));b=n;return n
def bind(n):
 global b;b=n
def layer(n='BodyArt'):
 global group;group=n
def send(rings,ink,flat=False,custom=None):
 l,n=rings.shape[:2];v=rings.reshape(-1,3)
 # u cross v faces out, endcaps and seam
 a=(np.arange(l-1)[:,None]*n+np.arange(n)).ravel();q=a+1-((a+1)%n==0)*n
 f=np.concatenate([np.stack([a,q,q+n],1),np.stack([a,q+n,a+n],1),np.array([[0,j+1,j] for j in range(1,n-1)]) ,np.array([[(l-1)*n,(l-1)*n+j,(l-1)*n+j+1] for j in range(1,n-1)])])
 uv=V(custom).reshape(-1,2) if custom is not None else np.stack([np.tile(np.linspace(0,1,n),l),np.repeat(np.linspace(0,1,l),n)],1)
 uv=(uv*314+13+V([ink%6,ink//6])*340)/2048
 uv[:,1]=1-uv[:,1]
 if flat:v=v[f.ravel()];uv=uv[f.ravel()];f=np.arange(len(v)).reshape(-1,3)
 if b.endswith('3') and b.startswith(('Hind','Front')) or b.startswith('Foot'):
  v[:,2]=np.maximum(.001,v[:,2]+(.0031 if idx==3 else .002 if idx==2 else .001 if idx==0 else 0))
 parts.setdefault(group,[]).append((b,v.astype('f'),f.astype('i'),uv.astype('f')))
def tube(c,P,R,n=10,d=2,axis=X,flat=False,warp=0,even=False):
 P=V(P,dtype=float);R=V(R,dtype=float)
 if R.ndim==0:R=np.ones(len(P))*R
 if R.ndim==1:R=np.stack((R,R),1)
 if coarse:n=min(n,10);d=1
 if d>1:
  t=np.linspace(0,len(P)-1,d*(len(P)-1)+1)
  P=CubicSpline(np.arange(len(P)),P,bc_type='natural')(t);R=CubicSpline(np.arange(len(R)),R,bc_type='natural')(t)
 R=np.maximum(R,.0004);T=unit(np.gradient(P,axis=0))
 if abs(T[0]@axis)>.96:axis=Z if abs(T[0,2])<.95 else Y
 if even:T[:]=unit(P[-1]-P[0])
 B=unit(np.cross(T,axis));A=unit(np.cross(B,T))
 if np.min(np.sum(A[1:]*A[:-1],1))<.35:
  for i in range(1,len(A)):
   B[i]=unit(np.cross(T[i],A[i-1]));A[i]=np.cross(B[i],T[i])
 t=np.arange(n)*tau/n
 rings=P[:,None,:]+(A[:,None,:]*(R[:,0,None,None]*np.cos(t)[None,:,None])+B[:,None,:]*(R[:,1,None,None]*np.sin(t)[None,:,None]))*(1+warp*np.cos(5*t+np.arange(len(P))[:,None]*.36)[:,:,None])
 send(rings,c,flat)
def egg(c,p,r,n=14,axis=Z,ref=X,warp=0,box=1):
 m=max(n//2,5);m=min(m,6) if coarse else m;t=np.linspace(-1.555,1.555,m+1)
 tube(c,V(p)+np.outer(np.sin(t),unit(V(axis))*r[2]),np.outer(np.cos(t)**box,r[:2]),n,1,ref,warp=warp)
def bud(c,p,q,w,h=None,axis=X,bend=(0,0,0),n=9):
 p=V(p);q=V(q);h=h or w
 tube(c,[p,p*.7+q*.3+V(bend)*.7,p*.35+q*.65+V(bend),q],np.outer([.35,1,.78,.014],[w,h]),n,2,axis)
def ring(c,p,A,B,r,count=32,n=7):
 tube(c,[V(p)+V(A)*cos(t)+V(B)*sin(t) for t in np.linspace(0,tau,count+1)],r,n,1,unit(np.cross(A,B)))
def mirror(P,s):return V(P)*[s,1,1]
def crystal(p,q,r,ax=X):
 p=V(p);q=V(q)
 tube(27,[p,p*.82+q*.18,p*.51+q*.49],[r*.69,r*1.09,r*.86],6,1,ax,True)
 tube(24,[p*.57+q*.43,p*.28+q*.72,q],[r*.93,r*.77,.001],6,1,ax,True)
 tube(26,[p*.21+q*.79,q+unit(q-p)*.012],[r*.597,.001],6,1,ax,True)
def bloom(p,size,axis=(0,1,.28),c=18):
 p=V(p);N=unit(V(axis));U=unit(np.cross(N,Z if abs(N[2])<.9 else Y));W=np.cross(N,U)
 for j in range(5):
  a=tau*j/5;D=U*cos(a)+W*sin(a)
  tube(c,[p,p+size*(.34*D+.09*N),p+size*(.69*D+.15*N),p+size*(.99*D+.32*N)],size*np.outer([.19,.39,.41,.12],[1,.28]),8,2,np.cross(N,D))
 egg(15,p+N*size*.18,[size*.27]*3,9)
 for j in range(6):
  a=tau*j/6;D=U*cos(a)+W*sin(a);q=p+size*(D*.39+N*.41)
  tube(16,[p,q],size*.024,5,1);egg(16,q,[size*.063]*3,6)
def knot(p,r):
 x,y,z=p
 for j in range(2):
  ring(12 if j==0 else 15,(x,y+.006*j,z),[r*(1-j*.24),0,0],[0,0,r*(1-j*.24)],r*(.25-j*.14),26)
 egg(30,(x,y,z),(r*.61,r*.31,r*.61),14)
 for s in sides:
  bud(12,(x+s*r*.54,y-.008,z-r*.5),(x+s*r*1.46,y-.018,z-r*2.33),r*.32,r*.14,bend=(s*r*.25,0,0))
def eye(p,s,r,angle=.45):
 N=V([s*sin(angle),cos(angle),.05]);U=V([s*cos(angle),-sin(angle),0]);p=V(p)
 def pt(x,y,z):return p+r*(U*x+N*y+V(Z)*z)
 for c,y,u,w,v in [(10,0,1.17,1.13,.39),(17,.15,1.04,.96,.38),(8,.27,.87,.965,.35),(15,.37,.75,.86,.293),(0,.485,.645,.727,.24)]:
  egg(c,pt(-.05,y,-.025),(u*r,w*r,v*r),20,N,U)
 egg(17,pt(-.31,.715,.34),[r*.218]*3,11)
 egg(16,pt(.29,.682,-.31),[r*.096]*3,9)
 tube(10,[pt(-1,.32,.11),pt(-.47,.45,.84),pt(.29,.47,1),pt(.94,.35,.59),pt(1.5,.07,.76)],V([.05,.166,.187,.19,.012])*r,9,3,Z)
 tube(8,[pt(-.87,.25,-.56),pt(0,.36,-1),pt(.86,.22,-.71)],V([.04,.105,.02])*r,8,3)
def run(i):
 global parts,bones,b,coarse,idx,limbs
 coarse='block' in sys.argv;idx=i;random.seed(643+i);parts={};bones={};limbs={};layer()
 bone('Impact',(0,0,0),None);bone('Pivot',(0,0,0),'Impact')
 bone('Body',(0,0,[.45,.76,.51,.81,1.17,1.38][i]),'Pivot')
 if i in (2,3,5):beast(i)
 elif i==4:kite()
 else:fae(i)
 bone('FX_Hit',bones['Body'][1]+[0,.18,.05])
 bone('FX_Cast',bones['Head'][1]+[0,[.54,.38,.44,.675,.55,.51][i],0],'Head')
 print(names[i],sum(len(f) for li in parts.values() for _,v,f,u in li),len(bones))
 if 'ink' in sys.argv:return
 with open('源件/'+names[i]+'.meshdata','wb') as file:pickle.dump((parts,bones,limbs),file,protocol=4)

def leg(i,s,f):
 d=i==5;k=i==3;name=('Front' if f>0 else 'Hind')+('L' if s<0 else 'R')
 x=s*(.245 if d else .368 if k else .236); y=f*(.49 if d else .625 if k else .39);z=bones['Body'][1][2]
 # scapula/stifle, hock and pastern, loaded toes
 a=V([x,y,z]); q=V([x,y-f*(.12 if d else z*.165),z*.738]);j=V([x,y+f*z*(.016 if f>0 else .091),z*.393]);h=V([x,y-.024,z*.153]);t=V([x,y+.034,0])
 pts=[a,q,j,h,t];limbs[name]=pts
 r=.168 if d else (.226 if k else .145)
 for m,(p,end) in enumerate(zip(pts,pts[1:])):
  bone(name+str(m),p,'Pivot')
  if m==0:
   w=r*(1.11 if f<0 else .89)
   tube(6 if d else 1 if not k else 8,[p+[0,-f*.056,z*.176],p+[0,-f*.043,z*.118],p,p*.42+end*.58,end,end+[0,0,-z*.048]],np.outer([.19,.8,1.03,.99,.71,.28],[w,w*1.39]),22,3,even=True)
  if m==1:
   tube(6 if d else 8 if k else 32,[p+[0,0,z*.094],p,p*.44+end*.56,end,end-[0,0,.033]],np.outer([.48,.76,.49 if d else .69,.394 if d else .65,.21],[r,r*1.12]),18,3,even=True)
   if not coarse:
    for l in range(4):
     o=V([s*r*.47,(l-1.5)*r*.33,0])
     bud(7 if d else 9 if k else 1,p+o*.82+[0,0,r*.48],p*.3+end*.7+o+[s*.017,-r*.21,.03],r*.243,r*.20,Y,(s*r*.17,0,0))
  if m==2:
   R=r*(.359 if d else .658)
   tube(9 if d else 8 if k else 0,[p+[0,0,.081],p,p*.61+end*.39,p*.19+end*.81,end,end-[0,0,z*.018]],np.outer([.51,1.18,.81,.85,1.07,.7],[R,R*1.13]),18,3,even=True)
   if not coarse:
    for l,c in [(0,15),(1,12),(2,16)]:
     o=p*.27+end*.73+[0,0,l*R*.22];ring(c,o,[R*.95,0,0],[0,R*1.09,0],R*(.145 if l!=1 else .22),20)
    if d:bud(10,end+[0,-.042,.055],end+[0,-.096,-.036],.027)
  if m==3:
   if d:
    tube(9,[p+[0,0,.031],p,p+[0,.039,-.078],p+[0,.064,-.117]],[.032,.063,.049,.063],16,2)
    for l in sides:
     tube(10,[[x+l*.044,y+.092,.001],[x+l*.044,y+.092,.029],[x+l*.038,y+.069,.079],[x+l*.032,y+.035,.12]],[(.041,.102),(.044,.101),(.038,.084),(.028,.046)],16,3,even=True)
     if not coarse:bud(34,(x+l*.054,y+.176,.027),(x+l*.046,y+.103,.095),.008,.006)
   else:
    egg(5 if k else 1,[x,y+.043,r*.55],[r*.93,r*1.24,r*.563],20,box=.76)
    for l in (-1,0,1):
     o=V([x+r*.565*l,y+r*(1.05-.14*abs(l)),.46*r])
     egg(5 if k else 32,o,[r*.4,r*.581,r*.46],16,box=.81)
     bud(9 if k else 11,o+[0,.27*r,0],o+[0,r*.85,-.29*r],r*.159,r*.14,bend=(0,0,r*.05))
def beast(i):
 d=i==5;k=i==3; z=bones['Body'][1][2];R=1.55 if k else 1
 for s in sides:
  for f in sides:leg(i,s,f)
 bind('Body')
 P=[[-.86,.04,.045,.06],[-.745,.03,.245,.28],[-.49,.033,.344,.39],[-.22,.022,.32,.33],[.14,-.013,.374,.411],[.41,.025,.349,.45],[.642,.049,.274,.338],[.72,.063,.093,.139]]
 tube(6 if d else 8 if k else 1,[(0,y*R,z+h*R) for y,h,a,w in P],[(a*R*(1 if d else 1.18),w*R*(1 if d else .84)) for y,h,a,w in P],36,4,even=True)
 if d:
  tube(6,[(0,.29,1.42),(0,.479,1.56),(0,.594,1.78),(0,.657,1.97),(0,.735,2.18)],[(.32,.34),(.303,.314),(.243,.266),(.189,.211),(.179,.195)],28,4)
  tube(5,[(0,.61,1.238),(0,.738,1.46),(0,.806,1.68),(0,.833,1.916),(0,.85,2.06)],[(.054,.07),(.177,.092),(.141,.076),(.126,.059),(.087,.047)],22,3)
 bone('Tail',(0,-.65*R,z+.16*R))
 if k:
  tube(8,[(0,-1,.96),(0,-1.36,1.05),(0,-1.55,1.44),(0,-1.35,1.73),(0,-1.13,1.59),(0,-1.23,1.37)],[.162,.19,.223,.227,.16,.044],24,4)
 elif d:bud(5,(0,-.644,1.45),(0,-1.058,1.7),.147,.109,bend=(0,-.034,.113),n=18)
 else:tube(32,[(0,-.58,.66),(.08,-.91,.6),(.19,-1,.41),(.29,-1.1,.39)],[.12,.147,.125,.026],16,3)
 bone('Head',(0,.718 if d else .45*R,2.104 if d else z+.127*R))
 a=bones['Head'][1];p=lambda x,y,w:a+V([x,y,w])*R
 if d:
  tube(7,[p(0,y,h) for y,h in [(-.206,.04),(-.126,.063),(.019,.061),(.17,.017),(.256,-.042),(.365,-.114),(.46,-.122)]],[(.1,.128),(.237,.249),(.29,.3),(.247,.243),(.176,.162),(.135,.114),(.092,.076)],32,4,even=True)
  tube(5,[p(0,.072,-.078),p(0,.165,-.166),p(0,.29,-.181),p(0,.398,-.172),p(0,.463,-.159)],[(.174,.127),(.174,.093),(.14,.078),(.12,.063),(.071,.032)],24,3,even=True)
  egg(10,p(0,.439,-.094),(.117,.077,.069),24,box=.76)
 else:
  tube(5,[p(0,y,w) for y,w in [(-.29,.074),(-.17,.078),(.058,.065),(.225,.026),(.32,-.04),(.417,-.08)]],V([(.17,.159),(.346,.293),(.374,.33),(.31,.249),(.211,.151),(.112,.073)])*R,32,4,even=True)
  for s in sides:
   egg(5,p(.091*s,.344,-.065),V([.138,.132,.104])*R,20)
   if not k:tube(0,[p(s*x,y,w) for x,y,w in [(.21,-.111,.316),(.224,.105,.303),(.197,.264,.124),(.193,.275,.017),(.215,.201,-.141)]],[(.061,.05),(.091,.059),(.103,.061),(.081,.071),(.03,.028)],16,3)
  egg(10,p(0,.451,-.011),V([.106,.07,.069])*R,22,box=.71)
 for s in sides:
  bone('Ear'+str(s),p(s*.19,-.048,.183),'Head')
  u=p(.19*s,-.065,.176);v=p(s*(.645 if d else .446),-.21,.372 if d else .472)
  tube(6 if d else 9 if k else 0,[u,u*.68+v*.32,u*.36+v*.64,v],np.outer([.046,.111,.095,.007 if d else .032],[R,R*.628]),20,4,Z)
  if not coarse:
   bud(18 if d else 14,u+[0,.046*R,0],v+[0,.012,-.02],.074*R,.032*R,Z,(0,.043*R,0),16)
   for l in (-1,0,1):
    bud(5,u+[0,.058*R,.021*l],u+[s*R*(.14-.035*abs(l)),.113*R,.05*l+.058],.022,.019,Z,(0,.014,0))
  bind('Head')
  if not coarse:
   eye(p(s*(.217 if d else .194),.187 if d else .277 if k else .33,.067),s,(.063 if d else .077 if k else .07)*R,.86 if d else .55)
   tube(5 if not k else 6,[p(s*x,y,w) for x,y,w in [(.112,.262,.135),(.186,.217 if d else .278 if k else .316,.186),(.273,.115 if d else .193,.19),(.323,.079,.239)]],V([.008,.034,.029,.002])*R,12,3)
   tube(9,[p(s*x,y,w-.095*(1 if d else 0)) for x,y,w in [(0,.474,-.074),(.074,.453,-.092),(.16 if not d else .132,.388 if not d else .32,-.085),(.178 if not d else .145,.366 if not d else .31,-.059)]],V([.005,.009,.006,.001])*R,7,3)
   egg(0,p(.055*s,.493,-.092 if d else -.01),V([.022,.017,.023])*R,10)
   for l in range(3):
    bud(14 if d else 6,p(s*(.258+.015*l),.153 if d else .211,.002-.033*l),p(s*(.3+.01*l),.086 if d else .176,.024-.035*l),.011*R,.012*R,Z)
 if d:deer()
 elif k:dog()
 else:badger()
def deer():
 for s in sides:
  bind('Head')
  layer()
  u=mirror([[.122,.706,2.345],[.164,.697,2.436],[.219,.607,2.551],[.32,.54,2.737],[.556,.425,2.846],[.733,.415,2.948],[.845,.32,3.132],[.858,.236,3.294],[.984,.191,3.434]],s)
  r=[.106,.097,.082,.078,.064,.052,.043,.022,.004]
  def branch(p,r):
   tube(9,p,r,16,4,Y,warp=.067)
   if not coarse:
    for j in range(5):
     along=unit(np.gradient(p,axis=0));f=unit(np.cross(along,Y));g=np.cross(f,along);theta=j*1.257+np.arange(len(p))*.29
     strip=p+(np.cos(theta)[:,None]*f+np.sin(theta)[:,None]*g)*V(r)[:,None]*.944
     tube([11,34,33][j%3],strip,V(r)*.119,6,3)
  branch(u,r)
  for l in range(3):
   ring(34 if l!=1 else 15,u[1]+[s*.009*l,-.009*l,.023*l],[.094*s,0,-.033],[0,.089,.026],.017-l*.002)
  forks=[([u[2],[s*.24,.782,2.722],[s*.188,.83,2.85],[s*.23,.895,2.948]],[.063,.043,.027,.003]),
   ([u[4],[s*.498,.399,3.012],[s*.483,.51,3.189],[s*.377,.54,3.282],[s*.331,.518,3.415]],[.051,.042,.034,.021,.002]),
   ([u[5],[s*.931,.465,2.994],[s*1.091,.43,3.145],[s*1.18,.404,3.17]],[.045,.03,.017,.002]),
   ([u[6],[s*.734,.251,3.253],[s*.682,.295,3.427]],[.035,.026,.003])]
  forks=[(V(P),R) for P,R in forks]
  for P,R in forks:branch(P,R)
  if not coarse:
   for p in [u[3],u[6],forks[0][0][1],forks[2][0][1],forks[1][0][2],u[7]]:
    bud(30,p,p+[.093*s,.013,.098],.041,.018,Y)
    egg(19,p+[s*.017,.046,.038],[.045,.038,.053],12)
   for p in [u[4],u[7],forks[0][0][-1],forks[2][0][1],forks[1][0][2]]:
    tube(9,[p,p+[0,.057,.027]],[.023,.011]);bloom(p+[0,.042,.02],.087,(s*.18,1,.25))
   layer('Spring')
   for P,R in forks:bloom(V(P[-1]),.114,(s*.18,1,.5),13)
  layer('AntlerFrost')
  for P,R in [(u,r)]+forks:
   P=V(P);tube(35,P,V(R)*1.185,8,3,Y,True,warp=.084)
   for l in range(len(P)-1):
    if l%2==0:
     p=V(P[l]);crystal(p,p+[s*.083,.016,.121],R[l]*.66)
  for p in [u[4],u[6],u[3]]:crystal(p,p+[0,-.06,-.25],.042)
  layer('Cracked')
  for P,R in [(u,r)]+forks:
   for l in range(len(P)-1):
    p,q=V(P[l]),V(P[l+1])
    tube(24 if l%2 else 27,[p*.88+q*.12,p*.57+q*.43,p*.21+q*.79],V([R[l]*1.29,R[l]*1.39,R[l+1]*1.19]),7,2,Y,True)
    crystal((p+q)/2,(p+q)/2+[s*.169,.083,.103],R[l]*.88)
    tube(16,[p+[0,R[l],0],p*.865+q*.135+[s*.044,R[l]*1.1,0],p*.82+q*.18+[s*.064,0,0]],[.009,.012,.006],6)
  bind('Body');layer()
  if not coarse:
   for j in range(11):
    z=1.275+j*.076;y=.625+(.17*sin((z-1.16)*3.04));x=.143+.082*cos((z-1.27)*4)
    bud(5 if j%3 else 14,[s*x*.78,y-.049,z],[s*(x+.04),y-.045,z-.146],.067,.036,Y,(s*.048,.018,0),12)
   for j in range(9):
    p=V([s*.092,.27+.033*j,1.712+.05*j])
    bud(8,p,p+[s*.024,-.17,-.035],.067,.038,Z,(0,-.011,.06))
   for j in range(3):
    for l in range(7):
     y=-.585+.127*l+j*.032;z=1.56+.057*sin(y*6)-.082*j
     rad=.327+.042*cos(7*y)
     x=rad*sqrt(max(.16,1-((z-1.393)/.395)**2))
     egg(5 if j<2 else 7,(s*(x-.008),y,z),(.046,.034,.045-j*.006),10,X)
  if not coarse:
   # tapered guard hairs from the brisket and flank, short rows along the natural slope
   for j in range(18):
    a=j*.261; x=.14+.066*cos(a);y=.705-.095*sin(a);z=1.366+j*.029
    bud([5,14,7][j%3],[s*(x-.064),y-.037,z],[s*(x+.067),y-.112,z-.125],.034,.016,Y,(s*.032,.007,0),9)
   for j in range(13):
    y=.67-j*.083
    p=V([s*.27,y,1.46+.095*sin(y*5)])
    bud(7,p,p+[s*.082,-.105,-.125],.034,.018,Y,(s*.045,.012,.018))
  for l in range(4):
   layer('Shell_'+str(l+1));y=-.585+l*.293
   x=s*.242
   tube(27,[(x,y-.191,1.56),(x,y-.046,1.64),(x,y+.129,1.617)],[(.126,.056),(.198,.119),(.139,.081)],9,2,(s*.67,0,-.78),True)
   for j in range(3):
    p=V([x+s*.062*(j-1),y,1.72-.067*j])
    crystal(p,p+[s*(.083+j*.043),-.205,.237-.079*j+.061*l+.078*cos(3*l+j)],.094)
  layer()
  if not coarse:
   P=mirror([[.18,-.692,1.685],[.211,-.481,1.735],[.168,-.196,1.684],[.157,.035,1.743],[.18,.331,1.786]],s)
   tube(9,P,.019,9,3)
   for j,p in enumerate(P):
    bud(30,p,p+[.079*s,.095,.035],.039,.013,Z)
    if j!=2:bloom(p+[.011*s,0,.014],.068,(s*.81,0,.65))
 bind('Body')
 if not coarse:
  for j,c in enumerate([15,12,12,12,16]):
   ring(c,(0,.527+j*.017,1.694+j*.027),(.297-.009*j,0,0),(0,.292-.008*j,-.129),.029,44)
  for t in np.linspace(.05,6.2,46):
   tube(16,[(.31*cos(u),.57+.307*sin(u),1.756-.13*sin(u)) for u in (t,t+.067)],.006,6,1)
  knot((0,.858,1.635),.099)
  bind('Head')
  for j in range(5):
   bud(5,p:=(.032*(j-2),.783,2.366),(p[0]*1.42,1.003-.017*abs(j-2),2.22+.047*abs(j-2)),.054,.032,X,(.017,.042,.034),13)
  bloom((0,.918,2.31),.091)
def dog():
 bind('Body')
 # packed woven pad and braided stone lashings
 egg(12,(0,-.283,1.284),(.712,.955,.207),32,box=.65)
 for j in range(3):ring([15,11,16][j],(0,-.283,1.26+.047*j),(.715,0,0),(0,.933,0),.023,44)
 for s in sides:
  for j in range(3):
   p=V([s*.285,-.868+j*.51,1.46+.035*j])
   egg([21,20,23][j],p,(.367,.365,.268 if j==1 else .225),26,axis=(s*.18,.16,1),warp=.044,box=.791)
   if not coarse:
    for l in range(2):ring(22,p+[0,0,l*.038],(.34,0,.054*s),(0,.34,-.038),.014 if l==0 else .007)
  if not coarse:
   for j in range(3):
    P=mirror([[.527,-.918,.926],[.679,-.83,1.238],[.732,-.502,1.425],[.601,-.374,1.644],[.32,-.307,1.793],[.01,-.27,1.621]],s)
    t=np.linspace(0,len(P)-1,120);base=CubicSpline(np.arange(len(P)),P)(t)
    tube(11 if j==0 else 15,base+np.stack((np.sin(t*19+j*2.094)*.021,np.cos(t*19+j*2.094)*.024,np.sin(t*19+j*2.094)*.017),1),.021,6,1)
   for j in range(13):
    y=-1.07+j*.119;x=.574*sqrt(max(.16,1-((y+.263)/1.141)**2))
    bud([6,8,11][j%3],[s*(x-.081),y,1.184],[s*(x+.134),y-.209,.831+.069*cos(j*2)],.147,.062,Y,(s*.132,0,.017),11)
   for l in range(3):
    p=V([s*.304,-.849+.492*l,1.686+.041*l])
    bloom(p,.106,(s*.37,0,1),18)
    for sx in [-1,1]:bud(30,p,p+[s*.113,sx*.106,0],.054,.018,Y,(0,0,.033))
   for j in range(18):
    y=-1.07+j*.081;x=.707*sqrt(max(.06,1-((y+.283)/.941)**2))
    bud([8,11,7][j%3],[s*(x-.068),y,1.172],[s*(x+.059),y-.059,1.405-.031*sin(4*j)],.061,.038,Y,(s*.048,.018,0),10)
  for j in range(2):
   layer('Shell_'+str(1+j));y=-.87+j*.675
   egg(27,[s*.282,y,1.676],(.36,.49,.158),13,axis=(s*.127,.12,1),warp=.103)
   for l in range(5):
    p=V([s*(.125+l*.106),y-.098+.063*l,1.704-.013*l])
    crystal(p,p+[s*(.067+l*.049),-.25,.397-l*.056+.106*cos(l*3)],.151-.01*l)
  layer(); bind('Head')
  for j in range(9):
   a=j*.357;x=.578*sin(a);z=.586*cos(a)
   p=V([s*x,.678,1.078+z]);r=.196+.031*sin(4*a)
   egg(6 if j%2 else 11,p,[r,r*1.27,r*1.15],18,axis=(s*.59*sin(a),-.33,.59*cos(a)),warp=.053)
   if not coarse:
    t=np.linspace(0,2.32*pi,37);w=np.linspace(.02,.193,len(t))
    tube(7,[p+[s*u*cos(a+v),.249-.073*(v/6)**2,u*sin(a+v)] for u,v in zip(w,t)],np.linspace(.017,.042,len(t)),8,1,Y)
    bud(6,p,p+[s*.207,-.114,.161*cos(a)-.18],.126,.078,Y,(s*.107,0,.037))
  bind('Body')
 if not coarse:
  ring(12,(0,.497,.904),(.728,0,0),(0,.205,-.399),.079,42)
  knot((0,.832,.638),.127);egg(15,(0,.871,.467),(.113,.11,.106),20)
  ring(11,(0,.871,.454),(.112,0,0),(0,.115,0),.014)
  bind('Head')
  for s in sides:
   tube(5,mirror([[.088,1.35,.873],[.253,1.348,.825],[.435,1.246,.85],[.55,1.107,.972],[.53,1.09,1.05]],s),[.032,.061,.049,.029,.002],13,4)
  bloom((0,1.035,1.414),.14,(0,.75,.64))
  layer('Spring')
  for s in sides:bloom((.663*s,.879,1.356),.19,(s*.39,1,.47))
 layer()
def badger():
 bind('Body')
 for j in range(5):
  y=-.604+j*.227
  tube(2,[(0,y-.148,.672),(0,y-.076,.687),(0,y+.104,.637)],[(.36,.238),(.438,.306),(.357,.294)],22,3)
  if not coarse:
   ring(15,(0,y-.063,.695),(.436,0,0),(0,0,.307),.012,28)
   for s in sides:bud(3,[s*.304,y,.86],[s*.493,y-.144,.561],.077,.039,Y,(s*.083,0,0))
  if j in (1,3) and not coarse:
   bloom([0,y,.991],.067,(0,0,1))
  layer('Shell_1')
  for s in sides:crystal([s*.18,y,.873],[s*.39,y-.201,1.174+.076*cos(j)],.134)
  layer()
 if not coarse:knot((0,.73,.325),.064)
exec(open(os.path.join(os.path.dirname(__file__),'silks.py'),encoding='utf8').read())
if __name__=='__main__':
 for i in range(6):run(i)







