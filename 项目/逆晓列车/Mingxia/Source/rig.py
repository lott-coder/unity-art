import bpy,os,json,math
from math import *
from collections import defaultdict
from mathutils import Vector as V,Quaternion,Euler
rig=bpy.data.objects['Mingxia'];sc=bpy.context.scene;out=bpy.path.abspath('//exports/')
bones={b.name:(b.head_local*100,b.parent.name if b.parent else None) for b in rig.data.bones}
sides=[(-1,'R'),(1,'L')]
origin=V((0,0,0));I=Quaternion()
def rot(x=0,y=0,z=0):return Euler((radians(x),radians(y),radians(z)),'XYZ').to_quaternion()
def sm(t):t=max(0,min(1,t));return t*t*(3-2*t)
def mix(a,b,t):return a+(b-a)*t
def seq(t,*pairs):
 a,x=pairs[0]
 for b,y in pairs[1:]:
  if t<=b:return mix(x,y,sm((t-a)/(b-a)))
  a,x=b,y
 return x
def vec(t,*pairs):
 return seq(t,*[(t,V(v)) for t,v in pairs])
def ramp(t,a,b):return sm((t-a)/(b-a))
def pulse(t,a,b,c,d):return ramp(t,a,b)-ramp(t,c,d)
def rest(b):return bones[b][0]
def position(b):
 p,par=bones[b];a,q=world[par];return a+q@(p-rest(par))
def add(b,q=I,loc=None,scale=(1,1,1)):
 p,par=bones[b]
 if loc is None:loc=position(b)
 a,r=world[par];ri=r.inverted()
 world[b]=loc,q
 curves[b]=(tuple(((ri@(loc-a))-(p-rest(par)))*.01),tuple(ri@q),tuple(scale))
def local(b,q=I,off=(0,0,0),scale=(1,1,1)):
 a,r=world[bones[b][1]]
 add(b,r@q,position(b)+r@V(off),scale)
def ik(first,second,end,target,pole,frame):
 p=position(first);l1=(rest(second)-rest(first)).length;l2=(rest(end)-rest(second)).length
 d=target-p;dist=max(abs(l1-l2)+.1,min(d.length,l1+l2-.025));direction=d.normalized()
 arm=(l1*l1+dist*dist-l2*l2)/(2*dist)
 perp=(pole-direction*pole.dot(direction)).normalized()
 joint=p+direction*arm+perp*sqrt(max(0,l1*l1-arm*arm))
 tip=p+direction*dist
 def align(a,b,dir):
  src=frame@(rest(b)-rest(a))
  return src.rotation_difference(dir)@frame
 qr=align(first,second,joint-p);qs=align(second,end,tip-joint)
 add(first,qr);add(second,qs,joint)
 return qs,tip
def detach(name,pos,rx,ry,rz,size):
 add(name,rot(rx,ry,rz),V(pos),(size,)*3)
def body(P):
 global world,curves
 world={'Root':(origin,I)};curves={}
 a=P['wave'];spin=P['spin'];base=rot(z=spin);yaw=P['yaw'];lean=P['lean'];tilt=P['tilt'];nod=P['nod'];ticket=P['ticket'];dive=P['dive']
 hip=base@P['hip']
 for s,d in sides:
  if P[d+'f'].z<9.01 and not P[d+'toe']:
   diff=P['hip']+rot(z=yaw*.34)@V((s*8,0,0))-P[d+'f']
   hip.z=min(hip.z,9+sqrt(max(0,81.03**2-diff.x**2-diff.y**2))-.32)
 hq=base@rot(lean*(.18+.71*dive),tilt*.24,yaw*.34)
 add('Hips',hq,hip)
 local('Hem',rot(-29*sm(dive*1.77)))
 add('Spine',base@rot(lean*(.6+.4*dive),tilt*.58,yaw*.64))
 chest=base@rot(lean,tilt,yaw);add('Chest',chest)
 add('Neck',base@rot(lean*(.61+.39*dive)+nod*.4*(1-dive),tilt*.74,yaw*.68+P['look']*.36))
 add('Head',base@rot(lean*.25+nod,tilt*.36+P['roll'],yaw*.23+P['look']))
 local('Blink',scale=(1,1,1-.999*P['blink']))
 local('Lid',scale=(1,1,max(.0001,sm((P['blink']-.7)/.26))),off=(0,1.67*(1-sm((P['blink']-.7)/.26)),0))
 local('Look',off=(P['iris'],0,P['eyeZ']))
 local('Brow',off=(0,-.03,P['brow']))
 for s,d in sides:
  ft=P[d+'f'];legframe=base@rot(z=s*8)
  qs,tip=ik('Thigh_'+d,'Knee_'+d,'Foot_'+d,base@ft,base@V((s*.26,-1,.02)),legframe)
  add('Foot_'+d,base@rot(P[d+'toe'],0,s*9+P[d+'twist']),tip)
  goal=base@P[d+'h']
  lift=sm((goal.z-hip.z-35)/46);fw=sm((-P[d+'h'].y-24)/40)
  add('Clavicle_'+d,chest@rot(0,-s*lift*12,-s*fw*10))
  pole=base@V((s*(.73+.42*fw),1.22-.69*fw,-.32-1.05*fw-lift*.76))
  frame=base@rot(-32*fw-lift*55,s*lift*5,yaw*.42)
  fore,tip=ik('Arm_'+d,'Elbow_'+d,'Hand_'+d,goal,pole,frame)
  hand=fore@rot(-7+P[d+'w'],s*3,s*8)
  if d=='R':hand=hand.slerp(base@rot(-117,-8,14),ticket)
  add('Hand_'+d,hand,tip)
  for j in range(4):local('Finger'+d+str(j),rot(-3,s*(P['curl']*(38+4*j)-ticket*8),0))
  for j in range(3):
   f=P['flow'];v=P['wind'];sway=sin(a-j*.85+1.2*s)
   local('Silk'+d+str(j),rot(f*(.7 if not j else .16)+sway*(2.9 if j else 1.91)+-dive*(52 if not j else 3),v*(.36 if not j else .24)+cos(a-j*.83)*2.9,-v*.32+s*3.3*sin(a-j*.99+s)))
 for j in range(4):
  local('Tail'+str(j),rot((P['flow']*.69 if not j else P['flow']*.14)+2.81*sin(a-j*.94)-dive*(19 if not j else -8),3.67*sin(a-j*1.08)-P['wind']*.34+dive*(49 if not j else 8),-P['wind']*.34+cos(a-j*.84)*2.48),off=(0,-10.42*dive if not j else 0,0))
 local('Ticket',rot(95,-4,-11),(.41,-4.16,-2.07),scale=(max(.0001,P['show']),)*3)
 for k in ['Arc_L','Arc_R','SunWheel']:
  v=P[k];detach(k,v[:3],*v[3:6],max(.0001,v[6]))
 return curves
def defaults(kind,t):
 a=t*tau;sun=kind=='Sun'
 return dict(hip=V((0,0,87)),lean=5,tilt=0,yaw=13,look=-3,nod=-.5,roll=0,spin=0,blink=0,brow=0,iris=0,eyeZ=0,
  Lh=V((27,-12,87)),Rh=V((-28,-16,87)),Lf=V((13,-9,9)),Rf=V((-14,9,9)),Ltoe=0,Rtoe=0,Ltwist=0,Rtwist=0,Lw=0,Rw=0,curl=.33,flow=3,wind=0,dive=0,wave=a,ticket=0,show=0,
  Arc_L=V((51,11,110+3*cos(a),-12,78,13,int(kind=='Arc'))),Arc_R=V((-50,8,99+3*sin(a),15,-71,-17,int(kind=='Arc'))),SunWheel=V((51,18,113+3*cos(a),-9,4*sin(a),18,int(sun))))
def idle(kind,t):
 P=defaults(kind,t)
 a=t*tau;u=sin(3*a);v=sin(2*a-.53);s=sin(a-.47)
 check=pulse(t,.601,.681,.821,.884);pull=pulse(t,.541,.607,.883,.948)
 shift=seq(t,(0,-.3),(.11,-.46),(.22,.82),(.45,.69),(.57,-.7),(.745,-.86),(.94,-.3),(1,-.3))
 glance=seq(t,(0,0),(.06,0),(.103,1),(.175,1),(.231,0),(.328,0),(.39,-.79),(.466,-.63),(.55,0),(.94,0),(1,0))
 P.update(wave=a*3,lean=2-1.42*u+3.2*pull,tilt=-2.47*shift+.47*v,yaw=8.8+3.39*v-9*pull,roll=1.55*s+2.4*check,look=-2+12*glance-9*pull+1.3*v,nod=.2-1.62*u+13*pull+12*check+7.22*pulse(t,.55,.583,.61,.665)+6*pulse(t,.845,.873,.9,.92),iris=.24*glance-.13*pull,eyeZ=-.28*pull+.039*v,brow=.17*glance+.32*check,hip=V((3.99*shift,.48*v,88.74+.39*u-.73*(1-abs(shift)))),curl=.23+.19*pull,wind=4*s,flow=1.51+2.3*v)
 for n in [.082,.306,.336,.538,.73,.915]:
  P['blink']+=pulse(t,n-.005,n,n+.003,n+.011)
 P['Lf']=V((11.8,-6.1,9));P['Rf']=V((-12.2,5.9,9))
 P['Lh']=V((25.88+3.45*shift+1.6*s,-8.6+1.54*v,86.3+.67*u+2.65*pull))
 if kind=='Arc':P['Lh']+=V((3,-8,5.7))
 if kind=='Sun':P['Lh']+=V((7,-11,12))
 P['Rh']=vec(t,(0,(-27.68,-8.45,86.2)),(.17,(-26,-6.21,85.21)),(.33,(-25,-8.41,87.7)),(.512,(-28,-7.51,85.62)),(.565,(-23,-13,103)),(.601,(-17,-15,105)),(.638,(-19,-23,114)),(.689,(-14,-33,122)),(.763,(-10,-34,125.66)),(.817,(-12,-34,121)),(.86,(-19,-22,111)),(.894,(-17,-15,104)),(.929,(-24,-15,99)),(.973,(-27.68,-8.45,86.2)),(1,(-27.68,-8.45,86.2)))
 P['ticket']=check;P['show']=pulse(t,.602,.625,.867,.894)
 P['Arc_L']=V((49+3.6*s,11+4.21*v,106.2+3.6*u,-15+4*v,74+7.2*s,17+4*v,int(kind=='Arc')))
 P['Arc_R']=V((-48+3.33*v,13-7*s,94.2+4.74*v,12+4*u,-75+7.3*v,-14+2*s,int(kind=='Arc')))
 P['SunWheel']=V((51+2.3*s,22+3.75*v,113+4.11*u,-12+2.5*v,7.5*v,21+5.2*s,int(kind=='Sun')))
 return P
def bind(name,frame=1):
 a=bpy.data.actions[name]
 ad=rig.animation_data_create();ad.action=a;ad.action_slot=a.slots[0];sc.frame_end=int(a.frame_range[1]);sc.frame_set(frame)
def bake(name,frames,fn,loop=False):
 if name in bpy.data.actions:bpy.data.actions.remove(bpy.data.actions[name])
 a=bpy.data.actions.new(name);a.use_fake_user=True
 slot=a.slots.new('OBJECT','Mingxia')
 bag=a.layers.new('Motion').strips.new(type='KEYFRAME').channelbags.new(slot)
 vals=defaultdict(list);prev={};first=None
 for i in range(frames+1):
  P=fn(i/frames);pose=body(P)
  if i==0:first=pose
  if i==frames and loop:pose=first
  for k,(loc,qq,ss) in pose.items():
   q=Quaternion(qq)
   if k in prev and q.dot(prev[k])<0:q.negate()
   prev[k]=q
   for typ,vec0,zero in [('location',loc,(0,0,0)),('rotation_quaternion',tuple(q),(1,0,0,0)),('scale',ss,(1,1,1))]:
    for j,x in enumerate(vec0):vals[(k,typ,j,zero[j])].append(x)
 for (k,typ,j,z),v in vals.items():
  if max(v)-min(v)<.000001 and abs(v[0]-z)<.000001 and typ=='location' and k not in ('Look','Brow','Ticket','Arc_L','Arc_R','SunWheel','Hips'):continue
  fc=bag.fcurves.new('pose.bones["'+k+'"].'+typ,index=j)
  from itertools import chain
  data=[(i+1,x) for i,x in enumerate(v) if i==0 or i==frames or abs(x-v[i-1])>.0000002 or abs(x-v[i+1])>.0000002]
  fc.keyframe_points.add(len(data));fc.keyframe_points.foreach_set('co',list(chain.from_iterable(data)))
  fc.keyframe_points.foreach_set('interpolation',[1]*len(data));fc.update()
 a['Loop']=loop
 return a
def idleClips():
 for kind in ('Station','Arc','Sun'):bake(kind+'Idle',360,lambda t:idle(kind,t),True)
 bind('ArcIdle')

