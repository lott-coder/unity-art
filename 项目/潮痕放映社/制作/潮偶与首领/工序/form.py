from math import *
import numpy as np, json,sys,pickle
from pathlib import Path
base=Path(__file__).resolve().parent.parent
a=np.array
X,Y,Z=np.eye(3)
O=X*0
T=2*pi
def unit(v):return v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-12)
def mix(x,y,k):return x*(1-k)+y*k
def crv(kn,n):
 p=a(kn,dtype=float);x=np.linspace(0,len(p)-1,n);i=np.minimum(x.astype(int),len(p)-2);t=(x-i)[:,None];u=1-t
 b=p[i];c=p[i+1];m=(c-p[np.maximum(i-1,0)])/2;r=(p[np.minimum(i+2,len(p)-1)]-b)/2
 return b*u*u*(1+2*t)+c*t*t*(1+2*u)+t*u*(u*m-t*r)
def ring(v):return np.stack([np.cos(v),np.sin(v)],-1)
class Geo:
 def __init__(self,key,h):
  self.key=key; self.h=h; self.bones={};self.chunks=[];self.bone('Base',O,None)
 def bone(self,b,c,parent='Base'):
  assert parent in self.bones or not parent
  self.bones[b]=(a(c,dtype=float),parent)
  return b
 def grid(self,b,col,p,wrap=True,caps=False,reverse=False,wt=None,uv=None):
  p=a(p);r,n,d=p.shape
  fi=np.arange(r*n,dtype=np.int32).reshape(r,n)
  j=np.roll(fi,-1,1);l=n if wrap else n-1
  f=np.stack((fi[:-1],j[:-1],j[1:],fi[1:]),-1)[:,:l].reshape(-1,4)
  s,t=np.meshgrid(np.linspace(0,1,l+1),np.linspace(0,1,r));v=np.stack([s,t],-1)
  u=np.stack([v[:-1,:-1],v[:-1,1:],v[1:,1:],v[1:,:-1]],2).reshape(-1,4,2)
  if uv is not None:u=uv(u)
  if isinstance(col,str):cols=[col]*len(f)
  else:cols=[col(i,j) for i in range(r-1) for j in range(l)]
  if reverse:f=f[:,::-1];u=u[:,::-1]
  wts=[{b:1.} if wt is None else wt(i/(r-1),j/n,p[i,j]) for i in range(r) for j in range(n)]
  ends=[[list(fi[0,::-1]),list(fi[-1])][i][::(-1 if reverse else 1)] for i in range(2)] if caps else []
  self.chunks.append((p.reshape(-1,3),f,u,cols,ends,wts))
  return p
 def sweep(self,b,col,kn,side=X,n=12,m=None,wt=None,ang=0):
  # loft swept on the local tangent frame 
  k=[list(q[:3])+[q[3],q[-1]] for q in kn];p=crv(k,m or len(k));c=p[:,:3]
  t=unit(np.gradient(c,axis=0));u=unit(np.cross(t,side))
  if np.min(np.linalg.norm(u,axis=1))<.8:u=unit(np.cross(t,Y if abs(t[0,1])<.8 else Z))
  v=unit(np.cross(u,t));ph=np.arange(n)*T/n+ang
  pts=c[:,None,:]+(v*np.maximum(.00065,p[:,3,None]))[:,None,:]*np.cos(ph)[None,:,None]+(u*np.maximum(.00065,p[:,4,None]))[:,None,:]*np.sin(ph)[None,:,None]
  return self.grid(b,col,pts,True,True,wt=wt)
 def line(self,b,col,path,r=.01,n=8,m=None,side=None,wt=None):
  if side is None:
   t=unit(np.diff(a(path),axis=0));side=np.eye(3)[np.argmax(np.min(1-abs(t),axis=0))]
  return self.sweep(b,col,[(*p,r) for p in path],side,n,m,wt)
 def oval(self,b,col,c,ra,n=20,m=13,axis=Z,ref=X,wt=None):
  c=a(c);x,y,z=ra if hasattr(ra,'__len__') else (ra,ra,ra)
  k=np.linspace(-1.54,1.54,m)[:,None,None];s=(np.arange(n)*T/n)[None,:,None];u=unit(np.cross(axis,ref));v=np.cross(u,axis)
  return self.grid(b,col,c+z*np.sin(k)*axis+np.cos(k)*(x*v*np.cos(s)+y*u*np.sin(s)),True,True,wt=wt)
 def tor(self,b,col,c,axis,r,d,n=32,l=8,ref=None):
  axis=unit(a(axis));v=unit(np.cross(axis,ref if ref is not None else np.eye(3)[np.argmin(abs(axis))]));u=np.cross(v,axis)
  t=np.linspace(0,T,n+1)[:,None,None];s=(np.arange(l)*T/l)[None,:,None]
  return self.grid(b,col,a(c)+(np.cos(t)*u+np.sin(t)*v)*(r+d*np.cos(s))+axis*d*np.sin(s),True,False,True)
 def tube(self,b,col,c,axis,r,d,n=24):
  ax=unit(a(axis));q=a(c);return self.sweep(b,col,[(*(q+ax*d*t),r*w) for t,w in [(-.5,.92),(-.4,1),(.4,1),(.5,.92)]],side=np.eye(3)[np.argmin(abs(ax))],n=n)
 def skin(self,b,col,pts,th=.008,wt=None,rim='ink',uv=None):
  p=a(pts);v=unit(np.cross(np.gradient(p,axis=1),np.gradient(p,axis=0)))*th*.5
  self.grid(b,col,p+v,False,wt=wt,uv=uv);self.grid(b,col,p-v,False,reverse=True,wt=wt,uv=uv)
  for x,y in [(p[0],v[0]),(p[:,-1],v[:,-1]),(p[-1,::-1],v[-1,::-1]),(p[::-1,0],v[::-1,0])]:
   self.grid(b,rim,[x-y,x+y],False,wt=wt)
 def pin(self,b,c,r,axis=-Y):
  self.oval(b,'ink',c,r,14,8);self.tube(b,'gold',a(c)+axis*r*.65,axis,r*.84,r*.66,16);self.tor(b,'brass',a(c)+axis*r,axis,r*.66,r*.11,16,6)
  self.oval(b,'sun',a(c)+axis*r,(r*.37,r*.37,r*.16),12,7,axis=axis,ref=np.eye(3)[np.argmin(abs(axis))])
def lerpweights(names,u):
 u=min(max(0.,u),len(names)-1.000001);i=int(u);t=u-i
 return {names[i]:1.-t,names[i+1]:t}
ids=['TicketGull','ReelCrab','LampJelly','TicketMaster','ScreenWhale']
heights=[1.42,1.46,1.78,2.93,3.0]
def build(i,fine):
 g=Geo(ids[i],heights[i]);[gull,crab,jelly,master,whale][i](g,fine);return g
def body(g,b,c,kn,n=32,m=20,wt=None):
 z,y,x,d=crv(kn,m).T[:,:,None];t=np.arange(n)[None,:]*T/n
 return g.grid(b,c,np.stack([x*np.cos(t),y+d*np.sin(t),z+0*t],-1),True,True,wt=wt)
def sides():
 return ((-1,'R'),(1,'L'))
def flag(g,b,col,p,q,width,across,curl=.04,wt=None,flip=False):
 p=a(p);q=a(q);f=unit(a(across));s=np.linspace(-1,1,13)[None,:,None];t=np.linspace(0,1,10)[:,None,None]
 d=unit(np.cross(f,q-p))
 pts=p+(q-p)*(t-.019*(np.arange(13)[None,:,None]%2)*t**12)+f*width*s*(.8+.2*t)+d*(curl*np.sin(t*3.45)+.012*s*s)
 g.skin(b,col,pts,.009,wt,uv=(lambda u: np.stack([1-u[...,0],u[...,1]],-1)) if flip else None)
 return pts
def glowdrop(g,b,p,r):
 g.sweep(b,'sea',[(*a(p),r*.12),(*(a(p)-Z*r*2),r),(*(a(p)-Z*r*3),r*.13)],n=9,m=7)
def store(g):
 print(g.key,len(g.bones),sum(len(chunk[0]) for chunk in g.chunks))
 with open(base/'校验'/(g.key+'.dat'),'wb') as f:pickle.dump((g.key,g.h,g.bones,g.chunks),f)


def face(g,b,y,z,w,h,beak,chief=False):
 g.oval(b,'ivory',(0,y,z),(w,w*.98,h),32,18)
 col='milk' if chief else 'gold'
 g.sweep(b,col,[(0,y-w*.37,z+.023,w*.88,.079),(0,y-w,z+.006,w*.65,.069),(0,y-beak*.73,z-.009,w*.35,.044),(0,y-beak*.94,z-.036,w*.16,.025),(0,y-beak,z-(.153 if chief else .103),.002,.002)],n=21,m=16)
 for s,k in sides():
  f=unit(a((s*.72,-.69,0)));v=a((.69,.72*s,0))
  c=a((0,y,z+.023))+f*w*.89
  g.oval(b,'ink',c,(w*.62,.045,h*.43),24,11,ref=v)
  e=c+f*.044
  g.oval(b,'amber',e,(.037,.011,.041),16,10,ref=v)
  g.oval(b,'shine',e+f*.009,(.014,.008,.033),12,8,ref=v)
  g.sweep(b,'brass' if chief else 'milk',[(s*w*.31,y-w*1.03,z+.036,.008),(s*w*.98,y-w*.70,z+.094,.017),(s*w*1.25,y+.038,z+.115,.002)],Z,9,10)
  g.line(b,'ink',[(s*w*.78,y-w*.45,z-.026),(s*w*.47,y-w*1.2,z-.038),(s*.027,y-beak*.92,z-.055),(0,y-beak,z-(.153 if chief else .1))],.007,m=12)
  for i in range(3):
   g.sweep(b,'navy' if chief else ('ivory' if i%2==0 else 'milk'),[(s*w*.6,y,z+.06-i*.055,.071,.047),(s*w*(1.26-i*.15),y+.14,z+.035-i*.062,.082,.035),(s*w*(1.49-i*.065),y+.27,z+.06-i*.06,.045,.032),(s*w*(1.6-i*.14),y+.36-i*.03,z+(.156 if not chief else -.06)-i*.082,.001,.001)],X,12,12)
def gull(g,d):
 b=g.bone('Breast',(0,0,.895));head=g.bone('Head',(0,-.118,1.09),b)
 body(g,b,'ivory',[(.57,.18,.019,.01),(.659,.11,.126,.19),(.83,.0,.213,.26),(.98,-.056,.188,.214),(1.145,-.14,.113,.118),(1.22,-.19,.112,.129)])
 g.oval(head,'milk',(0,-.205,1.285),(.165,.165,.162)) if not d else face(g,head,-.205,1.285,.164,.16,.425)
 jaw=g.bone('Mandible',(0,-.32,1.244),head)
 g.sweep(jaw,'rust',[(0,-.29,1.235,.092,.034),(0,-.425,1.191,.062,.023),(0,-.535,1.145,.008,.005)],n=16,m=10)
 g.bone('FX_Cast',(0,-.634,1.2),head);g.bone('FX_Hit',(0,-.292,.9),b)
 tail=g.bone('Rudder',(0,.165,.683),b)
 for i in range(-3,4):
  x=i*.064
  g.sweep(tail,'navy' if abs(i)==2 else 'ivory',[(x*.32,.132,.735,.047,.034),(x*.5,.304,.502,.086,.038),(x,.644-abs(x)*.77,.163+abs(x)*1.1,.069,.023),(x*1.11,.771-abs(x)*.844,.109+abs(x),.002,.002)],X,10,12)
 g.tor(b,'rust',(0,-.137,1.075),unit(a([0,-.3,1])),.143,.054)
 for s,k in sides():
  j=g.bone('Wing'+k,(s*.18,0,.926),b)
  t=g.bone('Fan'+k,(s*.422,0,1.106),j)
  g.sweep(j,'milk',[(s*.167,0,.906,.048),(s*.308,.01,.965,.041),(s*.433,0,1.112,.051)],Y,12,8)
  for i in range(6):
   u=i/5;ang=radians(20-i*13.6);p=(s*(.4-u*.19),.016+u*.19,1.086-u*.213)
   q=(s*(1.046-.53*u**2),.467-.21*u,1.399-u*.76)
   flag(g,t,'t'+str(i) if d else ('milk' if i%2==0 else 'ivory'),p,q,.109,(-s*sin(ang),0,cos(ang)),.05*s,flip=s<0)
  g.pin(j,(s*.185,-.019,.927),.083);g.pin(t,(s*.425,-.019,1.1),.066)
  if d:
   g.line(t,'brass',[(s*.42,-.041,1.128),(s*.72,.158,1.272),(s*1.003,.415,1.473)],.012,m=10)
   for i in range(4):
    g.sweep(j,'ivory',[(s*(.19+i*.046),.008,.952+i*.04,.055,.03),(s*(.227+i*.061),-.036,.819+i*.011,.072,.03),(s*(.264+i*.078),-.065,.69+i*.05,.001,.002)],X,10,10)
  foot=g.bone('Foot'+k,(s*.103,.011,.704),b)
  ankle=(s*.209,-.04,.432)
  g.line(foot,'brass',[(s*.103,.038,.705),(s*.146,.087,.551),ankle],.023)
  if d:
   g.pin(foot,(s*.146,.087,.551),.04)
   for i in [-1,0,1]:
    g.sweep(foot,'gold',[(*ankle,.021),(s*.215+.04*i,-.133,.388,.016),(s*.21+.058*i,-.162,.335,.011),(s*.204+.051*i,-.14,.307,.002)],X,8,10)
  ribbon=g.bone('Tie'+k,(0,-.311,1.049),b)
  g.sweep(ribbon,'red',[(0,-.304,1.08,.054,.028),(s*.05,-.32,.956,.061,.027),(s*.089,-.365,.769+.055*s,.08,.02),(s*.109,-.352,.715+.055*s,.002,.01)],X,13,11)
 g.oval(b,'red',(0,-.314,1.05),.067)
def crab(g,d):
 b=g.bone('Shell',(0,0,.563)); reel=g.bone('Spool',(0,.154,.694),b)
 g.oval(b,'rust',(0,-.097,.489),(.409,.372,.205))
 body(g,b,'red',[(.494,-.089,.387,.323),(.534,-.108,.453,.388),(.663,-.143,.356,.318),(.723,-.032,.152,.261),(.743,-.034,.018,.017)])
 n=unit(a([0,-.745,.67]));u=X;v=np.cross(n,u);c=a([0,.202,1.046]);q=c+n*.197
 g.tube(reel,'film',c,n,.433,.38,56)
 for i in [-1,1]:
  t=c+i*n*.19;g.tube(reel,'brass',t,n,.465,.048,56);g.tor(reel,'gold',t+i*n*.022,n,.448,.012,56)
  if d:
   g.tor(reel,'ink',t+i*n*.028,n,.428,.008,56)
   for j in range(5):
    e=j*T/5;f=u*sin(e)+v*cos(e)
    h=t+f*.264+n*.025*i
    g.tube(reel,'ink',h,n,.129,.007,24);g.tor(reel,'gold',h,n,.132,.009,24)
    g.tor(reel,'slate',h+.004*n*i,n,.102,.005,18)
    g.tube(reel,'ink',t+f*.082+n*.026*i,n,.032,.01,14)
    g.oval(reel,'gold',t+f*.411+n*.028*i,.015,10,7)
   g.tube(reel,'navy',t+n*.026*i,n,.047,.053)
   g.tor(reel,'gold',t+n*.048*i,n,.046,.009)
 if d:
  for z in [-.13,-.045,.045,.13]:g.tor(reel,'slate',c+n*z,n,.433,.005,60,6)
  for i in range(6):
   f=u*cos(i*T/6)+v*sin(i*T/6)
   g.sweep(reel,'gold',[(*(c+.442*f-.197*n),.036,.012),(*(c+.44*f+.197*n),.036,.012)],np.cross(f,n),8)
   g.tube(reel,'brass',c+f*.454,f,.054,.032,8)
 g.bone('FX_Hit',(0,-.51,.566),b)
 for s,k in sides():
  ey=g.bone('Stalk'+k,(s*.113,-.31,.633),b);tip=a([s*.162,-.455,.877])
  g.line(ey,'brass',[(s*.112,-.31,.615),tip],.032)
  g.pin(ey,tip,.092)
  g.oval(ey,'shine',tip-Y*.098,(.045,.017,.046))
  for i in range(3):
   j=g.bone('Leg'+k+str(i),(s*.305,-.209+i*.193,.5))
   p=a([s*.314,-.2+i*.18,.502]);q=a([s*(.493+i*.13),-.24+i*.266,.437-i*.028]);f=a([s*(.511+i*.165),-.39+i*.431,.009])
   g.sweep(j,'rust',[(*p,.066),(*mix(p,q,.51)+Z*.075,.089),(*q,.054)],Y,12,9)
   g.sweep(j,'red',[(*q,.041),(*mix(q,f,.42)+X*.054*s,.064),(*mix(q,f,.76)+X*.027*s,.033),(*f,.003)],Y,10,10)
   if d:g.pin(j,q,.065);g.pin(j,p,.092)
  j=g.bone('Arm'+k,(s*.316,-.248,.587),b)
  h=a([s*(.532 if s<0 else .499),-.637,.574]);f=g.bone('Pincer'+k,h,j)
  g.pin(b,(s*.325,-.271,.636),.119)
  g.sweep(j,'red',[(s*.289,-.263,.562,.087),(s*.533,-.399,.671,.099),(*h,.097)],X,16,12)
  g.pin(j,(s*.462,-.384,.638),.116)
  rate=1 if s<0 else .57
  def claw(name,co,p):
   return g.sweep(name,co,[(*(h+rate*a([s*x,y,z])),r*rate,w*rate) for x,y,z,r,w in p],X,20,17)
  claw(f,lambda i,l: 'red' if i<8+sin(l*2)+sin(l) else ('ivory' if i<10+sin(l) else 'ink'),[(0,0,0,.106,.096),(.046,-.126,.0,.209,.186),(.13,-.249,-.12,.154,.141),(.152,-.306,-.297,.087, .084),(.095,-.371,-.468,.034,.04),(.04,-.386,-.523,.002,.002)])
  lo=g.bone('Grip'+k,h-Y*.112*rate,f)
  claw(lo,'rust',[(0,-.127,-.036,.11,.085),(-.127,-.219,-.133,.094,.085),(-.146,-.307,-.301,.06,.054),(-.032,-.37,-.43,.003,.004)])
  if s<0:g.bone('FX_Cast',h+a([-.042,-.386,-.513]),f)
  if d:
   g.pin(f,h+rate*a([s*.028,-.254,.061]),.059*rate)
   for i in range(4):
    g.oval(f,'ivory',h+rate*a([s*(.016+i*.008),-.339-i*.008,-.15-i*.049]),rate*.032,10,7)
 if d:
  g.line(b,'ink',[(-.316,-.361,.552),(-.183,-.457,.519),(0,-.496,.483),(.183,-.457,.519),(.316,-.361,.552)],.023,m=15)
  for s,k in sides():g.sweep(b,'gold',[(s*.095,-.462,.527,.034),(s*.071,-.492,.458,.028),(s*.023,-.495,.454,.004)],X,10,8)


def jelly(g,d):
 b=g.bone('Bell',(0,0,1.225));bulb=g.bone('Lamp',(0,0,1.263),b)
 g.bone('FX_Cast',(0,-.126,.879),bulb);g.bone('FX_Hit',(0,-.254,1.119),b)
 def dome(t,f):
  r=.583*np.sin(t)*(1+.026*np.cos(f*12));return np.stack([r*np.sin(f),-r*np.cos(f),1.161+.441*np.cos(t)+.051*np.cos(f*12)*np.sin(t)**5],-1)
 fs=np.arange(120)*T/120
 pts=dome(np.linspace(1.691,.02,22)[:,None],fs[None,:])
 g.grid(b,'glass',pts);g.line(b,'gold',list(pts[0])+[pts[0,0]],.017,side=Z)
 g.tube(b,'navy',(0,0,1.371),Z,.385,.044,36);g.tube(b,'brass',(0,0,1.589),Z,.174,.089)
 g.tor(b,'gold',(0,0,1.701),-Y,.074,.018)
 if d:
  for i in range(12):
   p=pts[:,i*10];g.line(b,'brass' if i%3 else 'gold',p,.0065,6)
   q=pts[0,(i*10+5)%120];g.line(b,'brass',[q,q-Z*.048],.006);glowdrop(g,b,q-Z*.03,.018)
  for z,r in [(1.604,.174),(1.64,.124),(1.66,.072)]:g.tor(b,'gold',(0,0,z),Z,r,.012,24)
  for j in range(-2,3):
   t=np.linspace(1.54, .824+abs(j)*.149,13);q=j*.147
   arr=dome(t,np.linspace(0,q,13));arr[:,1]-=.044
   g.sweep(b,'gold',[(*p,.014+.013*sin(i*pi/12),.013) for i,p in enumerate(arr)],X,8)
 g.sweep(bulb,'amber',[(0,0,.761,.009),(0,0,.796,.091),(0,0,.907,.153),(0,0,1.127,.099),(0,0,1.236,.063)],n=28,m=20)
 g.tube(bulb,'gold',(0,0,1.23),Z,.117,.161)
 if d:
  for i in range(3):g.tor(bulb,'ink',(0,0,1.176+i*.047),Z,.115,.008,24)
  for j in range(4):
   f=j*T/4;u=a([cos(f),sin(f),0]);w=np.cross(Z,u)
   g.line(bulb,'shine',[w*y+u*x+z*Z for x,y,z in [(-.026,-.097,1.134),(-.071,-.159,.911),(-.044,-.16,.867),(0,-.168,.938),(.044,-.16,.867),(.071,-.159,.911),(.026,-.097,1.134)]],.011,m=31)
 for i in range(8):
  f=T*(i+.5)/8+.148;u=a([sin(f),-cos(f),0]);v=np.cross(Z,u)
  r=.811 if i%2 else .537;z=.395 if i%2 else .191
  knots=[(.323,1.28,0),(.344,.932,.003),(.422,.755,.08),(r,.564,.014),(r+.06,z+.03,-.071),(r-.087,z,-.135),(r-.107,z+.092,-.072)]
  line=crv([u*x+Z*y+v*w for x,y,w in knots],43)
  names=[];par=b
  for j in range(4):
   par=g.bone('Strip%d_%d'%(i,j),line[j*10],par);names.append(par)
  def wt(t,j,p):return lerpweights(names,np.argmin(np.sum((line-p)**2,1))/10-.39)
  width=(np.cos(np.linspace(.1,3,43))[:,None]*v+np.sin(np.linspace(.1,3,43))[:,None]*unit(np.cross(v,np.gradient(line,axis=0))))
  q=np.linspace(.05,.015,43)[:,None]*width
  g.skin(par,'film',np.stack((line-q,line+q),1),.011,wt,'brass')
  if d:glowdrop(g,par,line[-3]-Z*.008,.019)
def master(g,d):
 hip=g.bone('Waist',(0,0,1.73))
 b=g.bone('Coat',(0,0,1.863),hip);head=g.bone('Mask',(0,0,2.453),b)
 g.bone('FX_Hit',(0,-.218,2.117),b)
 body(g,b,'navy',[(1.584,0,.224,.156),(1.825,0,.181,.142),(1.982,0,.217,.16),(2.225,-.018,.312,.185),(2.3,0,.271,.136),(2.357,0,.106,.121)])
 g.tube(b,'brass',(0,0,2.408),Z,.063,.199)
 if d:face(g,head,-.042,2.603,.173,.171,.541,True)
 else:g.oval(head,'ivory',(0,-.042,2.603),.175)
 body(g,head,'navy',[(2.686,-.033,.178,.179),(2.768,-.044,.207,.193),(2.856,-.097,.299,.235),(2.894,-.097,.249,.202),(2.913,-.09,.033,.033)])
 g.oval(head,'ink',(0,-.239,2.694),(.209,.173,.027))
 g.tor(head,'gold',(0,-.045,2.735),Z,.197,.015)
 if d:
  g.tor(head,'gold',(0,-.096,2.854),Z,.254,.008,40)
  g.pin(head,(0,-.306,2.797),.054)
  for i in range(-2,3):
   g.line(head,'gold',[(i*.009,-.289,2.782),(i*.052,-.336+abs(i)*.013,2.874-abs(i)*.008)],.007)
  for i in range(3):g.tor(b,'gold',(0,0,2.362+.043*i),Z,.066,.011,16)
  body(g,b,'milk',[(1.881,-.146,.003,.018),(2.18,-.176,.073,.038),(2.307,-.128,.129,.041),(2.4,-.068,.076,.038)],16,12)
  for s,k in sides():
   v=a([(s*.014,-.188,1.931),(s*.175,-.195,2.131),(s*.298,-.163,2.333),(s*.108,-.186,2.291)])
   for j in range(3):g.line(b,'gold',v[j:j+2],.009)
   g.line(b,'brass',[(s*.108,-.168,2.29),(s*.149,-.226,2.126),(s*.29,-.221,2.077),(s*.381,-.114,2.284)],.008,6,22)
   g.line(b,'gold',[(s*.374,-.097,2.27),(s*.35,-.132,2.163),(s*.32,-.122,2.134),(s*.266,-.159,2.246)],.005,6,19)
   for i in range(3):g.oval(b,'gold',(s*(.102-i*.014),-.171+i*.011,2.02-i*.121),.026,12,8)
   g.line(b,'gold',[(s*.163,-.08,1.864),(s*.202,-.089,1.681),(s*.111,-.138,1.575),(s*.036,-.162,1.789)],.009,m=11)
  g.oval(b,'red',(0,-.199,2.277),(.052,.043,.093))
 for s,k in sides():
  x=s*.118;ank=a([s*.182,-.025,.207]);knee=a([s*.11,-.084,.821])
  leg=g.bone('Thigh'+k,(x,0,1.687),hip);shin=g.bone('Shin'+k,knee,leg)
  g.sweep(leg,'ivory',[(x,.011,1.704,.079),(x*1.23,0,1.403,.118),(x,-.04,1.145,.087),(*knee,.058)],n=16,m=15)
  g.sweep(shin,'milk',[(*knee,.044),(s*.128,-.022,.637,.079),(s*.159,.013,.403,.053),(*ank,.051)],n=14,m=12)
  g.pin(shin,knee,.086);g.pin(shin,ank,.059)
  shoe=g.bone('Shoe'+k,ank)
  g.sweep(shoe,'navy',[(s*.169,.076,.13,.086,.102),(*ank-Z*.064,.082,.083),(s*.229,-.153,.077,.101,.067),(s*.352,-.328,.036,.031,.024),(s*.396,-.366,.037,.002,.003)],X,16,14)
  g.tube(shoe,'ink',(s*.175,.032,.035),Z,.062,.067,10)
  if d:
   g.line(shin,'brass',[knee-Y*.062,(s*.128,-.108,.638),ank-Y*.049],.007,m=10)
   g.line(shoe,'gold',[ank-Y*.05,(s*.21,-.097,.164),(s*.26,-.204,.096),(s*.316,-.332,.047)],.009,m=14)
  arm=g.bone('Sleeve'+k,(s*.323,0,2.24),b)
  elbow=a([s*.487,-.061,1.872]);fore=g.bone('Cuff'+k,elbow,arm)
  wrist=a([s*.723,-.287,2.162 if s<0 else 1.644]);hand=g.bone('Glove'+k,wrist,fore)
  g.sweep(arm,'navy',[(s*.316,0,2.255,.086),(s*.383,-.018,2.151,.092),(*elbow,.054)],Y,14,10)
  g.pin(arm,elbow,.073);g.oval(arm,'gold',(s*.317,0,2.283),(.128,.151,.041))
  if d:
   for i in range(9):
    p=a([s*.318+.107*s*sin(i*.393),-.133*cos(i*.393),2.272])
    g.sweep(arm,'brass',[(*p,.011),(*(p+X*s*.021-Z*.089),.019),(*(p+X*s*.027-Z*(.114+.018*sin(i))),.003)],Y,7)
  u=unit(wrist-elbow);v=unit(np.cross(Y,u))
  g.sweep(fore,lambda i,j:'navy' if i<8 else ('gold' if i==8 else 'ivory'),[(*elbow,.046),(*mix(elbow,wrist,.383),.082),(*(wrist-u*.108),.148),(*(wrist-u*.048),.135),(*wrist,.065)],Y,20,13)
  g.tor(fore,'gold',wrist-u*.05,u,.133,.012,24)
  for j in range(3):
   p=wrist-u*.123+v*(j-1)*.087
   g.sweep(fore,'navy',[(*p,.058,.032),(*(p-Z*.088),.054,.022),(*(p-Z*(.171+.05*j)),.001,.003)],X,9,8)
  h=unit(a([s*.74,-.24,-.39])) if s>0 else Z
  palm=wrist+h*.092;g.oval(hand,'milk',palm,(.083,.047,.114),16,10,axis=h,ref=v if s>0 else X)
  for i in range(4):
   p=palm+h*.049+(v if s>0 else X)*(i-1.5)*.037
   g.sweep(hand,'milk',[(*p,.023),(*(p+h*(.091 if s>0 else .053)-Y*.019),.019),(*(p+h*((.181-.022*abs(1-i)) if s>0 else .089)-Y*.065),.008)],Y,8,8)
  g.line(hand,'ivory',[palm-Y*.012,palm+X*.068-Z*.036-Y*.049,palm+h*.065-Y*.084],.027,9,9)
  if s<0:
   fan=g.bone('Stubs',palm,hand)
   for i in range(7):
    t=radians(-41+i*14)
    flag(g,fan,'t'+str(i%6) if d else 'ivory',palm+a([0,-.043+i*.011,0]),palm+a([.432*sin(t),-.064+i*.011,.432*cos(t)]),.071,(cos(t),0,-sin(t)),.017)
   g.pin(fan,palm+.038*Z-.077*Y,.041);g.bone('FX_Cast',palm+Z*.43-Y*.078,fan)
  else:g.bone('FX_Off',palm+h*.154,hand)
  for i in range(4):
   c=g.bone('Train'+k+str(i),(s*.13,0,1.8),hip)
   t=np.linspace(0,1,19)[:,None];w=np.linspace(-1,1,11)[None,:]
   ph=(i+.49)*.642+.345+w*.355
   rad=.193+t*(.611+.21*cos(i))+.159*t**3+.048*np.sin(w*3)*t
   pts=np.stack([s*rad*np.sin(ph),-rad*np.cos(ph)+.391*t**2,1.831-t*(1.39-i*.012)+t**5*(.134*w*w+.091*sin(i)+.046*np.sin(w*7+i))],-1)
   g.skin(c,'navy',pts,.021,rim='rust')
   if d:
    g.grid(c,'red',pts+np.stack([-s*.018*np.sin(ph)+0*t,.018*np.cos(ph)+0*t,np.zeros_like(rad)],-1),False)
    g.line(c,'gold',pts[:,1]+a([s*.016*sin(ph[0,1]),-.016*cos(ph[0,1]),.005]),.011,7);g.line(c,'gold',pts[-1],.011,7)
    g.line(c,'brass',pts[-3],.006,6)
    g.line(c,'gold',pts[-10:,5]+a([s*.023,-.02 if i<2 else .015,0]),.009,6)
    if i<2:
     v=pts[-3,5]+a([s*.018,-.025,0])
     g.line(c,'gold',[pts[-3,2]+a([s*.017,-.021,0]),pts[-6,5]+a([s*.017,-.021,0]),pts[-3,8]+a([s*.017,-.021,0])],.009,7)
    glowdrop(g,c,pts[-1,5],.02)


def whale(g,d):
 b=g.bone('Hull',(0,0,1.4));jaw=g.bone('Jaw',(0,.019,1.186),b)
 g.bone('FX_Cast',(0,-1.827,1.367),jaw);g.bone('FX_Hit',(0,-1.613,1.507),b)
 t1=g.bone('Tail',(0,.516,1.298),b);t2=g.bone('Flukes',(0,1.911,1.73),t1)
 def whale_w(t,j,p):
  x,y,z=p
  if y>.21:return lerpweights([b,t1,t2],np.interp(y,[.21,.981,1.59,2.111],[0,1,1,2]))
  r=np.clip((-y-.127)*1.1,0,1)*np.clip((1.43-z)*6,0,1)
  return {b:1-r,jaw:r}
 # custom keel to nose, pleated belly and brow
 ky=crv([(-1.856,1.421,.02,.021),(-1.771,1.381,.5,.261),(-1.398,1.303,.837,.516),(-.741,1.212,.96,.714),(-.074,1.185,.858,.784),(.557,1.203,.659,.619),(1.133,1.317,.415,.434),(1.652,1.515,.216,.257),(1.989,1.841,.132,.146),(2.048,2.133,.112,.107)],64)
 def hull(i,t,delta=0):
  y,z,x,w=np.moveaxis(ky[i],-1,0)
  return np.stack([(x+delta)*np.cos(t),y+0*t,z-(w+delta)*np.sin(t)+.069*np.cos(2*t)*np.sin(pi*i/63)],-1)
 # arcs top, pleats, dark waterline
 u=np.arange(64)[:,None];f=np.arange(64)[None,:]*T/64
 arr=hull(u,f)
 g.grid(b,lambda i,j:'navy' if j>=32 or i>=54 else ('ivory' if i<47+4*sin(j*.35) else 'foam'),arr,True,True,wt=whale_w)
 if d:
  for j in range(2,32,3):
   i=np.arange(1,45)
   g.line(b,'brass',hull(i,j*T/64,.006),.009,7,side=X,wt=whale_w)
  for s,k in sides():
   for j in range(3):
    i=np.arange(1+j*7,59-j*5);ph=-j*.27-.13*sin(j)-.097*np.sin(i*.254+j*.931)
    if s<0:ph=pi-ph
    p=hull(i,ph,.016);g.line(b,['gold','foam','teal'][j],p,[.019,.027,.014][j],8,side=X,wt=whale_w)
   for i in range(3,28,3):
    v=hull(i,0 if s>0 else pi,.016);g.oval(b,'gold',v,.029,12,7,wt=whale_w)
   for i in range(12,54,4):
    e=i*.27;ph=-.67-.231*sin(e*3)
    if s<0:ph=pi-ph
    p=hull(i,ph,.024);r=.081 if i%3==0 else .043
    for u1,v1 in [(Y,Z),(Z,Y)]:g.sweep(b,'gold',[(*(p-r*u1),.002),(*p,r*.301),(*(p+r*u1),.002)],v1,7,wt=whale_w)
 for s,k in sides():
  q=a([s*.706,-1.508,1.502]);f=unit(a([s*.78,-.625,.1]))
  g.oval(b,'ink',q,(.231,.074,.114),24,12,ref=np.cross(Z,f))
  g.oval(b,'amber',q+f*.06,(.116,.041,.071),20,12,ref=np.cross(Z,f))
  g.oval(b,'shine',q+f*.099,(.049,.014,.057),16,10,ref=np.cross(Z,f))
  g.sweep(b,'gold',[(s*.483,-1.707,1.529,.008),(s*.769,-1.534,1.633,.036),(s*.932,-1.146,1.537,.004)],Z,11,15)
  root=a([s*.909,-.78,1.167]);p=g.bone('Fin'+k,root,b)
  g.pin(p,root,.148,unit(a((s,-.56,0))))
  for tail in [True,False]:
   joint=t2 if tail else p;start=a([0,2.04,2.086]) if tail else root
   shape=[(0,0,0,.054),(.308,-.073,.211,.269),(.759,-.087,.292,.312),(1.113,.131,.492,.175),(1.218,.28,.782,.002)] if tail else [(0,0,0,.067),(.292,-.006,-.33,.313),(.57,.175,-.674,.356),(.835,.536,-.949,.155),(.921,.873,-1.019,.002)]
   kx=crv(shape,27);x,y,z,r=kx.T;line=start+np.stack([s*x,y,z],-1)
   tangent=unit(np.gradient(line,axis=0));v=unit(np.cross(tangent,Y if tail else X))
   if tail:v*=s
   w=unit(np.cross(tangent,v))
   t=np.arange(24)[None,:,None]*T/24
   pts=line[:,None,:]+r[:,None,None]*(v[:,None,:]*np.cos(t)+w[:,None,:]*np.sin(t)*.295)
   g.grid(joint,lambda i,j:'ivory' if i>15+sin(j*.7)*1.6 or (j in (0,11,12,23)) else 'slate',pts,True,True)
   if d:
    for j in range(0,24,4):g.line(joint,'gold',pts[:,j],.009,7)
    for i in [7,14,21]:g.oval(joint,'brass',pts[i,0],.036,10,7)
 deck=g.bone('Gallery',(0,0,1.824),b)
 g.oval(deck,'navy',(0,-.046,1.807),(.836,.898,.251),44,13)
 for i in range(12):
  t=np.linspace(-.234,.234,13)[None,:]+i*T/12;u=np.linspace(0,1,9)[:,None]
  r=.858-.021*u;pts=np.stack([r*np.sin(t),-r*np.cos(t)-.046,1.822+u*(.241+.066*np.cos((t-i*T/12)*6))],-1)
  g.skin(deck,'window',pts,.024,rim='brass')
  if d:
   g.line(deck,'gold',pts[-1],.018,8,side=Z)
   for j in [0,6,12]:g.line(deck,'brass',pts[:,j],.012 if j==6 else .022,8)
 for h,r in [(1.836,.864),(2.134,.848)]:g.tor(deck,'gold',(0,-.046,h),Z,r,.024,64)
 g.tube(deck,'navy',(0,-.046,2.096),Z,.851,.071,55)
 screen=g.bone('Screen',(0,-.094,2.136),deck)
 # rolled scrim enlarges in vertical axis, twin end lamps on separate telescoping rails
 u=np.linspace(-1,1,41)[None,:];t=np.linspace(0,1,18)[:,None]
 pts=np.stack([.826*u+0*t,-.094+.168*u*u+.021*np.cos(12*u)*np.sin(t*pi),2.145+(.765+.1*u*u)*t+.04*(1-u*u)*(1-t)],-1)
 g.skin(screen,'canvas',pts,.029,rim='brass',uv=lambda u:np.stack([u[...,0],1-u[...,1]],-1))
 for i in [0,-1]:g.line(screen,'gold',pts[i],.021,10,side=Z)
 for s,k in sides():
  c=a([s*.846,.075,2.121]);g.tube(screen,'brass',c+Z*.443,Z,.048,.936)
  g.line(screen,'gold',[c-Y*.042,c-Y*.042+Z*.886],.018)
  p=c+Z*.911;lamp=g.bone('Rail'+k,p,deck)
  g.tube(lamp,'navy',p,Z,.086,.092)
  g.oval(lamp,'shine',p+Z*.126,.102,18,11)
  if d:
   g.tor(lamp,'gold',p+Z*.123,Z,.102,.011)
   g.tor(lamp,'brass',p+Z*.123,Y,.102,.012)
   g.tube(deck,'gold',c,Z,.093,.15)
if __name__=='__main__':
 for i in range(5):store(build(i,'fine' in sys.argv))








