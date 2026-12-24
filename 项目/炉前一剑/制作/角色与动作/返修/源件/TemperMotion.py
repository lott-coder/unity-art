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
 from Performance import act,steel,openH,holdH,holdB,sample
 s=1.18 if e else 1;rel=lambda i,j:b[i][1]-b[j][1]
 bones={};p,bladeR=steel(e,name,t,dur,blade)
 if catch:p,bladeR,motion=catch
 direction=bladeR[:,2];attack=name in strikes;step=name.startswith(("Walk","Brace","Run"))
 phase=t/dur*2*pi;run=name.startswith("Run")
 brace=name.startswith("Brace") or name in ("Guard","Parry","Block")
 guard=1. if brace or e else 0.
 if name in ('GuardIn','GuardOut','Cancel'):
  guard=S(t,8,dur*.93)
  if name=='GuardOut':guard=1-guard
 body=act(e,name,t,dur)
 if not attack and name in ('Guard','Ready','GuardIn','GuardOut','Cancel') or step:
  default=np.array(holdB if e else openH)
  if name=='Cancel':default=act(e,'Slash',154,575)
  body=mix(default,np.array(holdB if e else holdH),guard)
 x,y,z,hipYaw,yaw,pitch,tilt,look,nod,drive,sweep=body
 if catch:
  # Raise or fold elbows into the guard before transmitting pressure to the hip.
  if motion in ('Slash','Return'):x+=.069;y-=.108;z+=.016;pitch+=5;tilt-=3
  if motion=='Crush':x+=.01;y-=.088;z+=.028;pitch-=18;tilt+=7;nod=-18
  if motion=='PairTwo':x+=.025;y-=.04;z+=.003;yaw+=7
  if motion in ('PairOne','Pursuit'):x+=.051;y-=.039;z+=.032
 if name in ('Ready','Guard') and not catch:
  y+=.008*sin(phase);pitch+=1.27*sin(phase-.441);nod+=.79*sin(phase-.66)
  yaw+=1.61*sin(phase-.36);x+=.009*sin(phase+.33)
 if step:
  f={'L':-1,'R':1}.get(name[-1],0);fore={'B':-1,'F':1}.get(name[-1],0)
  wave=sin(phase+.08);push=cos(phase*2-.44)
  hipYaw+=(7+run*5)*cos(phase-.35)*(fore if fore else -.53*f)
  pitch+=fore*(9 if run else 4)+1.9*cos(2*phase-.54)
  yaw-=cos(phase-.53)*(fore if fore else f)* (7 if run else 4)
  tilt+=3.4*wave-5*f;look+=2.4*sin(phase+.3)
  x+=.043*wave+.039*f;y+=(-.049 if run else -.018)+.024*push;z+=fore*(.031+.023*cos(phase*2))
  sweep=.52*sin(phase-.58)
 if attack:w,a,r,reach,dist,ang=strikes[name]
 brk=fall=0
 if name in ('Broken','Dead','Finish'):
  brk=window(t,0,dur*.164,dur*.78,dur) if name=='Broken' else (1 if name=='Finish' else S(t,51,326))
  if name!='Broken':fall=S(t,202,643)
 feet={};angles={}
 for k,d in (('L',-1),('R',1)):
  ft=A(d*(.209 if e else .186),.09,d*.107)*s
  turn=d*(18 if d<0 else 7);toe=0.
  if step:
   ft+=gait(e,name,t,d,dur)[0];u=(t/dur+(0 if d>0 else .5))%1
   fly=unit((u-(.365 if run else .53))/(.635 if run else .47))
   toe=(26 if run else 15)*sin(2*pi*fly)*sin(pi*fly)
   ft[0]+=d*(.055 if f else .019)*sin(pi*fly)
   turn+=f*9*sin(pi*fly)
  if attack:
   pursue=name=='Pursuit';start=w-(300 if pursue else 85);stop=w+floor(a/3);adv=dist*S(t,start,stop);front=d==1
   if pursue:
    lo,hi=(413,766) if front else (464,865)
    u=unit((t-lo)/(hi-lo));lift=sin(pi*u)**1.52
    ft+=A(.041*d*lift,lift*(.242 if front else .281),(.226 if front else -.18)*sin(u*pi)+dist*S(t,lo,hi)-adv)
    if not front:ft[2]=max(-.627,ft[2])
    toe=(16 if front else 29)*lift-13*window(u,.66,.8,.89,1)
   else:
    # The lead foot lands before the cut, then the trailing foot follows the transfer.
    lo,hi=(max(0,start-69),stop-14) if front else (start+49,stop+min(134,.71*r))
    u=unit((t-lo)/(hi-lo));lift=sin(pi*u)**1.4
    ft+=A(d*.031*lift,lift*(.119 if front else .087),dist*S(t,lo,hi)-adv)
    toe=sin(2*pi*u)*sin(pi*u)*(21 if front else 24)
    turn+=sin(pi*u)*(-6 if ang<0 else 6)
   if name=='Crush' and d<0:
    u=window(t,1126,1285,1550,1953);ft[2]-=.148*u;ft[1]+=.075*u;toe+=27*u
  if name=='Recover' and d<0:
   q=window(t,69,319,880,1250)
   ft+=A(-.036*q,.108*(window(t,69,164,178,319)+window(t,880,1030,1080,1250)),-.186*q)
  if brk:
   ft=mix(ft,A(d*.224,.09 if d>0 else .141,.371 if d>0 else -.354)*s,brk)
   toe+=(0 if d>0 else 36)*brk
   ft=mix(ft,A(d*.248,.121,.438 if d>0 else .32)*s,fall);toe=mix(toe,-24,fall)
   turn+=d*fall*28
  feet[k]=ft;angles[k]=ry(turn)@rx(toe)
 pelvis=A(x,y,z)*s;pr=ry(hipYaw)@rx(pitch*.325-52*fall)@rz(tilt*.36)
 for k,foot in feet.items():
  diff=pelvis+pr@rel('Thigh'+k,'Pelvis')-foot
  if foot[1]<.13*s and fall<.05:pelvis[1]-=max(0,diff[1]-sqrt(max(.39*s*s,(.811*s)**2-diff[0]**2-diff[2]**2)))
 bones['Pelvis']=pelvis,pr;cr=ry(yaw)@rx(pitch)@rz(tilt)
 chest=pelvis+pr@rel('Chest','Pelvis')+A(.011*guard,0,.028*guard)*s*(1-fall)
 head=chest+cr@rel('Head','Chest');hr=ry(look)@rx(nod)@rz(tilt*.38-9*fall)
 bones['Chest']=chest,cr;bones['Head']=head,hr;bones['Grip']=p,bladeR
 for k,d in (('L',-1),('R',1)):
  u,v,j='Upper'+k,'Fore'+k,'Hand'+k
  shoulder=chest+cr@rel(u,'Chest')
  hand=p if d==1 else p-.17*direction;hr0=bladeR
  if d<0 and not e:
   free=shoulder+A(-.126-.116*drive,-.546+.183*drive,.105-.275*sweep-.111*drive)
   if step:free+=A(.04*sin(phase),.05+.065*cos(phase),.151*cos(phase-.37))
   if name=='Broken':free=mix(free,A(-.374,.174,.314),brk)
   if fall:free=mix(free,A(-.633,.092,-.664),fall)
   free[1]=max(.094,free[1]);hand=mix(free,hand,guard)
   plain=ry(-14-23*sweep)@rx(-6+25*drive)@rz(-16-17*sweep)
   hr0=transport(plain,bladeR,guard,sphere(plain[:,2],direction,guard))
   for i in range(4):
    digit='Digit'+str(i);pad='Pad'+str(i)
    openamt=(1-guard)*(.92+.07*drive-.045*i)*(.65 if step else 1)
    dr=hr0@rz((-57+2*i)*openamt)@ry((i-1.5)*openamt*7)
    knuckle=hand+hr0@rel(digit,j)
    bones[digit]=knuckle,dr;bones[pad]=knuckle+dr@rel(pad,digit),dr@rz(-70*openamt)
  # Protract the shoulder and use a separate bend vector for a loaded overhead grip.
  pole=A(.97*d,-1.11,-.31)
  if d==-1 and not e:pole+=A(-.28,-.26,-.69)*(1-guard)
  if attack:pole+=A(.275*d,-.164,-.29*drive)
  if name=='Crush':pole=mix(pole,A(1.18*d,-.39,.92),window(t,253,510,1124,1212))
  if fall:pole=mix(pole,A(d*.79,.43,.42),fall)
  towards=norm(shoulder-hand)
  wrist=hand+norm(towards+hr0@A(.36*d,.25,-.13))*.043*s
  l,r1=.355*s,.321*s
  distance=np.linalg.norm(wrist-shoulder)
  shoulder+=norm(wrist-shoulder)*np.clip(distance-l-r1+.012,0,(.138 if name=='Crush' else .117)*s)
  elbow=ik(shoulder,wrist,pole,l,r1);elbow[1]=max(.083,elbow[1])
  elbow+=norm(wrist-elbow)*max(0,np.linalg.norm(wrist-elbow)-.326*s)
  ur=aligned(shoulder-elbow,cr)@rz(-19.92*d)
  fr=aligned(elbow-wrist,cr)@ry(-d*11+9*sweep)@rz(-15.87*d)
  if name in ('Broken','Dead','Finish'):
   fr=aligned(elbow-wrist,I)@ry(-d*11+9*sweep)@rz(-15.87*d)
  if name=='Crush':
   h=window(t,245,519,1170,1260)
   q=ur@rz(19.92*d);ref=frame(q[:,1],X)
   angle=degrees(atan2(q[:,2]@ref[:,0],q[:,0]@ref[:,0]))
   ur=q@ry(-angle*h)@rz(-19.92*d)
  bones[u]=shoulder,ur;bones[v]=elbow,fr;bones[j]=hand,hr0
  if e:
   cap='Mantle'+k;tip='Wing'+k
   lift=window(t,290,571,1109,1248) if name=='Crush' else 0
   arm=norm(elbow-shoulder)
   # top plate follows the collar. The second and third rows lift with the upper arm
   opened=unit((arm@cr[:,0]*d+.07)*.93)
   ar=cr@rz(d*(16+opened*12+9*lift))@rx(-7-12*drive+21*lift)
   origin=mix(chest+cr@rel(u,'Chest'),shoulder,.43)+cr@A(d*.001,.002+.023*lift,-.014-.062*lift)
   bones[cap]=origin,ar
   bones[tip]=origin+ar@rel(tip,cap),ar@rz(d*(opened*10+4*lift))@rx(-10*drive-8*lift)
  else:
   root='Tail'+k;tip='Fly'+k
   wind=sin(phase+(1.13 if d<0 else 0));wind=wind if step or name in ('Ready','Guard') else sweep
   a=ry(99+.22*yaw+7*wind+8*drive)@rx(pitch*.35-4)@rz(2+5*wind+18*drive)
   at=chest+cr@rel(root,'Chest')
   lag=sin(phase-1.24+d*.55) if step or name in ('Ready','Guard') else act(e,name,max(0,t-94),dur)[-1]
   bones[root]=at,a;bones[tip]=at+a@rel(tip,root),a@ry(6+lag*13)@rz(9*lag+17*drive-14)
  U,F,B='Thigh'+k,'Shin'+k,'Foot'+k
  hip=pelvis+pr@rel(U,'Pelvis');foot=feet[k]
  kdir=A(.345*d,fall*2+.13,1-fall*.94)
  if brk and d==-1:kdir=mix(kdir,A(-.098,-.61,.94),brk*(1-fall))
  knee=ik(hip,foot,kdir,.421*s,.41*s);knee[1]=max(.119*s,knee[1])
  rt=frame(hip-knee,ry(12*d)@X)@rz(-d*(4.44 if e else 6.52))
  rs=frame(knee-foot,ry(12*d)@X)@rz(-d*2.7)
  bones[U]=hip,rt;bones[F]=knee,rs;bones[B]=foot,angles[k]
  qr=Rotation.from_matrix(pr.T@rt).as_rotvec()
  for nm in ['Skirt','Flap','Vent']:
   front=nm=='Flap';rear=nm=='Vent'
   coef=.78 if not front and not rear else (.84 if (qr[0]<0)==front else .24)
   R=Rotation.from_rotvec(qr*A(coef,.19,.65)).as_matrix()
   extra=drive*5+abs(sweep)*3+brk*7
   if step:extra+=4.4*abs(sin(phase-.29))
   if e:extra*=.59
   base=pelvis+pr@rel(nm+k,'Pelvis')
   bones[nm+k]=base,pr@R@rz(d*extra*.49)@rx((1 if rear else -1 if front else 0)*extra)
 return bones



def parallel_wrist(frames,ts,mv):
 # Carry the radius along the bent arm, solve the end twist over the take.
 # Avoid rolling 180 degrees on the singularity of a vertical forearm.
 for side,sign in [('L',-1),('R',1)]:
  for which,rest in [('Upper',19.92),('Fore',15.87)]:
   key=which+side
   rr=rz(sign*rest);basis=[f[key][1]@rr for f in frames];out=[basis[0]]
   for a,z in zip(basis,basis[1:]):
    ax=np.cross(a[:,1],z[:,1]);ang=degrees(atan2(np.linalg.norm(ax),a[:,1]@z[:,1]))
    out.append(rot(norm(ax),ang)@out[-1])
   spin=degrees(atan2(-out[-1][:,2]@basis[-1][:,0],out[-1][:,0]@basis[-1][:,0]))
   for ix,(f,m,t) in enumerate(zip(frames,out,ts)):
    u=t/ts[-1];r=spin*smooth(u)
    if which=='Fore' and mv in strikes:
     w,a=strikes[mv][:2];r+=sign*window(t,w*.45,w,w+a*.13,min(ts[-1],w+a+105))*13
    f[key]=f[key][0],m@ry(r)@rr.T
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
  poses=[pose(e,b,mv,t,dur) for t in ts]
  if mv in ('Crush','Dead','Broken','Finish','Recover','Pursuit','PairOne','PairTwo','Slash','Return'):parallel_wrist(poses,ts,mv)
  for t,framepose in zip(ts,poses):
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
