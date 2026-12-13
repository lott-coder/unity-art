def combat(kind,move,t):
 P=defaults(kind,t);sun=kind=='Sun'
 # phase landmarks in normalized clip time, matched to the strike and skill tables
 winds={'Light1':(.333,.385),'Light2':(.351,.397),'Light3':(.365,.395),'Heavy':(.389,.447),'Air1':(.313,.395),'Air2':(.349,.416),'Slam':(.308,.341),'Pursuit':(.222,.247),'Swallow':(.17,.17),'WindStep':(.225,.225),'Daybreak':(.308,.308),'Sunset':(.393,.393),'Dawn':(.325,.325),'Finish':(.298,.298)}
 w=winds[move][int(sun)];c=w+(.07 if sun else .084)
 ant=pulse(t,0,w*.69,w*.74,c);hit=pulse(t,w*.59,c,c+.075,1);follow=pulse(t,c-.08,c+.147,c+.19,1)
 air=move in ('Air1','Air2','Slam');rev=move in ('Light2','Air2');s=-1 if rev else 1
 up=move=='WindStep' or (move=='Heavy' and not sun);down=move in ('Sunset','Slam','Finish') or (move=='Heavy' and sun)
 wide=move=='Light3';dual=move in ('Dawn','Swallow','Daybreak')
 P.update(hip=V((s*(4*ant-6*hit),5*ant-11*hit,87-(11 if sun else 6)*ant-7*hit)),lean=6-9*ant+(16 if sun else 10)*hit,tilt=s*(7*ant-9*follow),yaw=s*(9+41*ant-47*hit-22*follow),look=-s*7*ant+s*9*hit,nod=-2*ant+2*hit-8*follow,wind=s*(-24*ant+31*follow),flow=7+12*follow,curl=.4+.48*ant+.26*hit,brow=-.33*hit,eyeZ=.09*hit)
 def track(field,p1,p2,p3):
  start=P[field]
  P[field]=vec(t,(0,start),(w*.72,p1),(c,p2),(min(.81,c+.19),p3),(1,start))
 def fly(field,p1,p2,p3):
  v=P[field];base=v[6]
  track(field,(*p1,base),(*p2,base),(*p3,base))
 hand='Lh' if rev else 'Rh';other='Rh' if rev else 'Lh'
 track(hand,(-s*48,9,128 if rev else 111),(-s*6,-69,119 if rev else 132),(s*38,-41,89 if rev else 146))
 track(other,(s*9,-37,123),(s*35,11,93),(s*43,17,107))
 if air:
  P['Lf']=V((17,-18,39)) if not rev else V((12,22,31));P['Rf']=V((-17,21,31)) if not rev else V((-18,-20,44))
  P.update(Ltoe=27,Rtoe=31,flow=26,tilt=16*s*hit,lean=14*hit-7*ant)
 if move in ('Light1','Light2','Light3','Air1','Air2'):
  low=rev or wide
  if wide:
   P['spin']=360*ramp(t,.015,.82);P['wind']=-32*hit;P['lean']=11+9*hit
   P['Rf']+=V((-11,21,16))*hit;P['Rtoe']=21*hit
   track('Lh',(17,-38,116),(61,-14,123),(39,-19,89));track('Rh',(-21,-35,127),(-64,-6,129),(-45,-18,108))
  if sun:
   fly('SunWheel',(s*72,12,144 if low else 93,41,15,-32*s),(s*10,-176 if wide else -157,98 if low else 125,73 if wide else 27,177*s,20),(-s*115,-69,79 if low else 147,27,295*s,78))
   if not wide:
    track('Lh',(s*38,-11,135),(12,-61,136),(-27*s,-42,109))
    track('Rh',(s*19,-38,117),(-10,-58,118),(-31*s,-35,86))
  else:
   for d,k in [(-1,'Arc_R'),(1,'Arc_L')]:
    main=s*d<0 or wide
    fly(k,(d*73,8,134 if low else 79,32,d*91,-19),(d*(23 if main else 64),-178 if main else -71,112+d*14,75 if wide else d*31,d*231,38),(-d*96,-57 if main else -8,80 if low else 147,-20,d*378,47))
    if not main:P[k][1]+=58*hit
 if up:
  P.update(lean=6+29*ant-15*hit,nod=6*ant-15*hit,hip=V((-3*ant,-9*hit,87-20*ant+3*hit)),flow=16*ant-12*hit)
  track('Rh',(-35,-15,60),(-4,-54,154),(17,-31,177))
  track('Lh',(17,-33,97),(45,6,108),(34,4,96))
  if move=='WindStep':
   P['spin']=360*ramp(t,.12,.84);P['wind']=-31*hit
   P['Lf']+=V((6,-11,41))*ramp(t,.19,.56);P['Rf']+=V((-3,22,13))*ramp(t,.24,.58);P['Ltoe']=31*hit;P['Rtoe']=28*hit
  for d,k in [(-1,'Arc_R'),(1,'Arc_L')]:
   fly(k,(d*52,-24,43,37,d*151,31),(d*24,-163,136,-8,d*253,24),(d*69,-54,203,-46,d*389,54))
 if down:
  P.update(lean=6-23*ant+36*hit,yaw=13+21*ant-35*hit,nod=-12*ant+16*hit,flow=6+21*follow,hip=V((-2,-8*hit,87-15*hit)),tilt=-3*hit)
  if move=='Slam':
   P['Lf']=P['Lf'].lerp(V((18,-14,9)),hit);P['Rf']=P['Rf'].lerp(V((-16,21,9)),hit);P['Rtoe']*=1-hit;P['Ltoe']*=1-hit
  for d,k,h in [(-1,'Arc_R','Rh'),(1,'Arc_L','Lh')]:
   track(h,(d*21,-8,175),(d*16,-56,93),(d*27,-39,66))
   fly(k,(d*35,7,201,-35,d*121,0),(d*24,-151,45,25,d*253,44),(d*55,-128,36,64,d*359,38))
  dst=43 if move=='Sunset' else 177 if move=='Heavy' else 134
  fly('SunWheel',(0,-5,217,1,31,13),(0,-dst,37,67 if move=='Sunset' else 16,151,34),(0,-dst-8,27 if move=='Sunset' else 49,82 if move=='Sunset' else 29,217,39))
  if move=='Finish':
   P['spin']=-360*ramp(t,.44,.93);P['wind']=31*follow
   P['Rh']+=V((-24,1,24))*follow;P['Lh']+=V((27,1,27))*follow
 if dual:
  arc=move=='Swallow';dawn=move=='Dawn';day=move=='Daybreak'
  release=pulse(t,w*.67,w+.053,.62,.98)
  P.update(yaw=14+12*ant-22*release,lean=4-15*ant+19*release,tilt=5*ant-5*release,hip=V((1,6*ant-13*release,87-10*ant-8*release)),wind=11*release,flow=24*release,nod=-7*ant+3*release)
  for d,k,h in [(-1,'Arc_R','Rh'),(1,'Arc_L','Lh')]:
   track(h,(-d*9,-32,126+d*10) if arc else (d*48,-3,156 if dawn else 103),(d*24,-60,126),(d*(57 if arc else 17),-34 if arc else -64,121))
   if arc:
    P[k]=vec(t,(0,P[k]),(.116,(d*73,-18,107+d*16,43,d*97,13,1)),(.212,(d*7,-184,116+d*15,61,d*198,12,1)),(.458,(-d*55,-739,121+d*12,67,d*466,48,1)),(.58,(-d*91,-648,126,66,d*581,44,1)),(.74,(d*13,-175,115+d*12,44,d*786,12,1)),(.853,(d*77,-11,128,12,d*934,67,1)),(1,P[k]+V((0,0,0,0,1080*d,0,0))))
   if dawn:
    size=P[k][6];P[k]=vec(t,(0,P[k]),(.18,(d*72,-7,148,-22,d*107,13,1)),(.302,(d*19,-78,133,2,d*88,0,1.2)),(.412,(d*21,-369,132,6,d*249,0,1.39)),(.634,(d*48,-926,129,33,d*447,0,1.04)),(.695,(d*61,-931,124,39,d*499,0,.0001)),(.746,(d*65,12,116,22,d*52,0,.0001)),(1,P[k]))
  if day:fly('SunWheel',(9,-37,114,6,45,-22),(0,-251,111,0,180,0),(0,-551,121,0,351,0))
  if dawn:
   k='SunWheel';P[k]=vec(t,(0,P[k]),(.18,(0,23,203,-25,44,16,1)),(.302,(0,-68,133,0,134,0,1.32)),(.412,(0,-361,132,6,278,0,1.45)),(.634,(0,-921,129,18,501,0,1.09)),(.695,(0,-922,124,23,550,0,.0001)),(.746,(55,14,116,8,51,0,.0001)),(1,P[k]))
 if move=='Pursuit':
  rush=pulse(t,0,.22,.48,.79);P.update(lean=9+47*rush,hip=V((9*rush,-6*rush,87-23*rush)),yaw=8-34*rush+43*follow,wind=34*rush,flow=26*rush,nod=-14*rush,tilt=-17*rush)
  P['Lf']+=V((9,-11,22))*rush;P['Rf']+=V((-8,31,19))*rush;P['Ltoe']=21*rush;P['Rtoe']=37*rush
  track('Rh',(-34,8,77),(-6,-71,92),(27,-54,149))
  track('Lh',(11,-51,101),(35,11,84),(45,-28,134))
  for d,k in ((-1,'Arc_R'),(1,'Arc_L'),(1,'SunWheel')):
   inc=(k=='SunWheel')==sun;start=P[k].copy();start[6]=int(not inc)
   P[k]=vec(t,(0,start),(.15,(d*48,21,114,38,d*86,41,.55)),(.31,(d*36,-65,94,54,d*187,12,int(inc))),(.52,(-d*71,-84,138,27,d*293,61,int(inc))),(.71,(d*47,-111,121,-11,d*421,17,int(inc))),(1,P[k]+V((0,0,0,0,d*360,0,0))))
 return P
def allClips():
 idleClips()
 for kind in ('Arc','Sun'):
  for m,n in [('Run',16),('Walk',30),('Back',24),('StrafeL',21),('StrafeR',21),('TurnL',22),('TurnR',22)]:bake(kind+m,n,lambda t:locomotion(kind,m,t),True)
  for m,n in [('Jump',13),('Fall',26),('Land',7),('Parry',16),('Riposte',14),('Dodge',13),('Switch',9),('Hurt',10),('Death',43),('Heal',14),('Victory',87)]:bake(kind+m,n,lambda t:event(kind,m,t),m=='Fall')
  for m,an,sn in [('Light1',11,16),('Light2',12,18),('Light3',16,24),('Heavy',20,29),('Air1',11,13),('Air2',13,16),('Slam',16,20),('Pursuit',12,14),('Finish',19,19),('Dawn',35,35),('Swallow',29,0),('WindStep',20,0),('Daybreak',0,24),('Sunset',0,27)]:
   n=an if kind=='Arc' else sn
   if n:bake(kind+m,n,lambda t:combat(kind,m,t))
 bind('ArcIdle')
 print(len(bpy.data.actions),sum(a.frame_range[1] for a in bpy.data.actions))
