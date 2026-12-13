from form import *
import math
from scipy.spatial.transform import Rotation
moves=[{11:1,12:2},{21:1,22:1},{31:1,32:1},{41:2,42:1,43:2},{51:2,52:1,53:3}]
common={'Idle':96,'Hit':12,'ParryMid':5,'ParryEnd':21,'Break':18,'Down':60,'Rise':15,'Exit':29}
def clips(i):
 for phase in range(2 if i==4 else 1):
  for key,length in list(common.items())+[(f'M{m}_{j+1}',30) for m,n in moves[i].items() for j in range(n)]:
   yield key+('P2' if phase else ''),length
 if i==4:yield 'OpenScreen',29
def ramp(t):
 t=min(1,max(0,t));return t*t*(3-2*t)
def curve(t,*poses):
 for (x1,y1),(x2,y2) in zip(poses,poses[1:]):
  if t<=x2:return mix(y1,y2,ramp((t-x1)/(x2-x1)))
 return poses[-1][1]
def pose(i,bones,key,n,frame):
 t=frame/n;P=key.endswith('P2');k=key.removesuffix('P2')
 atk=k.startswith('M');m,beat=map(int,k[1:].split('_')) if atk else (0,0)
 a1=beat%2==1;wave=m in [31,42,52];buff=m in [21,32]
 loop=k in ['Idle','Down']
 def motion(delay=0):
  f=frame-delay
  wind=curve(f,(0,0),(3,-.13),(9,.96),(12,1),(15,0)) if atk else 0
  swing=curve(f,(0,0),(12,0),(15,1),(17,1.064),(20,.81),(24,.593),(28,-.065),(30,0)) if atk else 0
  bounce=0;fall=0;out=0
  if k=='Hit':bounce=curve(f,(0,0),(2,.46),(5,.262),(9,-.05),(12,0))
  if k=='ParryMid':bounce=curve(f,(0,0),(1,.38),(2,.567),(4,.19),(5,0))
  if k=='ParryEnd':bounce=curve(f,(0,0),(3,1.05),(6,.92),(10,.445),(15,-.131),(19,.043),(21,0))
  if k=='Break':
   bounce=curve(f,(0,0),(2,.792),(6,.116),(11,0))
   fall=curve(f,(0,0),(2,-.04),(12,1.08),(16,.98),(18,1))
  if k=='Down':fall=1
  if k=='Rise':fall=curve(f,(0,1),(3,1.019),(10,-.079),(15,0))
  if k=='Exit':
   bounce=curve(f,(0,0),(4,1),(9,.29),(13,0))
   fall=curve(f,(0,0),(4,-.05),(16,1))
   out=curve(f,(0,0),(10,0),(19,.145),(29,1))
  return wind,swing,bounce,fall,out
 W,A,B,F,E=motion()
 def follow(delay):
  if loop:return motion()
  x=motion(delay);return [mix(r,s,ramp((frame-n+max(2,delay+1))/max(2,delay+1))) for r,s in zip(x,(W,A,B,F,E))]
 def osc(phase=0,h=1):
  return (sin(t*T*h+phase)-sin(phase))*(1 if k=='Idle' else .27 if k=='Down' else 0)
 def lilt(j=0,h=1):return sin(t*T*h+j)*(1 if k=='Idle' else .2 if k=='Down' else 0)
 def glance(j=0):
  u=(t+j)%1
  return curve(u,(0,0),(.22,0),(.276,-1),(.36,-1),(.483,.31),(.62,0),(.87,.12),(1,0)) if k=='Idle' else 0
 R={};pos={};sc={}
 def move(name,x=0,y=0,z=0,offset=None,scale=None):
  assert name in bones
  R[name]=[x,y,z]
  if offset is not None:pos[name]=offset
  if scale is not None:sc[name]=scale
 # Exit is local, no root displacement
 D=[1.83,1.72,2.01,3.21,3.58][i]
 if i==0:
  side=1 if a1 else -1
  W*=.953 if m==12 else 1;A*=1.12 if m==12 and beat==2 else 1
  move('Breast',-19*W+31*A-34*B+36*F+4*osc(.3,2),-10*W*side+6*B-21*F+4*osc(),8*side*(W-A)+21*B+62*E,
   [.051*side*(A-W)+.045*osc(),.126*W-.222*A+.237*B,.155+.071*osc(0,2)+.138*W-.119*A+.173*B-.421*F-D*E])
  w,u,v,f,o=follow(.66)
  move('Head',-23*w-5*u-21*v+12*f+5*glance(.18),7*osc(.5),-14*w*side+11*u*side+22*glance(),[0,.047*w-.117*u+.047*v,.012*w+.041*u])
  move('Mandible',21*W-11*A+16*B-7*F+4*glance(-.02))
  w,u,v,f,o=follow(2.75)
  move('Rudder',-17*w+14*u+29*v-14*f+8*osc(.44,2),0,11*osc(.22)+15*v)
  for s,c in sides():
   h=sin(4*T*t+.34*s) if k=='Idle' else 0
   move('Wing'+c,9*W-14*A+6*B,-s*(29*W-32*A+(14+24*s)*B-34*F+13*h),s*(7*W-17*A+27*B-12*F))
   w,u,v,f,o=follow(1.9)
   move('Fan'+c,-7*u+11*v,-s*(14*w-14*u+(8+12*s)*v-15*f+12*osc(-1.1,4)),s*(9*w-12*u+23*v))
   move('Foot'+c,24*u-48*v+19*w+36*f+11*osc(s),-s*(13*v+17*f))
   move('Tie'+c,19*u+33*v-16*w-8*f+10*osc(s,2),s*(12*w-23*v+19*f))
 elif i==1:
  hide=m==21
  tuck=(.42*W+A) if hide else 0
  H=0 if hide else A
  move('Shell',-9*W+12*H-17*B+11*F+2*osc(),5*W-7*H+12*B+6*F,-14*W+13*H+16*B-16*F,
       [0,.038*W-.072*H+.096*B+.05*tuck,.022*osc(0,2)-.051*W+.07*H+.068*B-.154*F-.114*tuck-D*E])
  w,u,v,f,o=follow(2.3)
  move('Spool',-9*w+6*u-23*v+24*f+3*osc(.25),-11*v+7*f+6*osc(),12*w-19*v-5*osc(.2),[0,-.19*tuck,.08*v-.111*tuck])
  for s,c in sides():
   main=s<0
   move('Stalk'+c,17*W-9*H-32*B+45*F+5*glance(s*.056),s*(14*B+24*F-16*tuck+8*osc(.3*s,2)),7*glance(),[0,.012*tuck,-.137*tuck])
   move('Arm'+c,(-42*W+6*H if main else -17*W+12*H)-34*B-25*F+12*tuck+2*osc(.71*s),s*(-13*W+9*H-21*B+13*F),s*(12*W-29*H+28*B-28*tuck),[0,0,(.149 if main else .065)*max(0,1-W*.45-B*.3)])
   w,u,v,f,o=follow(1.1)
   move('Pincer'+c,(-11*w-51*H if main else 14*w-9*H)+16*v-49*f-39*tuck+3*osc(s),s*(19*w+24*v+18*tuck),s*(-19*w+16*v-21*tuck))
   move('Grip'+c,-13*W+12*H,s*(-23*W+11*H-41*B-8*F+6*tuck+7*glance(.11*s)))
   for j in range(3):
    mn='Leg'+c+str(j);ax=np.array([s*(.511+j*.165),-.39+j*.431,.009])-bones[mn][0]
    deg=[4*F-7*E,s*(2*W-2*H+4*B+8*F+2*tuck+11*E+.61*osc(j*.6,2)),s*(6*F+3*B)]
    move(mn,*deg,ax-Rotation.from_euler('xyz',deg,degrees=True).apply(ax)-Z*D*E)
 elif i==2:
  aid=m==32;wash=A if not aid else -.28*A
  sx=1-.137*W+.191*wash+.073*A+.074*B+.063*F+.046*osc(.58,2)
  move('Bell',9*W-12*wash-24*B+18*F+4*osc(),-9*W+11*B+12*F+3*osc(.84),21*W-29*wash+14*B-21*F+7*osc(),
   [.077*osc(),.071*W-.066*wash+.231*B,.144+.067*osc(0,2)+.133*W-.087*wash+.149*B-.603*F-D*E],[sx,sx,1.0+.232*W-.161*wash+.219*B-.317*F-.072*osc(.2,2)])
  w,u,v,f,o=follow(1.83)
  bsize=1+.811*A+.219*W if aid else 1+.54*A+.254*W
  move('Lamp',11*w-15*u+27*v-9*f+5*osc(.34,2),6*osc(.68),13*A,[0,-.103*A,.011*W],[bsize,bsize,1+.15*A])
  for j in range(8):
   ph=T*(j+.5)/8+.148;rot=a([cos(ph),sin(ph),0])
   for jj in range(4):
    w,u,v,f,o=follow(.15+jj*.48)
    strength=([11,7,-8,9][jj]*w+[-36,-22,7,21][jj]*u*(.42 if aid else 1)+[-27,-16,17,11][jj]*v+[39,26,15,15][jj]*f)
    dx=rot*(strength+(8+jj*1.92)*osc(j*.78-jj*.63,2))
    move('Strip%d_%d'%(j,jj),dx[0]+9*v,dx[1],5*osc(ph,2)+7*v)
 elif i==3:
  sign=1 if a1 else -1
  big=m==42;cut=m==43
  lean=-13*W+21*A-32*B+53*F+1.61*osc()
  hipoff=a([.029*osc()+.063*B-.068*F,.074*W-.091*A+.123*B+.24*F,-.011-.064*W-.02*A-.091*B-.572*F+.01*osc(0,2)])
  move('Waist',0,0,0,hipoff-Z*D*E)
  move('Coat',lean,5*sign*W-12*B+14*F+1.8*osc(),sign*(-32*W+34*A)-29*B+7*F+2*osc())
  w,u,v,f,o=follow(.85)
  move('Mask',-9*w-12*u-28*v+18*f+3*osc(.28,2),-12*w*sign+17*v+7*glance(.1),sign*(23*w-21*u)+8*v+17*glance())
  for s,c in sides():
   # 2-link solution, knee toward the front and away from the coat
   h=bones['Thigh'+c][0];j=bones['Shin'+c][0];e=a([s*.182,-.025,.207])
   ab=j-h;bc=e-j;L=np.linalg.norm(ab);M=np.linalg.norm(bc);o=h+hipoff
   d=e-o;ll=min(np.linalg.norm(d),L+M-.000001);axis=unit(d)
   q=unit(np.cross(axis,np.cross(a([s*.209,-1,0]),axis)));x=(ll*ll+L*L-M*M)/(2*ll);K=o+axis*x+q*sqrt(max(0,L*L-x*x))
   def orient(u,v):
    ax=np.cross(u,v);return Rotation.from_rotvec(unit(ax)*atan2(np.linalg.norm(ax),u@v))
   U=orient(ab,K-o);V=orient(bc,e-K)
   move('Shoe'+c,offset=-D*E*Z)
   move('Thigh'+c,*U.as_euler('xyz',degrees=True));move('Shin'+c,*(U.inv()*V).as_euler('xyz',degrees=True))
   right=s<0;power=1 if right or big else .55;zsign=sign if right else -sign
   move('Sleeve'+c,(-8*W-(52 if big else 48)*A)*power+27*B-7*F+2*osc(s),-s*((47 if big else 36)*W+11*A+53*B-24*F+3*osc(s)),(-24*W+34*A)*zsign*power+23*s*B)
   w,u,v,f,o=follow(.84)
   if right:
    move('Cuff'+c,31*w-11*u-51*v-76*f+3*osc(.48),(-26 if big else -9)*w+(-40 if cut else -22)*u*sign+29*v-54*f,-31*w*sign+23*u*sign+18*v)
    move('Glove'+c,-32*w+43*u-31*v-51*f,27*w-36*u-39*v,-18*w+31*u)
    w,u,v,f,o=follow(1.79)
    move('Stubs',-13*w+16*u-42*v,15*w+41*u*sign-57*v+41*f+6*glance(.2),22*u+7*osc(0,2))
   else:
    move('Cuff'+c,9*w-37*u-32*v+17*f+4*osc(.2),-14*w-28*v+26*f-32*(w+u) if big else -21*w-29*v+26*f,26*w-17*u)
    move('Glove'+c,-23*w+19*u+19*v+6*osc(.9),17*f)
   if right and (atk or k in ('Break','Down','Rise','Exit')):
    coatR=Rotation.from_euler('xyz',R['Coat'],degrees=True)
    h=bones['Sleeve'+c][0];j=bones['Cuff'+c][0];e=bones['Glove'+c][0]
    ab=j-h;bc=e-j;L=np.linalg.norm(ab);M=np.linalg.norm(bc)
    pull=a([-.674,-.031,.277]) if a1 else a([-.215,-.491,.411])
    launch=a([-.073,-.731,-.083]) if a1 else a([-.624,-.415,-.243])
    if big:pull=a([-.569,-.133,.456]);launch=a([-.489,-.511,-.223])
    if cut:pull[2]-=.212;launch[2]+=.175
    drop=a([-.295,-.399,-.547])
    alpha=min(1,max(0,W+A+F));wrist=(coatR.apply(e-h))*(1-alpha)+pull*max(W,0)+launch*A+F*drop
    l=min(np.linalg.norm(wrist),L+M-.009)
    axis=unit(wrist)
    pole=mix(coatR.apply(ab),a([-.71,.213,-1.0]),alpha)
    q=unit(np.cross(axis,np.cross(pole,axis)));x=(l*l+L*L-M*M)/(2*l);el=axis*x+q*sqrt(max(.00001,L*L-x*x))
    U=orient(ab,el);V=orient(bc,axis*l-el)
    handR=Rotation.from_euler('xyz',[-17*W+38*A+62*F,23*W-39*A+31*F,19*W+23*A],degrees=True)
    move('Sleeve'+c,*(coatR.inv()*U).as_euler('xyz',degrees=True))
    move('Cuff'+c,*(U.inv()*V).as_euler('xyz',degrees=True))
    move('Glove'+c,*(V.inv()*handR).as_euler('xyz',degrees=True))
    w,u,v,f,o=follow(1)
    move('Stubs',-15*w+18*u,14*w-16*u*sign-21*f,11*sign*u)
   for j in range(4):
    w,u,v,f,o=follow(2.11+j*.38)
    move('Train'+c+str(j),9*w+15*u-16*v+(4+j*4)*f+4*osc(.41*j+s),s*(11*w+14*u+31*v+30*f+2*osc(.37*j)),sign*(-12*w+19*u)+s*10*v,scale=[1,1,1-.39*F])
 else:
  p=curve(frame,(0,0),(4,.021),(21,1.022),(26,.997),(29,1)) if k=='OpenScreen' else float(P)
  if m==53 and beat==3:W*=1.13;A*=1.187
  move('Hull',(-14 if wave else 9)*W+(14 if wave else -10)*A-17*B+13*F+2.71*osc(),-8*B+11*F+3*osc(.34),
   (8*W-7*A)*(1 if a1 else -1)+8*B+7*F+3*osc(.5),[.043*osc(),.124*W-.218*A+.15*B-.082*F,.265+.052*osc(.21,2)+.15*W+.098*A+.214*B-.478*F-D*E])
  move('Jaw',-4*W+14*A+6*B-2*F+1.5*osc(.62),0,0,[0,-.021*A,-.045*A])
  w,u,v,f,o=follow(1.68);move('Tail',22*w-26*u+19*v-22*f+11*osc(.48,2),0,29+7*osc()+7*f)
  w,u,v,f,o=follow(3.61);move('Flukes',18*w-14*u+32*v-19*f+17*osc(-1.02,2),-11*v+8*osc(.36),9+7*osc(.58))
  move('Gallery',4*W-4*A-9*B+4*F,4*B,2*osc())
  move('Screen',-.65*W+4*A-16*B+7*F,0,0,None,[1,1,.112+.888*p])
  for s,c in sides():
   move('Rail'+c,offset=[0,0,-.803*(1-p)])
   w,u,v,f,o=follow(1.24)
   move('Fin'+c,12*w-13*u-27*v+8*f+5*osc(s*.21,2),-s*(-9*w+(46 if wave else 28)*u+67*v+62*f+7*osc(.38,2)),s*(19*w-24*u-61*v-45*f+6*osc(.94)))
 return {name:np.r_[pos.get(name,O),R.get(name,(0,0,0)),sc.get(name,(1,1,1))] for name in bones if name!='Base' and not name.startswith('FX_')}
if __name__=='__main__':
 cuts={}
 for i,name in enumerate(ids):
  with open(base/'校验'/(name+'.dat'),'rb') as f:_,_,bones,_=pickle.load(f)
  cuts[name]=[];data=[];x=0
  for key,n in clips(i):
   rows=[pose(i,bones,key,n,f) for f in range(n+1)]
   if key in ['Idle','IdleP2','Down','DownP2']:assert np.allclose(list(rows[0].values()),list(rows[-1].values()))
   cuts[name].append(dict(name=key,start=x,end=x+n))
   data+=rows;x+=n+1
  print(name,len(cuts[name]),len(data))
  np.savez(base/'校验'/(name+'.npz'),**{b:np.stack([r[b] for r in data]) for b in data[0]})
 (base/'源件/Cuts.json').write_text(json.dumps(cuts,indent=2))






