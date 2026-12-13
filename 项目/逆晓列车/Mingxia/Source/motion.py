# phase-driven performance; actor displacement and facing are managed by gameplay
def locomotion(kind,move,t):
 P=defaults(kind,t);a=t*tau;run=move=='Run';back=move=='Back';side=move.startswith('Strafe');direction=-1 if move.endswith('R') else 1;turn=move.startswith('Turn')
 P.update(lean=22 if run else 9 if side else -4 if back else 6,tilt=-4*sin(a),yaw=16*sin(a+.41) if run else 8*sin(a+.4),hip=V((2.36*sin(a),0,(80 if run else 83)+(3.41 if run else 1.69)*cos(2*a-1))),wave=a*2,flow=29+3*sin(a*2) if run else 9+2*sin(a*2),wind=direction*19 if side else 8*sin(a-.68),nod=1.26*sin(2*a),look=-3*sin(a))
 if turn:P.update(yaw=direction*24*sin(a),look=direction*17*sin(pi*t),wind=-direction*15*sin(pi*t))
 for s,d in sides:
  u=(t+(.5 if s<0 else 0))%1
  swing=sin(tau*u);k=max(0,sin(tau*(u-.5)))
  stride=seq(u,(0,-33 if run else -23),(.18,-8),(.39,29 if run else 15),(.55,38 if run else 21),(.76,6),(.95,-33 if run else -23),(1,-33 if run else -23))
  lift=seq(u,(0,0),(.36,0),(.59,27 if run else 8),(.75,24 if run else 9),(.94,1),(1,0))
  toe=(46 if run else 14)*pulse(u,.368,.561,.66,.89)
  P[d+'f']=V((s*(10 if run else 12),stride*(-1 if back else 1),9+lift))
  if side:P[d+'f']=V((s*18-stride*.62*direction,-s*6,9+lift))
  if turn:P[d+'f']=V((s*(13+k*5),s*direction*stride*.5,9+lift))
  P[d+'toe']=toe
  P[d+'h']=V((s*(26 if not side else 32)+2*sin(a),(-17 if run else -15)-stride*(1.1 if run else .77)*(-1 if back else 1),(103 if run else 89)+max(0,stride)*(.79 if run else .38)))
  if side or turn:P[d+'h']=V((s*(31+5*cos(a)),-19+s*9*sin(a),100+6*cos(a)))
 for k in ['Arc_L','Arc_R','SunWheel']:
  P[k][1]+=24 if run else 12;P[k][2]+=3*sin(2*a-.84)
 return P
def event(kind,move,t):
 P=defaults(kind,t);sun=kind=='Sun';a=t*tau
 def key(field,*keys):P[field]=vec(t,(0,P[field]),*keys,(1,P[field]))
 def peak(f,at,end):
  return pulse(t,0,f,at,end)
 def fade(t0,t1):
  for k in ['Arc_L','Arc_R','SunWheel']:P[k][6]*=1-ramp(t,t0,t1)
 if move in ('Jump','Fall','Land'):
  if move=='Jump':lift=ramp(t,.16,.82);crouch=peak(.17,.2,.49);P['flow']=3-14*sin(pi*t)
  if move=='Fall':lift=1;crouch=0;P['flow']=22+4*sin(a);P['wave']=a
  if move=='Land':lift=1-ramp(t,0,.23);crouch=peak(.29,.37,1);P['flow']=16-19*sin(pi*t)
  P.update(hip=V((0,0,87-14*crouch+2*lift)),lean=5+18*crouch+4*lift,yaw=13-31*lift,nod=-8*lift+7*crouch)
  P['Lf']+=V((1,-10,28))*lift;P['Rf']+=V((-3,16,14))*lift
  P['Ltoe']=lift*23;P['Rtoe']=lift*37
  P['Rh']+=V((-9,-18,62))*lift+V((-11,8,-17))*crouch
  P['Lh']+=V((19,33,18))*lift+V((11,7,-11))*crouch
  if move=='Fall':
   P['Lh']=V((57,-9,113+4*sin(a)));P['Rh']=V((-55,-19,116-4*sin(a)));P['lean']=12
 if move=='Dodge':
  q=peak(.22,.54,1);z=peak(.31,.48,.88)
  P.update(hip=V((8*q,-5*q,87-24*q)),lean=6+50*q,tilt=14*z,yaw=-46*q,wind=-29*z,flow=38*z,nod=-12*z,curl=.91)
  key('Lh',(.25,(8,-45,94)),(.63,(28,-24,71)))
  key('Rh',(.25,(-42,9,91)),(.59,(-26,25,93)))
  P['Rf']+=V((-6,25,18))*z;P['Rtoe']=36*z
  for k in ('Arc_L','Arc_R','SunWheel'):P[k][1]+=38*z;P[k][2]-=24*q;P[k][3]+=43*z
 if move in ('Parry','Riposte'):
  hit=move=='Riposte'
  brace=1-ramp(t,.15,.41) if hit else peak(.13,.45,.92)
  turn=pulse(t,.079,.31,.43,.98) if hit else 0
  ret=pulse(t,.29,.56,.73,1) if hit else 0
  relax=0 if hit else pulse(t,.42,.68,.72,1)
  P.update(hip=V((4*brace-6*turn,-7*brace+2*turn,87-10*brace-8*turn-5*relax)),lean=5+14*brace+9*turn-6*ret+9*relax,yaw=13+17*brace+39*turn-45*ret,tilt=3*brace+11*turn-8*ret,nod=8*brace+3*turn-9*ret+7*relax,look=-11*turn+7*ret,iris=-.21*turn+.11*ret,curl=.93-.44*ret,brow=-.39*brace-.21*ret,wind=18*turn-15*ret,flow=10*turn+6*ret)
  P['Lh']=V((27,-12,87)).lerp(V((-5,-45,134)),brace).lerp(V((28,-37,118)),turn).lerp(V((48,8,104)),ret)
  P['Rh']=V((-28,-16,87)).lerp(V((11,-47,115)),brace).lerp(V((-30,-25,86)),turn).lerp(V((6,-52,159)),ret)
  if hit:
   P['Rh']=vec(t,(0,(11,-47,115)),(.12,(9,-42,112)),(.34,(-31,-22,89)),(.55,(-7,-59,125)),(.73,(16,-46,161)),(1,(-23,-32,108)))
   P['look']+=-4*ramp(t,.59,.9);P['eyeZ']=.14*ret
  for s,k in ((1,'Arc_L'),(-1,'Arc_R'),(1,'SunWheel')):
   x=0 if k=='SunWheel' else s*19
   start=P[k].copy();p=V((x,-58,118+s*6,5,86*s if k!='SunWheel' else 0,4,start[6]))
   P[k]=start.lerp(p,brace).lerp(V((42+x,-38,90,36,110*s,34,start[6])),turn)
   if hit:
    P[k]=vec(t,(0,p),(.12,p+V((0,5,-3,0,5,0,0))),(.34,(x-35,-33,78,40,145*s,-43,start[6])),(.56,(x,-131,120,9,218*s,36,start[6])),(.73,(x+26,-77,172,-29,288*s,61,start[6])),(1,start))
 if move=='Hurt':
  q=peak(.16,.23,.9);recoil=peak(.38,.58,1)
  P.update(hip=V((-7*q,6*q,87-9*recoil)),lean=6-31*q+14*recoil,tilt=-9*q,yaw=11-29*q,blink=q,nod=-11*q+12*recoil,flow=-9*q+16*recoil,wind=22*q)
  P['Lh']+=V((22,-10,15))*q;P['Rh']+=V((15,-14,29))*recoil
 if move=='Death':
  fall=ramp(t,.1,.72);kneel=ramp(t,.08,.45);roll=ramp(t,.38,.78)
  P.update(hip=vec(t,(0,(0,0,87)),(.16,(-4,5,80)),(.43,(-7,13,38)),(.66,(-9,23,16.5)),(.79,(-9,24,17.1)),(.92,(-9,24,16.1))),lean=seq(t,(0,6),(.18,-22),(.41,23),(.67,-91),(.75,-85),(.88,-93)),tilt=-6*fall,yaw=12-7*fall,nod=-64*roll,blink=ramp(t,.08,.31),roll=14*roll,dive=roll,flow=-1*roll,wind=-4*roll)
  for s,d in sides:
   P[d+'f']=P[d+'f'].lerp(V((s*18,-48+s*6,9.34)),fall)
   P[d+'toe']=-61*fall;P[d+'f'].z+=2.1*sin(fall*pi);P[d+'h']=P[d+'h'].lerp(V((s*39-12,41+s*7,7.47)),fall)
  fade(.13,.57)
 if move=='Heal':
  hold=peak(.33,.57,.94)
  P.update(nod=11*hold-18*peak(.55,.64,.95),look=-11*hold,blink=peak(.4,.6,.82),roll=4*hold)
  key('Rh',(.24,(-16,-18,102)),(.43,(-11,-29,137)),(.62,(-7,-26,144)),(.81,(-13,-22,111)))
  key('Lh',(.4,(6,-27,117)),(.6,(7,-29,123)))
 if move=='Victory':
  q=peak(.21,.61,.82);v=peak(.64,.73,.94);fade(.32,.61)
  P.update(look=-18*q+23*v,yaw=18-31*q+16*v,tilt=-6*q,nod=4*q-14*v,roll=5*q,blink=pulse(t,.39,.41,.422,.441)+pulse(t,.66,.679,.692,.713),wave=2*a,hip=V((-4*q,0,87+2*v)))
  key('Rh',(.14,(-23,-25,105)),(.27,(-13,-24,153)),(.46,(-15,-24,152)),(.59,(-38,-24,162)),(.71,(-29,-10,182)),(.82,(-61,-14,129)))
  key('Lh',(.25,(16,-8,102)),(.72,(18,-10,103)))
  P['Rw']=-34*q;P['curl']=.8*v
 if move=='Switch':
  q=peak(.34,.42,.96)
  P.update(yaw=-37*q+8,tilt=-12*q,wind=21*q,lean=7+4*q)
  key('Lh',(.32,(-9,-32,112)),(.68,(55,-33,123)))
  key('Rh',(.35,(6,-29,121)),(.61,(-45,-29,133)))
  for s,k in ((1,'Arc_L'),(-1,'Arc_R'),(1,'SunWheel')):
   u=ramp(t,.18,.71);inc=(k=='SunWheel')==sun
   P[k][6]=u if inc else 1-u;P[k][0]*=1-.76*q;P[k][1]-=54*q;P[k][4]+=s*180*(1-u if inc else u)
 return P

