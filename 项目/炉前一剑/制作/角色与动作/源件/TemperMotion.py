"""Offline pose authoring. Local animation data at 60Hz with exact strike markers."""
from Smith import *
strikes={'Slash':(180,145,250,1.93,.43,74),'Return':(155,160,385,1.97,.39,-78),'PairOne':(585,185,100,2.24,.48,74),'PairTwo':(310,190,770,2.24,.44,-74),'Crush':(1080,225,960,2.40,.66,0),'Pursuit':(735,185,830,2.25,3.65,54)}
def unit(t):return min(1,max(0,t))
def S(t,a,b):return smooth((t-a)/(b-a))
def window(t,a,b,c,d):return S(t,a,b)*(1-S(t,c,d))
def sphere(u,v,z):
 u=norm(u);v=norm(v);ang=acos(np.clip(u@v,-1,1))
 return u if ang<1e-6 else (u*sin((1-z)*ang)+v*sin(z*ang))/sin(ang)
def axis(z,down):
 z=norm(z);x=norm(np.cross(z,down));y=np.cross(z,x)
 return np.stack([x,y,z],1)
def aligned(v,cr):
 a=cr@Y;b=norm(v)
 return rot(norm(np.cross(a,b)),degrees(acos(np.clip(a@b,-1,1))))@cr
def ik(a,b,h,l,r):
 v=b-a;d=np.linalg.norm(v);v=norm(v)
 u=norm(h-v*(h@v));mid=np.clip((l*l-r*r+d*d)/(2*d),.38*d,.62*d)
 return a+v*mid+u*sqrt(max(.00038,l*l-mid*mid))
def slashdir(ang,t):
 return rx(-106+161*t)@Z if ang==0 else norm(ry(ang*(1-2*t))@Z+Y*(.23-.42*t))
def blade(e,name,t):
 h=1.25 if e else 1.04;le=1.56 if e else 1.32
 rest=A(.32,h-.05,.42);u=norm(A(-.19,.62,.76))
 guard=A(.41,h-.18,.56);v=norm(A(-.91,.52,.24))
 if name in ('Guard','Block','Parry','Cancel','GuardIn','GuardOut') or name.startswith('Brace') or (e and name in strikes):rest,u=guard,v
 if name in strikes:
  w,a,r,reach,step,ang=strikes[name]
  f=unit((t-w)/a);end=w+a
  z=slashdir(ang,f);p=Y*h+z*(reach-le)
  edge=rx(-106+161*f)@-Y if ang==0 else ry(ang*(1-2*f))@X*(-1 if ang>0 else 1)
  lead=S(t,0,w*.58)
  if name in ('Return','PairTwo'):
   u=slashdir(74,1);rest=h*Y+u*(1.93-1.32 if not e else 2.24-1.56)
   lead=S(t,0,w*.72)
  follow=S(t,end+min(70,.32*r),end+r)
  if name=='PairOne':follow=0
  ready=guard if e else A(.32,h-.05,.42);rd=v if e else norm(A(-.19,.62,.76))
  p=mix(mix(rest,p,lead),ready,follow);z=sphere(sphere(u,z,lead),rd,follow)
  if name=='Crush':
   # clear visor on lift and drag the blade clear of the floor on recovery
   p+=X*(.28*sin(pi*follow)+.139*sin(pi*lead))
   p+=Z*(.409*sin(pi*lead))+X*.244*window(t,282,453,504,608)
   if p[1]+le*z[1]<.03:
    y=(.03-p[1])/le;z=norm(z*A(1,0,1))*sqrt(1-y*y)+Y*y
   edge=rx(-degrees(asin(z[1])))@-Y if t>w+a*.15 else edge
  mat=axis(z,edge)
  start=axis(u,(-Y if name not in ('PairTwo','Return') else ry(-74)@-X))
  finish=axis(rd,-Y)
  def roll(frommat,weight):
   nonlocal mat
   if weight<=0:return
   x=frommat[:,0];theta=degrees(atan2(mat[:,1]@x,mat[:,0]@x))
   mat=mat@rz(theta*weight)
  if lead<1:
   # constant roll at first attack pose, then turn the edge into the cut
   endMat=axis(slashdir(ang,0),rx(-106)@-Y if ang==0 else ry(ang)@X*(-1 if ang>0 else 1))
   start=transport(start,endMat,lead,z);mat=start
  if follow>0:
   first=axis(slashdir(ang,1),rx(55)@-Y if ang==0 else ry(-ang)@X*(-1 if ang>0 else 1))
   mat=transport(first,finish,follow,z)
  return p,mat
 if name in ('GuardIn','GuardOut','Cancel'):
  u0=norm(A(-.19,.62,.76)) if name!='Cancel' else slashdir(74,0)
  p0=A(.32,h-.05,.42) if name!='Cancel' else Y*h+u0*.61
  z=S(t,0,100 if name!='Cancel' else 115)
  if name=='GuardOut':z=1-z
  return mix(p0,guard,z),transport(axis(u0,-Y if name!='Cancel' else ry(74)@-X),axis(v,-Y),z,sphere(u0,v,z))
 if name=='Recover':
  w=window(t,0,210,597,1360)
  rest=mix(guard,A(.672,1.60,.323),w);u=sphere(v,A(1,.83,-.2),w)
  return rest,transport(axis(v,-Y),axis(A(1,.83,-.2),-Y),w,u)
 if name=='Hit':
  z=window(t,0,76,96,285 if not e else 340)
  rest+=A(.095,-.07,-.16)*z;u=sphere(u,A(.85,-.23,.55),z)
 if name in ('Broken','Dead','Finish'):
  broken=name=='Broken';finish=name=='Finish'
  z=1 if finish else S(t,0,251 if e else 163)
  if broken:z*=1-S(t,2210 if e else 629,2800 if e else 900)
  rest=mix(guard if e or broken else rest,A(.32,h-.50,.42),z)
  u=sphere(v if e or broken else u,A(.85,-.23,.55),z)
  if not broken:
   f=S(t,100,791) if not finish else S(t,20,696)
   rest=mix(rest,A(.435,.105,-.39),f)
   u=sphere(u,A(.94,-.03,-.34),f)
 if name in ('Block','Parry'):
  z=window(t,0,64,87,325 if name=='Parry' else 260)
  rest+=A(-.05,.102,.074)*z if name=='Parry' else A(.015,-.039,-.091)*z
  u=sphere(u,A(-.86,.25,.60) if name=='Parry' else A(-1,.35,.12),z)
 return rest,axis(u,-Y)
def transport(a,b,w,z):
 # shortest swing interpolation with separate twist about steel
 def swing(u,v):
  n=np.cross(u,v);return rot(norm(n),degrees(acos(np.clip(u@v,-1,1)))) if np.linalg.norm(n)>1e-7 else I
 mid=swing(a[:,2],b[:,2])@a
 t=degrees(atan2(mid[:,1]@b[:,0],mid[:,0]@b[:,0]))
 return swing(a[:,2],z)@a@rz(w*t)
def gait(e,name,t,d,dur):
 # cyclic distance phase, near constant velocity in support
 phase=t/dur;guard=name.startswith("Brace");run=name.startswith('Run')
 period=(2.16 if e else 2.05) if run else (1.26 if e else 1.18)
 rate=.365 if run else .53
 p=(phase+(0 if d>0 else .5))%1
 index={'F':Z,'B':-Z,'L':-X,'R':X}[name[-1]]
 if p<rate:k=.5*rate-p;lift=0
 else:
  u=(p-rate)/(1-rate);k=.5*rate-p+smooth(u);lift=sin(pi*u)**1.7
 return index*(period*k)+Y*lift*(.159 if run else .103),period
def pose(e,b,name,t,dur,catch=None):
 scale=1.18 if e else 1;bind=lambda k:b[k][1];relative=lambda k,p:bind(k)-bind(p)
 bones={};p,bladeR=blade(e,name,t);direction=bladeR[:,2]
 if catch:p,bladeR,motion=catch;direction=bladeR[:,2]
 attack=name in strikes;step=name.startswith(('Walk','Run','Brace'));brace=name.startswith('Brace') or name in ('Guard','Parry','Block')
 guard=1 if brace else 0
 if name in ('Cancel','GuardIn','GuardOut'):
  guard=S(t,0,100 if name!='Cancel' else 115);guard=1-guard if name=='GuardOut' else guard
 if e:guard=1
 breathe=sin(t/dur*2*pi) if name in ('Ready','Guard') else 0
 pitch=8+7*guard+1.35*breathe;yaw=4+15*guard;tilt=1*guard
 base=A(.018+.072*guard,.858-.072*guard+.008*breathe,.045+.066*guard)
 if catch:
  if motion in ('Slash','Return'):base+=A(.015,-.069,-.025);tilt+=4
  if motion=='Crush':base+=A(-.037,-.044,-.023);pitch-=13;tilt+=6
  if motion=='PairTwo':base+=A(-.026,-.032,-.031);yaw+=7
 attackWeight=brk=fall=drive=impact=0;add={};K=0
 if step:
  phase=t/dur*2*pi;rt=name.startswith('Run')
  pitch+=6*rt;yaw+=sin(phase)*7;tilt+=3*cos(phase)
  base+=A(.047*sin(phase+.28),(.044 if rt else .02)*sin(phase*2-1.4),-.026*cos(phase*2))
 if not e and name.startswith('Brace'):
  base+=A(.034,-.015,.002)*max(0,-sin(phase))
  yaw+=3*max(0,-sin(phase))
 if name in ('Parry','Block','Hit','Recover'):
  impact=window(t,0,76,93,dur) if name!='Recover' else window(t,0,209,614,dur)
  pitch+=impact*{'Parry':13,'Block':-10,'Hit':-23,'Recover':-19}[name]
  yaw+=impact*{'Parry':-30,'Block':12,'Hit':-29,'Recover':-34}[name]
  tilt+=impact*{'Parry':-7,'Block':5,'Hit':12,'Recover':-10}[name]
  if not e and name=="Block":base+=impact*A(.042,-.012,.015)
  base+=impact*(A(-.04,-.054,.041) if name=='Parry' else A(-.025,-.056,-.094))
 if name in ('Broken','Finish','Dead'):
  brk=1 if name=='Finish' else S(t,0,282 if e else 175)
  if name=='Broken':brk*=1-S(t,2200 if e else 607,dur)
  else:fall=S(t,40 if name=='Finish' else 123,780)
  pitch=mix(mix(pitch,41,brk),-82,fall)
  tilt=mix(mix(tilt,-13,brk),-8,fall)
  yaw=mix(yaw,6,brk)
  base=mix(mix(base,A(.005,.507,-.072),brk),A(-.02,.203,-.22),fall)
 if attack:
  w,a,r,reach,dist,ang=strikes[name];end=w+a;left=ang<0;crush=ang==0;pursue=name=='Pursuit'
  lead=S(t,0,w*.67) if not left else 1
  carry=1-S(t,end+min(70,.32*r),end+r)
  if name=='PairOne':carry=1
  attackWeight=lead*carry;f=unit((t-w)/a)
  drive=window(t,w-108,w+.41*a,end-25,end+r)*carry
  if name=='PairOne':drive=window(t,w-100,w+.42*a,end-52,end+100)
  # shoulders rotate through hips. Recoil from first strike turns into second wind.
  rotY=(1-2*S(t,w-.173*a,end-.13*a))*(33 if e else 46)*(-1 if left else 1)
  lift=0
  if crush:
   rotY=0;lift=window(t,130,601,w-120,w+161)
   pitch=mix(pitch,11-20*lift+23*S(t,w+70,end-25),attackWeight)
   tilt=mix(tilt,3+lift*-6,attackWeight)
  else:
   pitch=mix(pitch,12+drive*9+(10 if pursue else 0),attackWeight)
   tilt=mix(tilt,-rotY*.17,attackWeight)
  yaw=mix(yaw,rotY,attackWeight)
  side=0 if crush else .126*rotY/(33 if e else 46)
  base=mix(base,A(side,.806+.067*lift-.069*drive,.07+.056*drive),attackWeight)
  if name=='Crush':
   base+=A(.0,-.10,-.143)*window(t,w+58,end,end+190,end+692)
   base+=A(-.069,-.116,-.065)*window(t,1005,1108,1154,1228)
   tilt+=14*window(t,1010,1105,1184,1241)+6*window(t,296,430,575,651)
   pitch+=4*window(t,355,559,1064,1108)
  if pursue:
   launch=window(t,251,435,452,617);air=window(t,446,590,634,774)
   base+=A(0,-.102*launch+.096*air,-.079*launch)
  K=sin(pi*f)*attackWeight
 feet={}
 for k,d in (('L',-1),('R',1)):
  ft=A(d*.205,.09,d*.107)*scale
  if step:ft+=gait(e,name,t,d,dur)[0]
  if attack:
   start=w-(300 if pursue else 85);stop=w+floor(a/3)
   advance=dist*S(t,start,stop)
   front=d==1
   if pursue:
    lo,hi=(427,775) if front else (459,866)
    flight=unit((t-lo)/(hi-lo))
    ft+=A(0,sin(pi*flight)**1.4*(.23 if front else .304),(.205 if front else -.18)*sin(flight*pi)+dist*S(t,lo,hi)-advance)
    if not front:ft[2]=max(ft[2],-.631)
   else:
    lo,hi=(max(0,start-51),stop) if front else (start+33,stop+min(123,r*.67))
    flight=unit((t-lo)/(hi-lo))
    ft+=A(0,sin(pi*flight)**1.65*(.106 if front else .082),dist*S(t,lo,hi)-advance)
  if brk>0:
   ft=mix(ft,A(d*.215,.09,.32 if d==1 else -.295)*scale,brk)
   ft=mix(ft,A(d*.189,.091,.545 if d==1 else .484)*scale,fall)
  feet[k]=ft
 # centre of gravity follows the actual feet, adapting knee height on the support phase
 pelvis=base*scale;pr=ry(yaw*.39)@rx(pitch*.34-53*fall)@rz(tilt*.4)
 for k,foot in feet.items():
  h=pelvis+pr@relative('Thigh'+k,'Pelvis');diff=h-foot
  if foot[1]<.123*scale and fall<.01:
   pelvis[1]-=max(0,diff[1]-sqrt(max(.44*scale**2,(.813*scale)**2-diff[0]**2-diff[2]**2)))
 bones['Pelvis']=pelvis,pr
 cr=ry(yaw)@rx(pitch)@rz(tilt)
 chest=pelvis+pr@relative('Chest','Pelvis')
 chest+=A(.016*guard,.0,.033*guard)*scale*(1-fall)
 head=chest+cr@relative('Head','Chest')
 hr=ry(yaw*.27)@rx(pitch*(.53+.47*fall)+brk*12*(1-fall)+3)@rz(tilt*.52)
 bones['Chest']=chest,cr;bones['Head']=head,hr
 bones['Grip']=p,bladeR
 for k,d in (('L',-1),('R',1)):
  u,v,j='Upper'+k,'Fore'+k,'Hand'+k
  shoulder=chest+cr@relative(u,'Chest')
  hand=p if d==1 else p-.17*direction
  hr0=bladeR
  if d<0 and not e:
   free=shoulder+A(-.145,-.568,-.015-.274*drive)+A(.04*fall,.493*fall,-.281*fall)
   free[1]=max(.10,free[1])
   hand=mix(free,hand,guard)
   z0=norm(A(.16,.62,.68))
   hr0=transport(axis(z0,-Y),bladeR,guard,sphere(z0,direction,guard))
  # blade handle axis is through the closed fingers, palm near wrist
  elbowBias=A(1.15*d,-.81,-.25-.27*attackWeight)
  if name=='Crush':
   high=window(t,78,446,w+43,w+158)
   elbowBias=mix(elbowBias,A(d*1.19,-.28,.73),high)
  if fall:elbowBias=mix(elbowBias,A(.8*d,.01,.47),fall)
  wrist=hand+norm(shoulder-hand)*.044*scale
  L=.355*scale;M=.321*scale
  reach=np.linalg.norm(wrist-shoulder)
  if reach>L+M-.012:shoulder+=norm(wrist-shoulder)*min((.123 if name=="Crush" else (.099 if (name.startswith("Brace") or name=="Block") and not e else .077))*scale,reach-L-M+.012)
  elbow=ik(shoulder,wrist,elbowBias,L,M)
  elbow[1]=max(.086,elbow[1])
  ur=aligned(shoulder-elbow,cr)@rz(-19.92*d)
  fr=aligned(elbow-wrist,cr)@rz(-15.87*d)
  if name=='Crush':
   high=window(t,133,384,1190,1290)
   def roll_fix(q,z):
    v=q@rz(z);ref=frame(v[:,1],X)
    theta=degrees(atan2(v[:,2]@ref[:,0],v[:,0]@ref[:,0]))
    return v@ry(-theta*high)@rz(-z)
   ur=roll_fix(ur,19.92*d)
  bones[u]=shoulder,ur;bones[v]=elbow,fr;bones[j]=hand,hr0
  if e:
   bones['Mantle'+k]=shoulder,cr@rz(d*(1+5*drive+58*(window(t,93,425,w+30,w+150) if name=="Crush" else 0)))@rx(-13*attackWeight)
  else:
   lag=sin(2*pi*t/dur+(.0 if d==1 else .78))
   bones['Tail'+k]=chest+cr@relative('Tail'+k,'Chest'),cr@ry(60+11*lag+drive*18)@rz(-10+9*lag+attackWeight*16)
  U,F,B='Thigh'+k,'Shin'+k,'Foot'+k
  hip=pelvis+pr@relative(U,'Pelvis');foot=feet[k]
  kdir=A(.365*d,fall*2+.13,1-fall*.92)
  knee=ik(hip,foot,kdir,.421*scale,.41*scale)
  rt=frame(hip-knee,ry(12*d)@X)@rz(-d*(4.44 if e else 6.52))
  rs=frame(knee-foot,ry(12*d)@X)@rz(-d*2.7)
  bones[U]=hip,rt;bones[F]=knee,rs
  bones[B]=foot,ry(d*(13+fall*27))@rx(-fall*16)
  skirt=pelvis+pr@relative('Skirt'+k,'Pelvis')
  qr=Rotation.from_matrix(pr.T@rt).as_rotvec()
  bones['Skirt'+k]=skirt,pr@Rotation.from_rotvec(qr*np.array([.73,.22,.58])).as_matrix()
 return bones

def author(out,e,name):
 b=rig(e)
 clips=[];diag={}
 catalog={'Ready':2400,'Guard':2100,'Block':260,'Hit':340 if e else 285,'Broken':2800 if e else 900,'Dead':1130}
 if e:catalog.update(Recover=1360,Finish=1050)
 else:catalog.update(GuardIn=100,GuardOut=100,Cancel=115,Parry=325)
 for mv in list(strikes)[2 if e else 0:6 if e else 2]:catalog[mv]=sum(strikes[mv][:3])
 for k in ['F','B','L','R']:
  for kind in ('Walk','Run','Brace'):catalog[kind+k]=1000
 for mv,dur in catalog.items():
  ts=list(np.linspace(0,dur,ceil(.06*dur)+1));event=[]
  if mv in strikes:
   w,a,r=strikes[mv][:3];event=[w,w+a,w+a*.5,w-(300 if mv=='Pursuit' else 85),w+a//3]
   if mv=='Slash':event.append(390)
   if mv=='Crush':
    ts=[s for s in ts if s<w-60 or s>w+a+30]+list(np.arange(w-60,w+a+30,5.))
   elif mv in strikes:
    ts=[s for s in ts if s<w-13 or s>w+a+13]+list(np.arange(w-10,w+a+10,5.))
   ts=[t for t in ts if min(abs(t-x) for x in event)>1.]
  ts=sorted(set(ts+event));stream=[];prev={};join={};mx=0;gmin=8;handErr=0;lim=0
  for t in ts:
   framepose=pose(e,b,mv,t,dur)
   gp,gm=framepose['Grip'];gmin=min(gmin,gp[1]+gm[1,2]*(1.56 if e else 1.32))
   for side in ['R','L']:
    hp=framepose['Hand'+side][0];wp=framepose['Fore'+side][0]
    if e or side=='R':handErr=max(handErr,np.linalg.norm(hp-(gp if side=='R' else gp-.17*gm[:,2])))
    lim=max(lim,np.linalg.norm(hp-wp)/(1.18 if e else 1))
   for k,(parent,rest) in b.items():
    pos,R=framepose[k]
    if parent:
     op,pr=framepose[parent];pos=pr.T@(pos-op);R=pr.T@R
    q=Rotation.from_matrix(R).as_quat()
    if k in prev:
     if prev[k]@q<0:q=-q
     deg=degrees(2*acos(min(1,prev[k]@q)))
     if deg>mx:mx=deg;join=[k,round(t,2)]
    prev[k]=q;stream.extend([*pos,*q])
  diag[mv]=[round(mx,1),*join,round(lim,4),round(gmin,4),round(handErr,6)]
  clips.append(dict(name=mv,duration=dur/1000,loop=(mv in ('Guard','Ready') or dur==1000),times=np.array(ts)*.001,values=np.round(stream,7)))
 put(out/(name+'Moves.json'),dict(clips=clips));put(out/(name+'Stats.json'),diag)
 print(name,len(clips));print({k:v for k,v in diag.items() if v[0]>57 or v[3]>.46 or v[4]<.025})
if __name__=='__main__':
 for i,name in enumerate(('Shijian','Xuanzhen')):author(Path(sys.argv[1]),i,name)
