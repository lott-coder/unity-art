def ease(a):
 a=max(0,min(1,a));return a*a*(3-2*a)
def curve(t,*p):
 if t<=p[0][0]:return p[0][1]
 for (f,u),(g,v) in zip(p,p[1:]):
  if t<=g:return u+(v-u)*ease((t-f)/(g-f))
 return p[-1][1]
def R(x=0,y=0,z=0):return Euler(tuple(map(radians,(x,y,z))),'XYZ').to_quaternion()
def ik(a,b,c,start,target,pole,l1,l2,qa,qb):
 d=target-start;D=max(abs(l1-l2)+.3,min(l1+l2-.09,d.length));n=d.normalized()
 mid=(l1*l1-l2*l2+D*D)/(2*D)
 P=V(pole);K=start+n*mid+(P-n*n.dot(P)).normalized()*sqrt(max(0,l1*l1-mid**2))
 end=start+n*D
 setbone(a,qa.rotation_difference(K-start),start)
 setbone(b,qb.rotation_difference(end-K),K)
 return end
def setbone(n,r,p=None):
 par=bn[n][0]
 if p is None:p=wp[par]+wq[par]@(bp[n]-bp[par])
 wq[n]=r;wp[n]=p
def child(n,r=Q(),delta=(0,0,0)):
 par=bn[n][0];setbone(n,wq[par]@r,wp[par]+wq[par]@(bp[n]-bp[par]+V(delta)))
def point(n,p):return wp[n]+wq[n]@(V(p)-bp[n])
def pose(i,name,f,N):
 global wp,wq
 wp={};wq={};u=f/N;a=u*pi2;w=width[i];relax=sin(a)
 setbone('Root',Q(),V((0,0,0)))
 def arc(*p):return curve(u,*p)
 def pulse(x=.35,y=.55,z=1):return arc((0,0),(x,1),(y,1),(z,0))
 rest=name in ['Idle','Talk'];talk=name=='Talk'
 walk=name in ['Walk','Run'];run=name=='Run';step=name.startswith('Turn');dodge=name.startswith('Dodge')
 sw=int(name[-1]) if name.startswith('Brush')else 0
 plant=name in ['PickUp','Plant','DropSeed']
 ret=name=='Recall';tea=name=='Drink';hurt=name=='Hit';dead=name=='Down';win=name=='Victory';offer=name=='ReturnSeed';old=name.startswith('Use')
 lean=3;tilt=yaw=look=nod=0;hx=0;hy=0;hz=74.7;ho=0;roll=0;cup=0;act=0
 arms={};hands={};boot={};bend={};angles={};obj=V((0,-34,107));orient=Q()
 for k in (-1,1):
  arms[k]=V((k*(19*w+13),-14,73.8));hands[k]=0;bend[k]=.28;angles[k]=0;boot[k]=V((k*11.5*w,k*3.2,9))
 if rest:
  hz+=.48*sin(a);hx+=1.38*sin(a);lean+=1.1*sin(a);yaw=2*sin(a)
  look=arc((0,0),(.29,0),(.49,13-6*i),(.63,11-6*i),(.96,0))
  nod=1.8*sin(a*2)
  if i==1:
   lean+=8;arms[1]=V((12,-34,85+sin(a)*3));arms[-1]=V((-17,-34,88+sin(a)*2))
  if i==2:
   hx+=1.5*sin(2*a);arms[1]=V((20,-29,100+5*sin(a)));arms[-1]=V((-22,-32,103-5*sin(a)));look+=9*sin(a)
  if i==3:
   nod-=9*(1-cos(a));arms[-1]=V((-14,-23,130+1.7*sin(a)));arms[1]=V((23,10,83))
  if talk:
   act=pulse(.28,.53,.91)
   yaw+=act*(9-i*5);nod+=7*sin(a*2)+act;look-=yaw*.72
   k=1 if i in (0,1) else -1
   arms[k]=arms[k].lerp(V((k*(30+sin(a)*9),-40,114+5*sin(3*a)+4*i)),act)
   hands[k]=act
   arms[-k]=arms[-k].lerp(V((-k*14,-27.2,107+7*sin(a))),act*.7)
 if walk:
  phase=(f%(N/2))/(N/2);stride=6.2 if run else 1.32
  hz=curve(phase,(0,69.41),(.23,65.4),(.47,68.2),(.74,77.7),(1,69.41)) if run else curve(phase,(0,67.42),(.19,66.92),(.57,73.37),(.78,72.31),(1,67.42))
  hx=-(1.36 if run else 2.75)*sin(a+.6);lean=16 if run else 6.5;tilt=2.5*cos(a)
  yaw=-(13 if run else 7)*cos(a-.17);ho=6*cos(a);look=-yaw*.81;nod=2.5*sin(2*a-.25)-lean*.51
  for k in (-1,1):
   t=(u+(.5 if k==1 else 0))%1;tc=(3 if run else 15)/N
   L=100*stride*N*tc/30;lift=0
   if t<=tc:y=L*(t/tc-.5)
   else:
    q=(t-tc)/(1-tc);y=curve(q,(0,L*.5),(.17,L*.5+(15 if run else 4)),(.87,-L*.5-(7 if run else 2)),(1,-L*.5))
    lift=(38 if run else 11)*sin(q*pi)**1.26*(1.42-.97*q)
    angles[k]=curve(q,(0,0),(.31,58 if run else 21),(.79,-13),(1,0))
   boot[k]=V((k*10.2,y,9+lift))
   z=cos(a-.31)*k
   arms[k]=V((k*(30+3*sin(a)),(-16 if run else -12)-z*(34 if run else 24),(99 if run else 78)+z*(20 if run else 5)))
   bend[k]=.59 if run else .31
 if step:
  sig=1 if name.endswith('L') else -1;act=pulse(.27,.52)
  yaw=23*sig*act;look=sig*(29*pulse(.2,.39,.79)-8*pulse(.69,.78));hx=-4*sig*sin(a);hz-=3.8*sin(a)**2
  for k in (-1,1):
   h1=max(0,sin(a)*k*sig);boot[k].z+=h1*8;boot[k].y-=k*sig*8*act;arms[k].y-=k*sig*21*act
 if sw:
  sign=-1 if sw==2 else 1
  act=pulse(.31,.39,.92);wind=pulse(.12,.13,.32)
  yaw=sign*(wind*-22+act*[0,23,34,17][sw]);tilt=sign*act*(6 if sw!=3 else -4);look=-yaw*.7
  hz-=wind*6+act*(4 if sw!=3 else 8);lean+=act*(8 if sw!=3 else 16);hy=-7*act;hx=sign*5*act
  k=-sign
  for side in (-1,1):
   hit=V((side*26,-57,141)) if sw==3 else (V((sign*(11 if sw==1 else 21),-54,114 if sw==1 else 128)) if side==k else V((side*46,7,89)))
   swing=V((side*58,-12,92 if sw!=2 else 146))
   end=V((side*53,-27,100)) if sw==3 else (V((sign*40,-21,113 if sw==1 else 141)) if side==k else V((side*39,7,94)))
   arms[side]=curve(u,(0,arms[side]),(.12,swing),(.31,hit),(.52,end),(1,arms[side]))
   hands[side]=act*.64;bend[side]=.12
 if plant:
  act=pulse(.43,.59);hz-=act*(24 if name=='DropSeed' else 37);hy=8*act;lean+=act*(34 if name=='DropSeed' else 59);nod=-14*act
  arms[-1]=arms[-1].lerp(V((-9,-44,21 if name=='DropSeed' else 12)),act);arms[1]=arms[1].lerp(V((46,6,60)),act)
  hands[-1]=act*.18;bend[-1]=.22+act*(.55 if name=='PickUp' else -.11)
 if ret:
  act=pulse(.27,.48,.94);lean+=act*7;hz-=5*act;yaw=18*act;look=-16*act
  arms[-1]=curve(u,(0,arms[-1]),(.18,V((-55,-32,101))),(.44,V((-15,-45,121))),(.67,V((-9,-29,112))),(1,arms[-1]))
  hands[-1]=act;bend[-1]=.2+.69*pulse(.57,.63)
  arms[1]=arms[1].lerp(V((45,3,98)),act)
 if dodge:
  act=pulse(.28,.54);sig=1 if name=='DodgeL' else (-1 if name=='DodgeR' else 0)
  hz-=act*16;tilt=18*sig*act;hx=4*sig*act;lean+=act*(24 if sig else -17);nod=act*(-9 if sig else 16)
  for k in (-1,1):
   boot[k].x+=k*act*(16 if sig else 7);boot[k].z+=max(0,sin(a)*k)*10;boot[k].y+=k*act*16
   arms[k]=arms[k].lerp(V((k*48-22*sig,17 if sig else -49,95+k*13)),act)
 if hurt:
  act=pulse(.16,.23);lean-=act*22;hz-=act*9;tilt=-11*act;yaw=17*act;nod=-11*act
  for k in arms:arms[k]=arms[k].lerp(V((k*18,-35,105+k*14)),act)
 if dead:
  act=arc((0,0),(.16,.34),(.41,.65),(.81,1),(1,1));drop=arc((0,0),(.41,0),(.8,1),(.87,.955),(1,1))
  hz=74.7-act*55+4.25*drop;lean=5+act*37+drop*55;hy=10*act;nod=-13*drop;look=52*drop
  for k in arms:
   arms[k]=arms[k].lerp(V((k*42,-56,10)),act);boot[k].y+=act*63;boot[k].z=9*cos(radians(64*act))+18.35*sin(radians(64*act));angles[k]=act*64
 if win:
  act=pulse(.41,.68,.97);hz+=2*act-6*pulse(.17,.18,.34);nod-=act*16;yaw=act*13
  arms[-1]=arms[-1].lerp(V((-28,-32,156)),act);hands[-1]=act;arms[1]=arms[1].lerp(V((45,6,95)),act)
 if tea:
  act=pulse(.39,.62,.96);nod=-10*act;cup=pulse(.5,.58,.75)
  arms[-1]=curve(u,(0,arms[-1]),(.21,V((-16,-33,95))),(.43,V((-1,-17.74,128.72))),(.63,V((-1,-17.74,128.72))),(.84,V((-15,-34,95))),(1,arms[-1]))
  hands[-1]=pulse(.17,.85);arms[1]=arms[1].lerp(V((10,-26,115)),act);hands[1]=act
 if offer:
  pick=pulse(.19,.27,.46);act=arc((0,0),(.32,0),(.62,1),(.9,1),(1,.98));yaw=-17*pick;look=-24*pick;nod=14*pulse(.47,.6,.88)-5*act
  hz-=5*act;lean+=act*9;tilt=-7*pick
  arms[-1]=curve(u,(0,arms[-1]),(.178,V((-21,30,104))),(.25,V((-18,32,100))),(.38,V((-40,2,98))),(.51,V((-18,-30,97))),(.68,V((-3.25,-40,112))),(.87,V((-3.25,-40,113))),(1,V((-4,-42,110))))
  arms[1]=curve(u,(0,arms[1]),(.33,V((25,-22,80))),(.56,V((13,-33,92))),(.69,V((3,-40,108.2))),(.87,V((3,-40,109.2))),(1,V((5,-41,104))))
  hands[-1]=arc((0,0),(.25,.3),(.53,1),(1,1));hands[1]=act
  bend[-1]=.23+.42*pick+.2*act;bend[1]=.33
 if old:
  act=sin(pi*u)**2
  if i==1:
   obj=V((1.6*sin(a),-39,97+act*6));lean=12+3*sin(a);nod=11
   arms[-1]=obj+V((-3,7,-2));arms[1]=obj+V((5+sin(a*2)*6,5,12+cos(2*a)*2));hands[-1]=1;hands[1]=.14
   orient=R(0,9*sin(2*a),17*sin(a))
  if i==2:
   nod=-19*act;lean=3-act*7;tilt=5*sin(a)
   obj=V((-18-22*act,-42+12*act,113+act*43))
   arms[-1]=obj+V((0,7,-6));arms[1]=V((20+7*sin(a),-34,97+act*14));orient=R(-9*act,14*sin(a),12*act);bend[-1]=.72
  if i==3:
   obj=V((0,-42,108+act*10));nod=14;look=11*sin(a);orient=R(26,-21*sin(a),0)
   for k in arms:arms[k]=obj+V((15*k,6,-2));bend[k]=.66
 settle=ease((f-20)/8) if dead else 0
 if dead:
  hz=hz*(1-settle)+23.712*settle
  lean+=settle*16.24
  nod-=settle*15.84
  for k in arms:
   boot[k].z-=.357*settle
   arms[k]=arms[k].lerp(V((k*42.4,-56,8.93)),settle)
 setbone('Hips',R((lean*.19+(42*drop if dead else 0))*(1-settle)+60.43*settle,tilt*.31,ho),V((hx,hy,hz)))
 setbone('Chest',R(lean,tilt,yaw))
 setbone('Head',R(lean+nod,tilt*.56,yaw+look))
 child('Pack',R(1.81*sin(a*2)*(1 if walk else .16),1.41*sin(a)))
 child('Fringe',R((19 if run else 7 if walk else 0)+4*sin(a*2-.47+(.47 if rest else .47)),3*sin(a),3.4*sin(a)))
 child('Mouth',R(),(0,.085,-.55*(sin(4*a)**2) if talk else 0))
 for k in (-1,1):
  q=key(k);child('Eye'+q,R(),(0,0,0))
  child('Brow'+q,R(0,k*(12*act if sw or hurt else 3*sin(a)),0),(0,0,1.21*sin(a*2) if talk else -.86*act if sw else .21*sin(a)))
  root=point('Hips',bp['Thigh'+q]);A='Thigh'+q;B='Shin'+q;C='Boot'+q
  hip=bp[B]-bp[A];shin=bp[C]-bp[B]
  ankle=ik(A,B,C,root,boot[k],(k*(.58 if plant else .14)+(k*act*2.4 if dead else 0),-1,.03-1.44*settle),hip.length,shin.length,hip,shin)
  setbone(C,R(angles[k],0,(-4*k if not walk else 0)),ankle)
  A='Arm'+q;B='Fore'+q;C='Hand'+q
  start=point('Chest',bp[A]);upper=bp[B]-bp[A];lower=bp[C]-bp[B]
  wrist=ik(A,B,C,start,arms[k],(k*.59,.86,-1.06),upper.length,lower.length,upper,lower)
  if settle:
   # elbow level held under the gathered sleeve, shoulders finish sinking a beat later
   end=wrist;A0=start;K=wp[B]
   z=max(9.692,K.z)*(1-settle)+(9.692+.45*(1-settle))*settle
   vec=end-A0;vec.z=0;D=vec.length;vec.normalize()
   aa=upper.length**2-(A0.z-z)**2;bb=lower.length**2-(end.z-z)**2
   m=(aa-bb+D*D)/(2*D)
   K=A0+vec*m+V((-vec.y,vec.x,0))*k*sqrt(max(.001,aa-m*m))
   K.z=z
   center=start+(end-start)*((upper.length**2-lower.length**2+(end-start).length**2)/(2*(end-start).length**2))
   K=center+(wp[B]-center).lerp(K-center,ease((f-20)/5)).normalized()*(K-center).length
   setbone(A,upper.rotation_difference(K-start),start);setbone(B,lower.rotation_difference(end-K),K)
  palm=Matrix(((0,-k,0),(0,0,1),(-k,0,0))).to_quaternion()
  if tea and k==-1:palm=R(-19*cup)@palm
  g=V((0,0,-1)).rotation_difference((wrist-wp[B]).normalized())
  if old and i in [2,3] or (old and i==1 and k==1):g=R(-81,0,0)
  setbone(C,g.slerp(palm,hands[k]).slerp(R(-67,0,-k*10),settle),wrist)
  for j in range(4):
   r=bend[k]*(1+j*.14)
   child('Digit'+str(j)+q,R((j-1.5)*2.9,k*r*29,0));child('Tip'+str(j)+q,R(0,k*r*46,0))
  child('Thumb'+q,R(12*bend[k],k*15*bend[k],k*17*bend[k]));child('ThumbEnd'+q,R(11*bend[k],k*21*bend[k],0))
 if i==0:
  hand=point('Hand.R',(-44,0,67))
  setbone('Tea',R(-22*cup),hand+V((0,0,2.56)))
  setbone('PalmBud',Q(),hand+V((0,0,2)))
  aim=hand+V((1.43,0,8.49))
  if offer:aim=point('Pack',(0,37,103)).lerp(aim,arc((0,0),(.24,0),(.345,1),(1,1)))
  setbone('FinalSeed',R(0,3*sin(a),7*sin(a)),aim)
 else:setbone('Token',orient,obj)
 return wp,wq

def agenda(j):
 return [('Idle',90),('Talk',60)]+([('Walk',30),('Run',14),('TurnL',16),('TurnR',16),('PickUp',36),('Plant',42),('Brush1',10),('Brush2',10),('Brush3',16),('DropSeed',16),('Recall',12),('Dodge',9),('DodgeL',9),('DodgeR',9),('Drink',36),('Hit',14),('Down',35),('Victory',60),('ReturnSeed',96)] if not j else [(['','UseBowl','UseKite','UseAstrolabe'][j],84)])
def animate():
 global bn,bp
 scene.timeline_markers.clear()
 info=[];last=1
 for j,(col,rig,obs,bn,sc) in enumerate(assembled[:4]):
  bp={n:V(pt)for n,(par,pt) in bn.items()}
  ad=rig.animation_data_create();a=bpy.data.actions.new('AN_'+cast[j]);a.use_fake_user=True;ad.action=a
  pb=rig.pose.bones
  for p in pb:p.rotation_mode='QUATERNION'
  inv={n:pb[n].bone.matrix_local.to_quaternion().inverted()for n in bn}
  fr=1;clips=[];prev={}
  for name,N in agenda(j):
   loop=name in ['Idle','Talk','Walk','Run'] or name.startswith('Use')
   clips.append(dict(name=name,start=fr,end=fr+N,loop=loop))
   if not j:scene.timeline_markers.new(name,frame=fr)
   for f in range(N+1):
    pos,rot=pose(j,name,f,N)
    for n,(par,pt) in bn.items():
     if not par:continue
     p=pb[n];r=inv[n]@rot[par].inverted()@rot[n]@inv[n].inverted()
     if n in prev and r.dot(prev[n])<0:r.negate()
     p.rotation_quaternion=r;prev[n]=r
     p.keyframe_insert('rotation_quaternion',frame=fr+f,group=n)
     if n in ['Hips','Mouth','Token','PalmBud','FinalSeed','Tea','Brow.R','Brow.L']:
      p.location=(inv[n]@(rot[par].inverted()@(pos[n]-pos[par])-(bp[n]-bp[par])))*sc
      p.keyframe_insert('location',frame=fr+f,group=n)
   fr+=N+3
  last=max(last,fr)
  for o in obs:
   nm=o.name.split('.')[0]
   if nm in ('Sprout','Offering','HandProp','SeedCarried'):
    for c in clips:
     vals=[(0,nm=='SeedCarried')]
     if nm=='Offering' and c['name']=='ReturnSeed':vals+=[(24,True),(92,False)]
     if nm=='SeedCarried' and c['name']=='ReturnSeed':vals+=[(24,False)]
     if nm=='HandProp' and c['name']=='Drink':vals+=[(5,True),(31,False)]
     if nm=='HandProp' and c['name'].startswith('Use'):vals=[(0,True)]
     if nm=='Sprout' and c['name'] in ('Plant','DropSeed','Recall','Victory'):vals+=[(int(.24*(c['end']-c['start'])),True),(int(.76*(c['end']-c['start'])),False)]
     for frame,on in vals:
      for prop in ['hide_render','hide_viewport']:
       setattr(o,prop,not on);o.keyframe_insert(prop,frame=c['start']+frame)
  info.append(dict(actor=cast[j],clips=clips))
 scene.frame_end=last;scene.frame_set(1)
 open(O+'Acting.json','w').write(json.dumps(dict(actors=info),indent=2))


