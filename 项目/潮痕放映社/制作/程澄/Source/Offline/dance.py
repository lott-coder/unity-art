from form import *
import pickle
from functools import lru_cache
rig,_=pickle.load(open(out/'studio.pkl','rb'));del _
lengths=dict(RoomIdle=8000,BattleIdle=4000,Guard=610,Parry=500,Dodge=500,Hit=450,HeavyHit=750,Down=1500,Victory=2000,Draw=685,Heavy=830,Project=1070,Heal=730)
def frame(d,v):
 d=unit(d);i=unit(cross(d,v));return np.stack([d,i,cross(d,i)],axis=1)
def point(k):return rig[k][1]
def axis(k):return rig[k][2]-point(k)
def ik(k,l,a,t,pole):
 u=np.linalg.norm(axis(k));v=np.linalg.norm(axis(l));d=t-a;e=unit(d);h=np.clip(np.linalg.norm(d),abs(u-v)+.5,u+v-.045)
 off=(h*h+u*u-v*v)/2/h
 return a+off*e+unit(pole-e*(pole@e))*math.sqrt(max(0,u*u-off*off)),a+h*e
def shortest(d,e):
 a,b=unit(d),unit(e);v=cross(a,b)
 return Rotation.from_quat(np.r_[v,1+a@b]).as_matrix()
def turn(axis,deg):return Rotation.from_rotvec(unit(axis)*math.radians(deg)).as_matrix()
def blink(t,points):
 return max([0]+[ramp(t,p-64,p-4)*ramp(t,p+96,p+18) for p in points])
# pose channels: hips xyz, torso pitch roll yaw, gaze, elbow vector, arm elevation, wrist offset, grip, leader pitch, roll.
B=[-1,2,84,7,1,-16,1,-2,1,9,-17,-20,-71,-.36,-12,-29,-30,27,51,-20]
H=[3,-1,80,9,-4,-23,1,-3,-4,4,-26,-8,-112,-.1,-7,-28,-21,40,55,-24]
tracks={}
def track(n,ls):
 if ls[0][0]>0:ls=[(0,B)]+ls
 if ls[-1][0]<lengths[n]:ls=ls+[(lengths[n],B)]
 tracks[n]=PchipInterpolator([v[0] for v in ls],[v[1] for v in ls])
def K(base=B,**kw):
 p=base.copy()
 for k,v in kw.items():
  j={'hip':0,'ch':3,'hd':6,'el':9,'dir':12,'wr':14,'flex':17,'strip':18}[k];p[j:j+len(v)]=v
 return p
track('Guard',[(105,K(hip=[-2,1,81],ch=[12,2,-19],el=[14,-21,-16],dir=[-76,-.29])),(220,K(H,hip=[4,-1,81.5],el=[4,-29,-5])),(265,H),(325,K(H,hip=[1,3,76],ch=[15,-2,-27],el=[4,-21,-14],dir=[-107,-.13])),(380,K(H,hip=[1,2,78],el=[7,-21,-13])),(455,K(hip=[0,0,81.7],ch=[11,2,-20],el=[7,-21,-14],dir=[-100,-.22]))])
track('Parry',[(0,H),(52,H),(86,K(H,hip=[2,2,76],ch=[14,-4,-24],el=[9,-23,-11],dir=[-115,-.1],wr=[-17,-26,-17])),(144,K(hip=[6,-3,82],ch=[9,7,-9],hd=[-4,2,-6],el=[18,-39,5],dir=[-153,-.53],wr=[-22,-23,-31],flex=[51])),(207,K(hip=[6,-1,85],ch=[4,6,-5],hd=[-2,1,-2],el=[24,-40,11],dir=[-188,-.64],wr=[-23,-21,-36])),(272,K(hip=[4,0,84],ch=[5,3,-2],el=[24,-31,-2],dir=[-167,-.48])),(384,K(H,hip=[1,1,81],ch=[12,-1,-20],el=[9,-23,-15],dir=[-95,-.27])),(470,H),(500,H)])
track('Dodge',[(47,K(hip=[2,1,79],ch=[9,5,-27],el=[14,-16,-19])),(150,K(hip=[-21,2,65],ch=[25,-17,-56],hd=[8,-7,-11],el=[12,-17,-18],dir=[-56,-.58],wr=[-19,7,-32],strip=[77,-72])),(207,K(hip=[-24,1,64],ch=[30,-13,-53],hd=[9,-9,-7],el=[15,-14,-22],dir=[-42,-.51],wr=[-17,9,-37],strip=[36,-85])),(308,K(hip=[-12,0,74],ch=[20,-4,-29],el=[16,-17,-20],dir=[-51,-.4],wr=[-24,-10,-38])),(430,K(hip=[1.4,1,85],ch=[3,3,-12]))])
for heavy in [False,True]:
 name='HeavyHit' if heavy else 'Hit';m=1.52 if heavy else 1
 track(name,[(40,K(hip=[-3,4,81],ch=[-9,3,-24],hd=[-8,4,5],el=[18,-12,-15],wr=[-19,-31,-21])),(96*m,K(hip=[-5*m,6*m,84-4*m],ch=[-14*m,7*m,-28],hd=[-17*m,4,13*m],el=[21,-8,-17],dir=[-49,-.56],wr=[-24,-23,-28],strip=[16,5])),(168*m,K(hip=[-8*m,8*m,81-7*m],ch=[-7*m,6,-28],hd=[-12,7,6],el=[25,-5,-19],dir=[-28,-.46],wr=[-28,-16,-35])),(267*m,K(hip=[-5,3,81-6*m],ch=[14*m,-4,-20],hd=[14*m,-3,-6],el=[14,-11,-23],dir=[-34,-.47],wr=[-4,-24,-28])),(370*m,K(hip=[-1,1,82],ch=[10,0,-13],hd=[7,-4,1]))])
track('Down',[(100,K(hip=[-6,9,79],ch=[-25,-5,-26],hd=[-28,7,15],el=[17,-9,-19],dir=[-29,-.38],wr=[-31,-18,-23])),(345,K(hip=[-6,20,60],ch=[-14,4,-22],hd=[-6,9,8],el=[25,-17,-9],dir=[2,-.6],wr=[-31,-3,-34])),(582,K(hip=[-3,33,11.45],ch=[-36,-8,-9],hd=[-3,-5,12],el=[18,-8,-20],dir=[-43,-.59],wr=[-14,13,-42],strip=[5,-52])),(729,K(hip=[-2,35,13.1],ch=[-24,-9,-10],hd=[13,-7,-6],el=[18,-12,-18],dir=[-65,-.46],wr=[-12,13,-42],strip=[6,-76])),(1070,K(hip=[-3,34,10.8],ch=[-43,-8,-7],hd=[-9,16,19],el=[21,-4,-17],dir=[-38,-.48],wr=[-12,12,-43],strip=[-5,-67])),(1500,K(hip=[-4,34,10.55],ch=[-46,-10,-6],hd=[-7,19,21],el=[22,-5,-19],dir=[-36,-.45],wr=[-11,12,-43],strip=[-1,-68]))])
track('Victory',[(245,K(hip=[-5,2,80],ch=[17,-5,-20],hd=[12,-9,2],wr=[9,-24,-21])),(526,K(hip=[4,0,86],ch=[-6,4,9],hd=[-5,8,-15],el=[18,-11,-20],dir=[-21,-.36],wr=[-22,-25,28],flex=[8],strip=[-42,-21])),(750,K(hip=[5,0,86],ch=[-4,3,10],hd=[-6,9,-16],el=[14,-10,-22],dir=[-10,-.31],wr=[-17,-17,37],flex=[10],strip=[-9,-51])),(1180,K(hip=[6,0,86],ch=[-2,-5,9],hd=[8,9,-24],el=[15,-9,-22],dir=[-22,-.5],wr=[-13,-21,6],flex=[9],strip=[59,-43])),(1640,K(hip=[4,0,86],ch=[-2,-3,7],hd=[-3,5,-21],el=[12,-12,-22],dir=[-38,-.45],wr=[-19,-23,-10],flex=[20],strip=[61,-32])),(2000,K(hip=[4,0,86],ch=[-1,-4,7],hd=[-2,6,-21],el=[12,-12,-22],dir=[-38,-.45],wr=[-18,-23,-12],flex=[18],strip=[65,-31]))])
track('Draw',[(90,K(hip=[-4,2,81],ch=[11,-6,-29],hd=[5,-4,-1],wr=[-24,-17,-12],strip=[53,-54])),(130,K(hip=[-2,-1,82],ch=[7,-8,5],el=[19,-15,-22],dir=[-36,-.52],wr=[-19,-38,-7],strip=[-6,-29])),(227,K(hip=[4,-4,82],ch=[10,3,26],hd=[4,1,4],el=[22,-12,-22],dir=[-12,-.63],wr=[9,-53,-2],flex=[11],strip=[-6,6])),(340,K(hip=[6,-4,81],ch=[14,8,36],el=[21,-6,-21],dir=[-3,-.57],wr=[23,-46,-6],flex=[13],strip=[1,16])),(422,K(hip=[3,-3,80],ch=[18,7,31],hd=[9,3,3],el=[20,-11,-21],dir=[-18,-.6],wr=[27,-39,-17],strip=[28,15])),(560,K(hip=[-2,1,85],ch=[6,-4,-7],wr=[-4,-30,-22],strip=[67,-13]))])
track('Heavy',[(110,K(hip=[-8,5,77],ch=[13,-15,-37],hd=[7,-5,-8],wr=[-28,-8,7],flex=[48],strip=[27,-65])),(170,K(hip=[-9,5,75],ch=[9,-12,-41],hd=[2,-4,-7],wr=[-23,-14,25],flex=[46],strip=[-44,-64])),(292,K(hip=[-3,0,84],ch=[-6,3,-5],hd=[-1,6,4],el=[19,-12,-21],dir=[-34,-.58],wr=[-14,-36,31],strip=[-43,-12])),(406,K(hip=[7,-4,79],ch=[20,9,28],hd=[6,6,9],el=[24,-9,-19],dir=[-6,-.55],wr=[12,-51,-1],strip=[-5,7])),(485,K(hip=[10,-6,73],ch=[29,11,39],hd=[12,9,8],el=[24,3,-19],dir=[9,-.52],wr=[18,-44,-22],flex=[34],strip=[19,12])),(555,K(hip=[9,-5,74],ch=[27,9,33],hd=[14,5,7],el=[24,0,-20],dir=[3,-.54],wr=[26,-31,-31],strip=[45,28])),(707,K(hip=[-3,2,83],ch=[9,-3,-10],wr=[-5,-28,-22],strip=[64,-19]))])
track('Project',[(85,K(hip=[-4,2,79],ch=[15,2,-12],el=[12,-19,-21],wr=[7,-27,-18])),(190,K(H,hip=[0,1,83],ch=[0,0,-26],el=[10,-24,-4],dir=[-134,-.1],wr=[10,-25,-11])),(303,K(hip=[5,0,86],ch=[-8,5,-30],hd=[-6,5,0],el=[15,-20,13],dir=[-162,-.16],wr=[9,-32,8],strip=[-22,16])),(540,K(hip=[4,-3,85],ch=[-2,6,-22],hd=[-4,3,0],el=[19,-27,12],dir=[-146,-.13],wr=[17,-43,3],flex=[4],strip=[-2,25])),(655,K(hip=[0,3,82],ch=[-4,1,-25],hd=[-5,1,0],el=[19,-16,7],dir=[-165,-.26],wr=[8,-34,-3],strip=[28,15])),(868,K(hip=[-3,1,80],ch=[14,-4,-14],hd=[10,1,4],el=[11,-19,-18],dir=[-94,-.44],wr=[6,-29,-14],strip=[67,-23]))])
track('Heal',[(147,K(hip=[-5,0,83],ch=[-5,-5,2],hd=[-3,-5,7],el=[18,-12,-16],dir=[-55,-.4],wr=[-28,-32,-4],flex=[5],strip=[-14,-25])),(258,K(hip=[-1,0,85],ch=[-7,1,3],hd=[-7,-3,0],el=[15,-17,-18],dir=[-74,-.28],wr=[-9,-36,-1],strip=[9,11])),(385,K(hip=[3,0,80],ch=[13,1,-6],hd=[22,6,6],el=[9,-16,-21],dir=[-95,-.25],wr=[12,-19,-10],flex=[51],strip=[46,33])),(504,K(hip=[2,0,82],ch=[9,-2,-9],hd=[11,4,4],el=[8,-16,-21],dir=[-96,-.15],wr=[9,-21,-14],strip=[44,23]))])
I=[4,1,88,-2,-4,6,-1,4,-11,12,-11,-23,-20,-.46,-10,-16,-46,16,78,-21]
def room(**kw):return K(I,**kw)
track('RoomIdle',[(0,I),(1100,room(hd=[2,7,-7],wr=[-9,-21,-43])),(1630,room(hip=[1,0,87],ch=[3,0,-5],hd=[19,7,18],el=[11,-19,-19],dir=[-65,-.41],wr=[7,-36,-25],strip=[68,-31])),(2110,room(hip=[-3,0,87],ch=[6,3,-8],hd=[25,9,16],el=[12,-20,-18],dir=[-97,-.16],wr=[19,-37,-28],flex=[6],strip=[65,-37])),(2450,room(hip=[-3,0,87],ch=[6,3,-8],hd=[24,8,16],el=[12,-20,-18],dir=[-97,-.16],wr=[21,-36.8,-17],flex=[5],strip=[71,-32])),(2890,room(hip=[-2,0,87],ch=[6,3,-8],hd=[22,6,17],el=[12,-20,-18],dir=[-97,-.16],wr=[18,-38,-12],strip=[73,-45])),(3550,room(hip=[-4,1,87],ch=[1,-1,0],hd=[4,-8,6],el=[12,-13,-22],dir=[-54,-.42],wr=[1,-24,-35])),(4120,room(hip=[-5,1,87],hd=[-5,-11,-2],wr=[-7,-15,-44])),(5130,room(hip=[-5,1,87],hd=[-4,-9,-2],wr=[-8,-15,-45])),(5710,room(hip=[-2,1,87],ch=[1,3,-5],hd=[-1,-4,-32])),(6700,room(hip=[4,1,87.5],ch=[0,-4,-4],hd=[3,1,-33])),(7520,I),(8000,I)])
track('BattleIdle',[(0,B),(830,K(hip=[-3,2,82.7],ch=[9,-1,-18],hd=[3,-4,3],el=[11,-18,-19],dir=[-78,-.34],wr=[-11,-32,-25],flex=[39])),(1760,K(hip=[3,1,84],ch=[6,4,-22],hd=[0,3,-2],el=[12,-21,-16],dir=[-86,-.29],wr=[-9,-32,-28],flex=[31])),(2500,K(hip=[3,1,83],ch=[9,3,-20],hd=[3,2,0],el=[12,-18,-19],dir=[-81,-.31],wr=[-8,-31,-26],flex=[34])),(3090,K(hip=[0,2,83],ch=[8,1,-17],hd=[1,-1,2],el=[9,-19,-18],dir=[-74,-.3],wr=[-6,-30,-24],flex=[23])),(3750,B),(4000,B)])
def solve(n,t):
 T=lengths[n];u=t/T;room=n=='RoomIdle';idle=n.endswith('Idle');down=n=='Down';win=n=='Victory'
 t=min(T,t)
 get=lambda tt:tracks[n](tt%T if idle else max(0,min(T,tt)))
 p=get(t);pre=get(t-70);lag=get(t-137)
 z=p-pre;follow=pre-lag
 envelope=1 if idle else ramp(t,0,72)*ramp(t,T,T-110)
 phase=2*pi*u*(3 if room else 2)
 breath=(sin(phase-.8)+.23*sin(2*phase+.13))*envelope
 p[2]+=.49*breath;p[3]-=1.2*breath
 if not idle: p[2]-=.49*breath;p[3]+=1.2*breath
 if n=="Parry":envelope*=ramp(t,52,96);breath*=ramp(t,52,96)
 close=blink(t,[863,2045,3400,5250,5496,7250] if room else [565,2650] if idle else [310,1304] if win else [64,344] if n in ('Hit','HeavyHit','Down') else [400] if n=='Heal' else [158] if n=='Dodge' else [])
 if down:close=max(close,ramp(t,600,1050))
 rest={};pos={};rot={}
 def place(k,rotmat=None,position=None,shift=None):
  par,start,end=rig[k];a=rot[par] if par else np.eye(3)
  v=pos[par]+a@(start-point(par)) if par else start
  rot[k]=rotmat if rotmat is not None else a
  pos[k]=position if position is not None else v if shift is None else v+a@shift
  return pos[k]
 def move(k,mat):return place(k,rot[rig[k][0]]@mat)
 place('Root');place('Hips',R(*(p[3:6]*[.27,.34,.39])),p[:3]);place('Spine',R(*(p[3:6]*[.66,.71,.74])));place('Chest',R(*p[3:6]))
 place('Neck',R(*(p[6:9]*.53+p[3:6]*.47)));place('Head',R(*p[6:9]));place('ChestPoint')
 kfall=ramp(t,312,680) if down else 0
 for s in [1,-1]:
  a=side(s);k='Thigh'+a;l='Shin'+a
  first=place(k)
  foot=A([s*(12.9 if room else 19),-s*(2 if room else 12),9.])
  if down:foot=mix(foot,A([s*13+9,-45 if s>0 else -28,9]),kfall)
  knee,toe=ik(k,l,first,foot,A([s*(.31-.16*kfall)+.08*kfall,-1,.66*kfall]))
  for h,v,d in [(k,knee-first,first),(l,toe-knee,knee)]:place(h,frame(v,X)@frame(axis(h),X).T,d)
  place('Foot'+a,R(0,0,s*(5 if room else 13)),toe)
  place('Brow'+a,shift=Z*(.12*s-.26*(not room)+.18*close*(not idle)+.33*s*win))
  place('LidTop'+a,shift=-Z*2.17*close);place('LidLow'+a,shift=Z*2.17*close)
  place('Smile'+a,shift=Z*((-.22 if not room else .015)+win*ramp(t,215,550)*.53-.41*close*(not idle)-.24*kfall))
  sw=(3.75*sin(phase+.87*s)+.75*sin(2*phase)) if idle else 1.34*z[2]-.69*follow[2]+.37*z[6]
  move('Bob'+a,R(sw*envelope,(sw*.71+s*1.2-.36*z[8])*envelope,.45*z[8]*envelope))
  move('Vent'+a,R((.8*z[2]-1.05*follow[2]+.22*z[5]*s+breath*3)*envelope,s*2.5*breath+z[0]*.44,z[5]*-.16*envelope))
 place('SweepPoint')
 move('Fringe',R((.29*z[6]-.44*follow[6]+breath*1.11)*envelope,.11*z[8]*envelope))
 move('Scarf',R(np.clip(-.54*z[3]+.23*follow[3]-abs(breath)*3,-14,1.8),.43*z[5]-.22*follow[5]+breath*3))
 move('Ticket',R(-.23*z[5]-1.7*breath,-2.1*breath,-.12*z[5]))
 gaze=1.36*(ramp(t,1150,1250)-ramp(t,3110,3270))-1.49*(ramp(t,4970,5080)-ramp(t,6770,6970)) if room else .46*sin(4*pi*u)*envelope
 place('Gaze',shift=(X*gaze+Z*((-.61 if room else -.21)*envelope))*(1-close))
 for s in [1,-1]:
  a=side(s);ar='Arm'+a;fr='Fore'+a;ha='Hand'+a
  move('Clavicle'+a,R(0,-s*(breath*.98+.072*(p[16]+28) if s<0 else .11*(p[11]+17)),s*min(2,(p[15]+29)*.25)))
  sh=place(ar)
  if s==1:
   el=sh+unit(p[9:12])*np.linalg.norm(axis(ar));phi=np.deg2rad(p[12])
   wr=el+unit(A([sin(phi),p[13],-cos(phi)]))*np.linalg.norm(axis(fr))
   rm=frame(wr-el,-Y)@frame(axis(fr),-Y).T
  else:
   el,wr=ik(ar,fr,sh,sh+p[14:17]+Z*max(0,15.35-sh[2]-p[16]),A([-.91,.91,-.78]))
   rm=frame(wr-el,-X)@frame(axis(fr),-X).T
  place(ar,shortest(axis(ar),el-sh),sh);place(fr,rm,el)
  handrot=rm@turn(Y,(-7*s+sin(phase-.5)*3.5*envelope))
  place(ha,handrot,wr)
  d=unit(axis(fr));ax=cross(d,unit(cross(Y,d)))
  for j,f in enumerate(['Index','Middle','Ring','Little','Thumb']):
   curl=(p[17]+3*j if j!=4 else 11) if s==1 else (p[17]*.77+3.3*j if j not in (4,0) else 11 if j==0 else 4)
   move(f+'1'+a,turn(ax,s*curl));move(f+'2'+a,turn(ax,s*curl*.87))
 place('ReelBrace');place('ReelFace')
 spin=0
 if room:spin=65*ramp(t,2090,2510)+12*ramp(t,2460,2900)-77*ramp(t,5490,7420)
 elif idle:spin=13*sin(4*pi*u)+28*(ramp(t,2650,3070)-ramp(t,3120,3720))
 elif n in ('Project','Parry','Heal','Guard'):spin=(720 if n=='Project' else -360 if n=='Heal' else 360)*ramp(t,50,T*.91)
 else:spin=32*sin(pi*u)*envelope
 move('ReelSpin',R(0,spin,0))
 place('FilmOut')
 for i in range(9):
  key='Leader%02d'%i if i!=8 else 'FilmTip'
  pp=get(t-14*i*(1 if idle else envelope))
  pitch=pp[18]+(11+envelope*4)*sin(i*.7+(phase if idle else 5*u)*1.0)*(1-.55*kfall);yaw=pp[19]+12*cos(i*.71+(phase if idle else 4*u))
  if idle:pitch=pp[18]+11*sin(i*.7+phase)
  if not idle:
   pitch=mix(pp[18]+11*sin(i*.7),pitch,envelope)
   yaw=mix(pp[19]+12*cos(i*.71),yaw,envelope)
  if down:pitch=mix(pitch,-9+8*cos(i*.9),kfall)
  place(key,R(z=yaw)@R(x=pitch)@R(y=23+6*i))
 assert len(pos)==len(rig)
 return A([np.c_[rot[k],pos[k]-rot[k]@point(k)] for k in rig],np.float32)
def collect():
 result={}
 for n,T in lengths.items():
  times=np.arange(0,T+1/6,1000/60)
  if T-times[-1]>.5:times=np.r_[times,T]
  else:times[-1]=T
  mats=A([solve(n,t) for t in times]);result[n]=(times,mats)
  if n.endswith('Idle'):print(n,'return',np.max(abs(mats[0]-mats[-1])))
  print(n,len(times),flush=True)
 pickle.dump(result,open(out/'motion.pkl','wb'),protocol=4)
if __name__=='__main__':collect()
