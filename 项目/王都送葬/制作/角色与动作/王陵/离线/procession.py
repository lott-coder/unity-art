from mathutils import Euler
import math
def rotation(x=0,y=0,z=0):return Euler(tuple(map(radians,(x,y,z))),'XYZ').to_matrix()
def point(n):return bones[n][0]/size
def ray(az,el):
 a,e=radians(az),radians(el)
 return V((sin(a)*cos(e),-cos(a)*cos(e),sin(e)))
def clamp(x):return max(0,min(1,x))
def ss(t):
 t=clamp(t);return t*t*(3-2*t)
def arc(r1,r2,t):return r1.to_quaternion().slerp(r2.to_quaternion(),t).to_matrix()
def towards(src,dst):return norm(src).rotation_difference(norm(dst)).to_matrix()
def solve(start,tgt,mid,end,origin,pole):
 # elbow/knee position in model space
 a=(mid-origin).length;b=(end-mid).length;axis=norm(tgt-start)
 length=min((tgt-start).length,(a+b)-.0003)
 length=max(length,abs(a-b)+.001)
 reach=(length*length+a*a-b*b)/(2*length)
 p=norm(V(pole)-axis*axis.dot(V(pole)))
 hinge=start+axis*reach+p*sqrt(max(.00001,a*a-reach*reach))
 result=start+axis*length
 return hinge,result,towards(mid-origin,hinge-start),towards(end-mid,result-hinge)
def table():
 global base,actions,loops
 # hip height, torso lean/twist, lateral tilt, R hand, angle of prop, L hand, hip x and y
 base=[
 (.911,6,-9,0,-.344,-.263,.927,-24,38,.311,-.142,.892,0,0),
 (.857,29,-16,-4,-.379,-.375,.761,-36,-14,.294,-.438,.91,0,.051),
 (.897,8,-14,1,-.373,-.254,.961,-28,54,.213,-.448,.951,0,.028),
 (.883,15,-9,3,-.438,-.253,.885,-42,24,.412,-.23,1.018,0,.041)][kind]
 def P(z=None,lean=None,twist=None,tilt=None,right=None,prop=None,left=None,x=0,y=0):
  return tuple(b if a==None else a for a,b in zip([z,lean,twist,tilt,*(right or [None]*3),*(prop or [None]*2),*(left or [None]*3),x,y],base))
 actions={};loops={}
 def add(name,d,poses=None,loop=False,dist=0):
  actions[name]=(d,poses or [(0,base),(1,base)])
  if loop:loops[name]=dist
 add('Idle',2.6 if B else 2.1,loop=True)
 cycle=[(.72,1.78,.6,2.73),(.77,1.68,.65,1.82),(.8,1.68,.69,2.19),(.93,2.135,.83,2.573)][kind]
 add('Walk',cycle[0],loop=True,dist=1.52);add('Run',cycle[2],loop=True,dist=2.56 if B else 2.27)
 for n in ['StrafeL','StrafeR','Back']:add(n,.48,loop=True,dist=1.43)
 if A:add('Sprint',.5,loop=True,dist=3.8)
 for n,s in [('TurnL',1),('TurnR',-1)]:
  add(n,.36,[(0,base),(.31,P(.845,9,s*43,s*7,x=-s*.038)),(.7,P(.873,10,s*21,-s*4,x=s*.042)),(1,base)])
 add('Stop',.33,[(0,P(.888,21,13,0,(-.353,-.156,.948),(-33,32),(.278,-.402,1.188))),(.42,P(.79,-8,-16,3,(-.41,-.136,.825),(-53,8),(.406,-.16,.896),0,.095)),(1,base)])
 jolt=P(.839,-23,25,-14,(-.51,.071,1.112),(-74,21),(.345,.117,1.296),-.074,.089)
 add('Hurt',[.39,.48,.36,.9][kind],[(0,base),(.22,jolt),(.41,P(.813,-9,20,-11,(-.49,.068,.897),(-84,-8),(.31,-.08,1.176),-.044,.112)),(1,base)])
 down=P(.514,46,-21,7,(-.425,-.375,.33),(-65,0),(.278,-.562,.169),-.061,.099)
 add('Break',1.25 if A else 2.35,[(0,base),(.105,jolt),(.32,down),(.79,P(.538,37,-17,10,(-.391,-.401,.372),(-60,3),(.315,-.531,.221),-.045,.084)),(1,base)])
 add('Stumble',.43 if A else .68,[(0,base),(.21,P(.802,5,19,23,(-.635,.053,1.064),(-94,21),(.41,-.32,1.29),.143,.02)),(.58,P(.726,34,-11,-17,(-.469,-.312,.878),(-53,3),(.545,-.096,.754),-.12,-.115)),(1,base)])
 add('Death',1.5 if A else 1.25,[(0,base),(.14,jolt),(.41,P(.57,16,-23,11,(-.373,-.218,.52),(-74,-10),(.307,-.201,.649),.053,.094)),(.62,down),(.843,P(.191,90,0,-7,(-.51,-.472,.103),(-74,0),(.489,-.701,.159),0,.211)),(.905,P(.219,81,3,4,(-.51,-.478,.144),(-77,4),(.491,-.68,.134),0,.196)),(1,P(.186,89,0,0,(-.544,-.631,.105),(-78,0),(.502,-.789,.101),0,.193))])
 guard=P(.822,13,-29,-3,(-.24,-.482,1.162),(58,22),(.093,-.503,1.157),-.04,.06)
 if G:guard=P(.804,11,-21,-4,(-.392,-.142,.91),(-40,59),(.057,-.503,1.081),-.039,.066)
 if A or G:
  add('Guard',1.3,[(0,guard),(1,guard)],True)
 def attack(n,d,hit,wnd,strike,end,delay=.72,wind=None,rec=None):
  u=hit/d
  add(n,d,[(0,wind or base),(u*delay,wnd),(u*.846,tuple(mix(a,b,.065) for a,b in zip(wnd,strike))),(u,strike),(u+.205*(1-u),end),(u+.485*(1-u),end),(1,rec or base)])
 high=P(.88,-8,-42,-8,(-.339,-.117,1.786),(-47,125),(.019,-.303,1.625),-.056,.1)
 impact=P(.711,42,19,6,(-.072,-.789,.911),(2,-18),(.302,-.476,.88),.034,-.106)
 low=P(.679,48,26,11,(.051,-.762,.603),(11,-21),(.365,-.504,.833),.063,-.111)
 openR=P(.839,12,-63,-9,(-.666,.146,1.285),(-103,24),(.159,-.458,1.189),-.068,.058)
 slash=P(.824,22,24,7,(-.091,-.751,1.227),(1,2),(.451,.042,1.016),.024,-.115)
 across=P(.783,27,67,7,(.381,-.522,.935),(62,-11),(.431,.073,.899),.106,-.057)
 if B:
  strain=P(.832,-16,-31,-13,(-.489,-.114,1.782),(-75,129),(-.006,-.34,1.473),-.079,.085)
  exposed=P(.727,38,26,9,(-.034,-.648,.586),(-26,-18),(.448,-.248,.661),.047,-.051)
  for n,h in [('Heavy',1.18),('Delay',1.52)]:
   add(n,2.06,[(0,base),(.154,P(.716,31,-41,-12,(-.553,-.382,.957),(-78,34),(.288,-.393,1.104),-.087,.025)),(.363,high),((h-.197)/2.06,strain),(h/2.06,impact),((h+.14)/2.06,low),(.883,exposed),(1,exposed)])
  attack('Sweep',1.82,.59,P(.746,20,65,12,(.402,-.392,1.126),(87,11),(.529,-.05,1.159),.056,-.04),slash,P(.761,26,-70,-13,(-.655,.119,.949),(-110,-7),(.197,-.387,1.109),-.08,-.01),.63,exposed,exposed)
  brace=P(.68,30,-23,-4,(-.429,-.382,.859),(-42,72),(.098,-.486,1.154),-.032,.096)
  add('Brace',1,[(0,base),(.28,brace),(.87,P(.709,22,-29,-8,(-.471,-.382,1.107),(-59,63),(.119,-.429,1.22),-.062,.088)),(1,brace)])
  attack('Follow',.99,.48,openR,slash,across,.57,brace,exposed)
  add('Recover',.59,[(0,exposed),(.53,P(.816,29,11,-4,(-.442,-.369,.762),(-57,1),(.341,-.23,.928))),(1,base)])
 if K:attack('Light',1.3,.65,P(.766,29,-54,-15,(-.633,.04,1.184),(-48,43),(.128,-.509,1.054),-.069,.047),P(.732,39,29,12,(-.084,-.825,1.013),(4,-6),(.341,.148,.884),.029,-.138),across)
 if G:attack('Heavy',1.63,.93,P(.83,-4,-43,-9,(-.362,-.03,1.665),(-59,97),(.401,-.209,1.046),-.047,.048),P(.78,25,27,7,(-.128,-.775,1.077),(4,-21),(.461,-.114,1.092),.034,-.085),P(.746,33,37,10,(-.062,-.742,.727),(19,-26),(.482,-.096,.896),.047,-.089))
 if not A:return
 add('Parry',.19,[(0,base),(.38,P(.854,7,-4,6,(-.08,-.505,1.382),(68,15),(.133,-.46,1.239),.048,-.073)),(1,guard)])
 add('Borrow',.49,[(0,guard),(.24,P(.719,19,-24,-12,(-.286,-.417,1.076),(56,37),(.082,-.429,1.095),-.083,.074)),(.62,P(.92,-3,14,5,(-.198,-.467,1.404),(21,47),(.364,-.368,1.14),.033,-.129)),(1,base)])
 add('Roll',.54);add('Rise',1.55)
 add('Switch',.27,[(0,base),(.444,P(.871,11,20,3,(-.373,.145,.998),(-65,16),(.021,-.332,1.08))),(1,base)])
 sip=P(.888,-9,-8,2,(-.364,-.048,.891),(-62,8),(.047,-.186,1.557),.018,.023)
 add('Heal',1.12,[(0,base),(.18,P(.866,17,-16,-4,(-.397,-.154,.857),(-45,21),(.202,-.096,.938))),(.47,sip),(.638,sip),(.853,P(.897,11,-7,1,(-.323,-.22,.957),(-45,32),(.246,-.187,1.043))),(1,base)])
 attack('Light',.69,.29,openR,slash,across,.59)
 attack('Light2',.69,.29,across,slash,openR,.56)
 attack('Execute',1,.36,P(.86,14,-56,-13,(-.461,-.077,1.476),(-14,19),(.115,-.342,1.126)),P(.72,41,22,6,(-.019,-.854,.929),(0,-12),(.323,-.606,.919),0,-.079),low)
 add('Charge',.78,[(0,base),(.44,P(.744,16,-43,-12,(-.532,-.024,1.207),(-85,61),(.096,-.481,1.24),-.09,.059)),(.87,high),(1,high)])
 attack('Heavy',.87,.315,high,impact,low,.49,high)
 add('Art',1.32,[(0,base),(.11,P(.722,32,-29,-8,(-.451,-.323,.957),(-63,34),(.139,-.411,1.076),-.076,.077)),(.342,high),(.493,P(.914,-19,-11,-6,(-.159,-.056,1.911),(-9,142),(.084,-.136,1.771),-.027,.018)),(.79/1.32,impact),(.69,low),(.824,low),(1,base)])
 tuck=P(.776,23,-39,-16,(-.438,-.033,.831),(-43,1),(.121,-.462,1.025),-.085,.065)
 dart=P(.731,39,33,11,(-.075,-.836,1.013),(2,0),(.311,.074,.852),.057,-.135)
 attack('DaggerLight',.38,.145,tuck,dart,across,.49)
 add('DaggerCharge',.78,[(0,base),(.61,tuck),(1,openR)])
 attack('DaggerHeavy',.87,.315,openR,dart,across,.48,openR)
 attack('DaggerArt',.66,.33,tuck,P(.662,55,17,-19,(-.334,-.752,.786),(-48,4),(.371,.12,.814),-.152,-.134),P(.73,31,63,9,(.32,-.519,1.066),(54,21),(.506,.037,1.117),.121,-.093),.43)
 attack('Follow',.59,.24,across,slash,openR,.4,across)
 channel=P(.86,1,-17,-3,(-.312,-.316,1.323),(-12,83),(.059,-.485,1.475),-.03,.025)
 cast=P(.86,14,13,4,(-.168,-.687,1.252),(2,14),(.317,-.447,1.4),.015,-.069)
 tail=P(.808,24,16,8,(-.162,-.672,1.017),(3,4),(.405,-.226,1.121),.051,-.038)
 attack('StaffLight',.63,.28,channel,cast,tail,.54)
 add('StaffCharge',.78,[(0,base),(.53,channel),(1,high)])
 attack('StaffHeavy',.87,.315,high,cast,tail,.5,high)
 attack('StaffArt',.72,.38,P(.897,-13,-9,-8,(-.362,-.396,1.543),(-16,69),(.111,-.394,1.575)),P(.87,7,4,4,(-.164,-.583,1.482),(1,39),(.189,-.511,1.395)),channel,.69)
 attack('Detonate',.36,.09,channel,tail,P(.773,25,23,9,(-.247,-.584,.923),(-16,9),(.029,-.491,1.055)),.45)

def sample(n,t):
 dur,keys=actions[n]
 for (a,b),(c,d) in zip(keys,keys[1:]):
  if t<=c+.00001:
   vals=[mix(v,u,ss((t-a)/(c-a))) for v,u in zip(b,d)]
   break
 z,pitch,yaw,bank,rx,ry,rz,az,el,lx,ly,lz,dx,dy=vals
 step=loops.get(n,0)
 arm_set=n
 if n.startswith(('Dagger','Staff','Held')) and n.endswith(('Walk','Run')):n='Run' if n.endswith('Run') else 'Walk'
 wave=sin(t*tau);walk=n in ['Walk','StrafeL','StrafeR','Back','Run','Sprint']
 bend=0;head=-3;roll=0;fwd=1;lat=0;fast=n in ['Sprint','Run'];speed=step/dur
 stretch=0;spin=0
 if n in ('Guard','Idle','StaffIdle','DaggerIdle','Held','BraceHold'):
  z+=wave*.004;pitch+=wave*1.4;yaw+=cos(t*tau)*1.5;head+=3.7*sin(t*tau+.5);rz+=.013*wave;lz+=.022*sin(t*tau-.4);el+=2.6*cos(t*tau)
 if walk:
  fwd=-1 if n=='Back' else 0 if 'Strafe' in n else 1
  lat=1 if n=='StrafeL' else -1 if n=='StrafeR' else 0
  duty=.204 if n=='Sprint' else .306 if fast else .274 if n!='Walk' else .407
  stretch=step/size*duty/2
  z=min(z,.89)-(.031 if fast else .027)*cos((t-duty*.48)*tau*2)-.054
  if n=='Sprint':z-=.022
  if lat:z-=.016
  dx=.034*sin(tau*(t-.34));yaw+=cos(tau*t)*(14 if fast else 9);bank+=wave*3
  pitch+=8 if fast else 5
  if n=='Sprint':pitch+=9
  ry+=.178*cos(t*tau-.25);rz+=.06*sin(t*tau);az-=wave*12
  ly-=(.062 if G else .235)*cos(t*tau+.15);lz+=(.046 if G else .087)*cos(t*tau+.75)+(.13 if fast else 0)
  if B:ry-=.12;rx-=.04;el+=13
  if K:el-=13;ry-=.10;pitch+=4
  if A and fast and role!=5:az=-59+13*wave;el=17+9*sin(t*tau+.4)
  if role==4:ry-=.04;el+=6
  if role==5 and arm_set.startswith('Dagger'):pitch-=5;el+=9
 if n=='Roll':
  bend=ss(t/.24)*(1-ss((t-.71)/.29))
  roll=360*ss((t-.069)/.831)
  z=mix(.906,.551,bend)+.092*bend*cos(radians(roll+147))
  pitch=mix(6,55,bend);yaw=-13;head+=27*bend;bank=-10*bend
  rx,ry,rz=V((rx,ry,rz)).lerp(V((-.321,-.332,.556)),bend);lx,ly,lz=V((lx,ly,lz)).lerp(V((.234,-.442,.586)),bend);az=mix(-24,-89,bend);el=mix(38,0,bend)
 if n=='Rise':
  b=1-ss((t-.08)/.73);pitch=mix(6,-90,b);head+=19*sin(t*pi);z=mix(.907,.187,1-ss((t-.38)/.57));ry=mix(ry,.104,b);rz=mix(rz,.147,b);ly=mix(ly,.081,b);lz=mix(lz,.157,b);el=mix(el,0,b);az=mix(az,-75,b);yaw=-5*wave
 if n=='Death':head+=16*ss(t/.54)
 if n=='Heal':head-=22*ss((t-.21)/.21)*(1-ss((t-.62)/.15))
 hips=V((dx,dy,z));R=rotation(roll,0,0);hipmat=rotation(0,bank*.16,yaw*.21)
 q1=rotation(pitch*.58,bank*.56,yaw*.61);q2=rotation(pitch,bank,yaw);q3=rotation(pitch*.59+head,bank*.41,yaw*.4)
 if n in ['Death','Rise']:
  a=(ss((t-.58)/.244) if n=='Death' else 1-ss((t-.07)/.49))
  q1=rotation(pitch*(.58+.42*a),bank*.56,yaw*.61);hipmat=rotation(pitch*a,bank*.16,yaw*.21);q3=rotation(pitch+head*.55,bank,yaw*.51)
 m={};positions={}
 def put(k,rot,v=None):
  p=bones[k][1]
  if v==None:v=positions[p]+m[p]@(point(k)-point(p))
  positions[k]=v;m[k]=rot
 put('Hips',hipmat,hips);put('Spine',q1);put('Chest',q2);put('Head',q3)
 for s,k in [(-1,'R'),(1,'L')]:
  th,sh,bt='Thigh'+k,'Shin'+k,'Boot'+k
  thigh=hips+hipmat@(point(th)-point('Hips'))
  ft=point(bt);ft.x+=s*(.049 if B else .014)
  ft.y=-s*.067
  angle=0
  if walk:
   phase=(t+(.5 if s>0 else 0))%1
   ang=clamp((phase-duty)/(1-duty))
   v=(1-2*phase/duty) if phase<duty else -cos(ang*pi)
   ft.y=-stretch*fwd*v;ft.x+=stretch*lat*v
   if lat:ft.x+=s*.108;ft.y=s*.064
   if phase>duty:
    g=(phase-duty)/(1-duty);u=sin(pi*g)
    height=.279 if fast else .127 if n!='Walk' else .10
    ft.z+=height*u*(1+.34*cos(g*pi));angle=(54 if fast else 26)*u*(1-ss((g-.32)/.64))*fwd
    if lat:ft.x+=s*u*.081
    else:ft.y+=.11*u*fwd
  if 'Turn' in n:
   pivot=max(0,s*wave*(-1 if n=='TurnL' else 1))
   ft.z+=.071*pivot;ft.y+=s*.074*pivot;ft.x+=s*.051*pivot
  if n in ['Break','Death']:
   b=ss((t-.08)/.28)*(1-ss((t-.8)/.19) if n=='Break' else 1)
   ft.y+=b*(.51 if s<0 else -.115)
   if n=='Death':ft.y+=ss((t-.52)/.33)*(.27 if s<0 else .9)
   angle=31*b if s<0 else 0;ft.z+=.14*b if s<0 else 0
  if n=='Rise':ft.y-=.794*(1-ss((t-.163)/.572));angle=-65*(1-ss((t-.23)/.57))
  if n=='Stumble':
   u=max(0,s*wave);ft.x+=s*.19*u;ft.y+=.109*s*u;ft.z+=.085*u
  if n=='Roll':
   ft=ft.lerp(hips+V((s*.163,-.167+s*.093,-.296)),bend);angle=44*bend
  angle2= -s*7 if not walk else -s*4
  if 'Turn' in n:angle2+=(-1 if n=='TurnR' else 1)*25*pivot
  if walk and angle>0:ft.z=max(ft.z,.098*cos(radians(angle))+.226*sin(radians(angle))+.003)
  to=rotation(angle,0,angle2)
  knee,ankle,aa,bb=solve(thigh,ft,point(sh),point(bt),point(th),(s*(.68 if n=='Death' and t>.38 else .132),-1,.05+(.79*ss((t-.37)/.36) if n=='Death' else 0)))
  if n=='Death':
   stop=ss((t-.509)/.34)
   aa=arc(aa,rotation(85,0,-s*14),stop)
   bb=arc(bb,rotation(99,0,s*5),stop)
   to=arc(to,rotation(24,s*72,0),stop)
  put(th,aa);put(sh,bb);put(bt,to)
  # Keep the skirt ahead of the leading knee and let the lower cloak trail the stride.
  lift=max(0,math.degrees(atan2(thigh.y-knee.y,thigh.z-knee.z)))
  swing=sin(t*tau+s*.5)
  if n=='Roll':lift=16*bend
  apron=-max(min(77,lift*.84+4),math.degrees(math.acos(clamp((z+.055)/[.515,.825,.762,.836][kind])))+4)
  if n=='Death':apron=mix(apron,-99,ss((t-.515)/.254))
  if n=='Rise':apron=mix(-93,apron,ss((t-.376)/.49))
  put('Lappet'+k,rotation(apron,-s*2,(s*177*ss((t-.54)/.245) if n=='Death' else yaw*.21)))
  flare=(24 if fast else 17 if walk else 4)+max(0,pitch)*.15
  clearance=math.degrees(math.acos(clamp((z+.042)/(.846 if role==5 else [.643,.873,.786,.851][kind]))))
  flare=max(flare,clearance+8)
  if n=='Roll':flare=mix(flare,43+9*cos(t*tau),bend)
  if role==5 and n in ('Brace','BraceHold','Borrow','Crash','Recover','DaggerArt'):flare+=5*ss((.85-z)/.134)
  if n not in ('Death','Rise','Roll'):flare+=min(11,abs(yaw)*.09)
  if n=='Death':flare=mix(flare,73,ss((t-.526)/.252))
  if n=='Rise':flare=mix(-114,flare,ss((t-.52)/.409))
  put('Tail'+k,rotation(flare+swing*(6 if walk else 2),-s*(4 if walk else 1.2),yaw*.37))
  fold_angle=max(-123,min(98,flare*1.13))+s*6*cos(t*tau+.63)
  if n=='Roll':fold_angle+=bend*(78+18*sin(t*tau))
  if n=='Death':fold_angle=mix(fold_angle,56,ss((t-.52)/.326))
  put('Hem'+k,rotation(fold_angle,-s*6,yaw*.27))
  ua,fa,ha='Arm'+k,'Fore'+k,'Hand'+k
  start=positions['Chest']+q2@(point(ua)-point('Chest'))
  target=V((rx,ry,rz)) if s<0 else V((lx,ly,lz))
  if n in ('Charge','Heavy','Art','Delay','Crash','Held') and (B or A) and s>0 and rz>1.46:
   target=target.lerp(V((rx,ry,rz))-ray(az,el)*.169,ss((rz-1.46)/.25))
  if s>0 and role==4 and n in ('Idle','Sweep','Heavy','Recover'):
   target=positions['HandR']-ray(az,el)*.329
  pole=V((s*.84,.58,-.727))
  if n=='Death':pole=pole.lerp(V((s,.51,.05)),ss((t-.524)/.301))
  elbow,grip,ar,fr=solve(start,target,point(fa),point(ha),point(ua),pole)
  put(ua,ar);put(fa,fr)
  put('Pauldron'+k,arc(q2,ar,.31 if n!='Roll' else .41))
  if s<0:hand=towards((0,-1,0),ray(az,el))
  elif role==4 and n in ('Idle','Heavy','Sweep','Recover'):
   hand=towards((0,-1,0),ray(az,el))
  elif G:hand=rotation(0,0,clamp((grip.x-.177)*3)*39)
  elif n=='Heal':hand=rotation(-83-63*ss((t-.383)/.18)*(1-ss((t-.62)/.127)))
  else:hand=arc(fr,rotation(-24,0,9),.48)
  put(ha,hand);put('Grip' if s<0 else 'Cup',hand)
 for k in m:
  p=bones[k][1]
  obj=arm.pose.bones[k]
  rot=(m[p].transposed()@m[k] if p else R@m[k]).to_quaternion()
  if obj.rotation_quaternion.dot(rot)<0:rot.negate()
  obj.rotation_quaternion=rot
  obj.location=(hips-point(k))*size if not p else V((0,0,0))
 if n in ['Roll','Death','Rise','Break','Stumble','Stitch','DaggerArt','Reap','Repulse','Crash','Art','Heavy','Sweep','TurnR','TurnL','Stop','Light','Light2','Follow']:
  bpy.context.view_layer.update()
  ob=bpy.data.objects['Regalia'];dep=bpy.context.evaluated_depsgraph_get()
  data=ob.evaluated_get(dep).data
  import numpy as np
  coords=np.empty(len(data.vertices)*3,np.float32);data.vertices.foreach_get('co',coords)
  floor=float(coords[2::3].min())
  arm.pose.bones['Hips'].location.z+=((.004 if n=='Roll' else .0015)-floor if n in ['Roll','Death','Rise'] else max(0,.0015-floor))
def pose(n,t):
 sample(n,t);bpy.context.view_layer.update()
def bake(role):
 table();fps=120 if role=='Knight' else 60;S.render.fps=fps;S.render.fps_base=1
 f=1;clips=[]
 arm.animation_data_create()
 act=bpy.data.actions.new(role+'_Reel')
 arm.animation_data.action=act
 for n,(d,_) in actions.items():
  span=round(d*fps)
  clips.append(dict(name=n,first=f,last=f+span,loop=n in loops,metres=loops.get(n,0),seconds=d))
  for j in range(span+1):
   sample(n,j/span)
   for b in arm.pose.bones:
    if b.name=='Hips':b.keyframe_insert(data_path='location',frame=f+j,group=b.name)
    b.keyframe_insert(data_path='rotation_quaternion',frame=f+j,group=b.name)
  S.timeline_markers.new(n,frame=f)
  f+=span+2
 S.frame_start=1;S.frame_end=f-2;S.frame_set(1)
 with open(out+role+'.json','w') as h:json.dump(dict(clips=clips),h,indent=1)
def savechar(role,id):
 clean();S.timeline_markers.clear();make_mat();build(id);bake(role)
 bpy.ops.object.select_all(action='DESELECT')
 for o in [arm,*arm.children]:o.select_set(True)
 bpy.context.view_layer.objects.active=arm
 bpy.ops.export_scene.fbx(filepath=out+role+'.fbx',use_selection=True,object_types={'MESH','ARMATURE'},add_leaf_bones=False,apply_scale_options='FBX_SCALE_UNITS',bake_anim=True,bake_anim_use_all_actions=False,bake_anim_use_nla_strips=False,bake_anim_simplify_factor=0,use_mesh_modifiers=False,mesh_smooth_type='OFF',path_mode='STRIP',axis_forward='-Z',axis_up='Y')
 for o in arm.children:o.hide_set(o.hide_render)
 for im in bpy.data.images:
  if im.name.startswith(('Livery','Chisel','MetalGloss')):im.filepath='//'+im.name
 bpy.ops.wm.save_as_mainfile(filepath=out+role+'.blend',copy=True,relative_remap=False,compress=True)
 for im in bpy.data.images:
  if im.name.startswith(('Livery','Chisel','MetalGloss')):im.filepath=out+im.name

