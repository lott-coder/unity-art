from studio import *
# Editable art direction for pose keys. feet are ankle targets. Local space, no gameplay translation.
def pose(**kw):
 p=dict(x=0,h=482,lean=6,yaw=36,hip=46,look=54,nod=1,tilt=0,
  back=[-187,60,54,35,0],lead=[200,60,-63,80,0],
  hand=[-38,494,256,-18,-5,0],saya=[164,590,113,-7,0],open=0,
  plume=0,coat=0,blink=1,mouth=1,wind=0,twist=0)
 p.update(kw);return {k:np.asarray(a,dtype=float) for k,a in p.items()}
def alt(p,**kw):return {**p,**{k:np.asarray(a,dtype=float) for k,a in kw.items()}}
idle=pose()
low=pose(h=276,x=-62,lean=24,yaw=45,nod=-6,back=[-171,78,110,24,14],lead=[195,60,-80,82,0],saya=[100,366,205,-5,0],hand=[94,317,278,-12,-9,0],coat=28,plume=-9)
air=pose(x=-6,h=478,lean=17,hip=62,back=[-256,237,64,65,58],lead=[140,292,-60,81,27],saya=[87,598,146,1,0],hand=[11,548,236,-10,-20,0],coat=34,plume=17)
lock=pose(x=-74,h=342,lean=29,hip=64,yaw=64,nod=2,look=60,back=[-241,69,80,48,7],lead=[225,60,-84,79,0],hand=[120,502,230,-6,-180,0],saya=[65.3,496.25,230,6,0],coat=31,plume=-3)
down=pose(h=111,x=-44,lean=-86,nod=72,look=20,yaw=16,hip=47,back=[321,65,55,72,0],lead=[436,68,-60,83,0],hand=[-270,64,247,1,-15,0],saya=[-86,91,151,-1,0],coat=35,plume=-20,blink=.08)
def orient(y,front):
 q=unit(y);r=unit(np.cross(q,front));return np.stack([r,q,np.cross(r,q)],1)
def ik(p,t,a,b,pole):
 axis=unit(t-p);dist=np.linalg.norm(t-p)
 length=min(a+b-.001,max(abs(a-b)+.1,dist));d=(length*length+a*a-b*b)/2/length
 mid=p+axis*d+unit(pole-axis*np.dot(pole,axis))*sqrt(max(0,a*a-d*d))
 return mid+(dist-length)*axis*.5
def solve(q,wave=0):
 o={};zero=np.zeros(3);hip=v(q['x'],q['h'],0)
 lean,yaw,nod=q['lean'],q['yaw'],q['nod']
 rh=rz(-lean*.22)@ry(q['hip']);r=rz(-lean)@ry(yaw)@rx(q['twist'])
 b=hip+rz(-lean*.65)@Y*121
 neck=b+r@Y*223+r@Z*4
 head=rz(-nod)@ry(q['look'])@rx(q['tilt'])
 o['Hips']=(hip,rh);o['Chest']=(b,r);o['Head']=(neck,head)
 o['Eyes']=(neck+head@Y*43,head,v(1,q['blink'],1))
 o['Mouth']=(neck+head@Y*15,head,v(1,q['mouth'],1))
 plume=neck+head@v(0,111,-61);rp=rz(q['plume']+wave*3)@ry(72+wave*6)
 o['Plume']=(plume,rp);o['Spray']=(plume+rp@v(0,-31,-117),rz(q['plume']*.45+wave*7)@rp)
 hand=q['hand'];saya=q['saya'];sg=saya[:3];g=hand[:3]
 rg=ry(hand[4])@rz(hand[3]);rs=ry(saya[4])@rz(saya[3])
 for side,name in [(-1,'grip'),(1,'sheath')]:
  sh=b+r@v(87*side,162,0)
  delta=(g+rg@v(-7,24,0) if side==-1 else sg+rs@v(-57,32,0))-sh
  offset=max(0,np.linalg.norm(delta)-367)*unit(delta)
  if side==-1:g=g-offset
  else:sg=sg-offset
 o['Grip']=(g,rg@rx(hand[5]));o['Saya']=(sg,rs)
 rl=rs@rx(q['open'])
 o['Lock']=(sg+rs@v(0,-22,15)-rl@v(0,-22,15),rl)
 o['HandR']=(g,rg);o['HandL']=(sg-rs@X*50,rs)
 for s,l in [(-1,'R'),(1,'L')]:
  anchor=hip+rh@v(72*s,84,-26)
  k=q['coat']+wave*3+s*10+13+np.clip((235-q['h'])/110,0,1)*7
  rc=rz(-k)@ry(47+s*14)
  o['Coat'+l]=(anchor,rc)
  o['Tail'+l]=(anchor+rc@v(s*51,-190,-79),rz(wave*6-k*.31-4*s)@rc)
  foot=q['back' if s<0 else 'lead'];ank=foot[:3];rot=ry(foot[3])@rx(foot[4])
  if ank[1]<144 and foot[4]>0:
   ank=ank.copy();ank[1]=max(ank[1],np.dot([0,60,102],rot.T@Y*-1)+120*cos(foot[4]*pi/180))
  o['Boot'+l]=(ank,rot)
  joint=hip+rh@v(s*52,0,0)
  front=ry(foot[3])@Z
  knee=ik(joint,ank,237,234,front+Y*(.47 if ank[1]>132 else .08))
  for name,start,end,d in [('Thigh',joint,knee,237),('Leg',knee,ank,234)]:
   # slight stretch only for stylized kicks. distributed between thigh and shin
   rr=basis(start-end,ry(foot[3])@X)
   o[name+l]=(start,rr,v(1,np.linalg.norm(end-start)/d,1))
  sh=b+r@v(87*s,162,0)
  pos,mat=o['Hand'+l]
  target=pos+mat@v(-7,24 if s<0 else 32,0)
  pole=v(-.86,-.95+np.clip((260-q["h"])/90,0,1)*1.51,-s*1.4)
  if s==1:pole=v(.68,-.5+np.clip((230-q["h"])/100,0,1)*.88,-1.)
  elbow=ik(sh,target,166,186,pole)
  for name,start,end,d in [('Arm',sh,elbow,166),('Wrist',elbow,target,186)]:
   rr=basis(start-end,unit(np.cross(target-sh,pole)))
   o[name+l]=(start,rr,v(1,np.linalg.norm(end-start)/d,1))
 return o
def keys(rows,t):
 for i,(a,p) in enumerate(rows[1:]):
  if t<=a:
   b,z=rows[i];u=np.clip((t-b)/max(.001,a-b),0,1);u=.14*u+.86*u*u*(3-2*u)
   return {k:mix(z[k],p[k],u) for k in p}
 return rows[-1][1]
# Mouth pivots at the lip. The last ~500 of blade swings free through the open face.
half=alt(lock,x=-35,h=389,lean=19,yaw=42,hand=[208,513,283,-18,-103,0],saya=[102,526,200,2,0],open=96,coat=19)
nest=alt(lock,x=-45,h=370,lean=24,hand=[192,504,270,-4,-179,0],saya=[62,495,220,4,0],open=96)
seated=alt(lock,open=96)
release=alt(lock,x=17,h=330,lean=32,hip=69,yaw=-6,hand=[321,539,264,-4,-177,0],saya=[-82,536,189,4,0],open=101,plume=-12,coat=34)
through=alt(release,x=69,h=329,yaw=-25,lean=37,hand=[412,524,242,-3,-95,58],saya=[-96,512,145,5,0],plume=-19,coat=38)
slash=alt(through,h=332,x=104,lean=39,yaw=-35,hip=64,hand=[501,518,142,1,0,65],saya=[-57,490,146,8,0],back=[-187,100,50,56,30],lead=[344,60,-58,81,0],plume=-24,coat=43,look=68)
settle=alt(slash,x=91,h=311,lean=45,yaw=-32,hand=[462,470,87,-10,21,32],saya=[-74,493,138,4,0],open=0,coat=38,plume=-31)
def trial():
 allmeshes()
 d=packed();print(len(d[0]),len(d[5]))
 q=Viewer(d)
 poses=[idle,low,lock,release,through,slash,settle,down]
 for i,p in enumerate(poses):
  print(i,[(k,round(r[2][1],2)) for k,r in solve(p).items() if len(r)==3 and r[2][1]>1.01])
 sheet([q.draw(solve(p),window=(75,511,2630,1210),width=810,edge=2.4) for p in poses],2,'draft.png')


clips={};hits={};loops=set();info={}
def put(name,rows,loop=False,hit=None,desc=''):
 n=int(rows[-1][0])
 assert all(b[0]>a[0] for a,b in zip(rows,rows[1:])),(name,[a for a,b in rows])
 if loop:loops.add(name)
 if hit:hits[name]=hit
 info[name]=[n,desc]
 clips[name]=[solve(keys(rows,t),sin(t/n*2*pi)*(1 if loop else .58)) for t in range(n+1)]
def walk(back):
 name='WalkB' if back else 'WalkF'
 count=34 if back else 26;speed=-17 if back else 24;frames=[];loops.add(name)
 for t in range(count+1):
  phase=t/count;u=2*pi*phase
  def step(offset):
   k=(phase+offset)%1
   a,b=([-125,55] if offset else [133,-68]);lift=0
   if k<.56:x=a+(.28-k)*count*speed
   else:
    f=(k-.56)/.44;lift=sin(f*pi)**1.2;x=a+(.56*(.5-.5*cos(f*pi))-.28)*count*speed
   return [x,60+lift*(43 if back else 53),b,40 if offset else 76,lift*18]
  frames.append(solve(alt(idle,h=455-16*cos(2*u),lean=(0 if back else 10)+cos(u)*2,
   hand=[-30+sin(u)*48,496-18*cos(2*u+.4),242,-14+cos(u)*4,-8,0],
   saya=[146-22*sin(u+.5),559-18*cos(2*u-.6),123,-5+sin(u)*2,0],
   yaw=38+9*sin(u),hip=54-9*sin(u),back=step(.5),lead=step(0),plume=5*sin(u-.6),coat=(0 if back else 11)+5*sin(u)),sin(u)))
 clips[name]=frames;info[name]=[count,'']
def states():
 steady=alt(idle,h=474,lean=8,hand=[-39,479,241,-15,-7,0],saya=[167,585,117,-8,0],plume=3,coat=4)
 blink=alt(steady,blink=.045,nod=3)
 put('Idle',[(0,idle),(37,steady),(43,blink),(47,steady),(68,alt(idle,h=487,nod=-3,plume=-3,coat=1)),(96,idle)],True)
 walk(False);walk(True)
 brace=alt(low,x=-22,h=333,lean=19,hand=[51,435,223,-18,-11,0],saya=[114,459,134,-6,0],coat=19)
 drive=alt(brace,x=46,lean=44,back=[-320,100,57,63,28],lead=[168,126,-52,82,26],hand=[-94,413,202,-11,-22,0],saya=[165,462,150,2,0],coat=26,plume=-20)
 plant=alt(brace,x=98,lean=32,back=[-116,100,44,61,24],lead=[346,60,-77,81,0],hand=[15,438,239,-7,-16,0],coat=31,plume=-12)
 put('DashF',[(0,idle),(2,brace),(5,drive),(9,plant),(11,alt(plant,h=369,lean=22)),(13,idle)])
 put('DashB',[(0,idle),(2,brace),(6,alt(idle,lean=-16,back=[-300,132,57,46,24],lead=[166,126,-49,67,35],hand=[-6,527,215,17,-30,0],coat=17,plume=17)),(11,alt(brace,back=[-304,60,91,48,0],x=-121,lean=-3)),(15,idle)])
 put('Crouch',[(0,low),(23,alt(low,h=270,nod=-3,plume=4,coat=32)),(48,low)],True)
 put('CrouchIn',[(0,idle),(5,alt(low,h=258)),(9,low)])
 lift=alt(idle,h=515,lean=9,hand=[-55,576,218,13,-24,0],lead=[143,105,-65,82,31],back=[-137,120,78,53,46],coat=2)
 fall=alt(air,lean=24,hand=[133,594,193,-23,-9,0],plume=-27,coat=45,lead=[195,95,-64,78,18],back=[-101,175,60,43,41])
 put('JumpStart',[(0,idle),(3,brace),(6,lift)])
 put('Jump',[(0,lift),(11,alt(air,plume=22,coat=8)),(23,air),(33,fall),(46,alt(fall,h=426,lead=[176,60,-77,78,0],back=[-153,88,52,51,13]))])
 put('Land',[(0,alt(air,h=413,lead=idle['lead'],back=idle['back'])),(3,brace),(7,alt(brace,plume=13,coat=4)),(12,idle)])
 guard=alt(idle,x=-40,h=429,yaw=13,lean=10,nod=10,hand=[151,594,263,69,-12,0],saya=[137,605,128,-6,0],look=53)
 guardc=alt(low,lean=21,hand=[168,417,227,63,-24,0],saya=[147,396,122,-5,0])
 for k,p in [('Guard',guard),('GuardLow',guardc)]:
  put(k,[(0,p),(3,alt(p,x=-98,h=p['h']-30,nod=17,plume=9)),(11,p)],True)
 hurt=alt(idle,h=433,x=-78,lean=-12,yaw=58,nod=-28,tilt=-10,blink=.15,hand=[-189,521,217,-8,-23,5],saya=[21,565,156,-5,0],plume=16,mouth=2)
 hard=alt(hurt,h=377,x=-119,lean=-36,nod=-57,tilt=-18,blink=.065,hand=[-306,412,182,-16,-13,0],saya=[-3,532,106,4,0],lead=[149,144,-96,74,36],plume=28,coat=4)
 put('HitLight',[(0,alt(idle,nod=-10)),(2,hurt),(6,alt(hurt,h=411,lean=0,nod=6)),(13,idle)])
 put('HitHeavy',[(0,hurt),(4,hard),(8,alt(hard,h=334,plume=8)),(15,brace),(24,idle)])
 put('HitCharge',[(0,lock),(3,alt(nest,blink=.08,lean=9,nod=-21)),(6,alt(half,blink=.1)),(11,hurt),(21,idle)])
 put('Caught',[(0,guard),(3,alt(hurt,lean=15,x=27,nod=6)),(7,alt(hurt,lean=32,x=56))])
 put('Tech',[(0,guard),(4,alt(hurt,x=-28,blink=1,nod=1)),(9,brace),(13,idle)])
 thrown=alt(hard,h=278,lean=-62,nod=-29,back=[123,211,90,61,53],lead=[327,263,-76,77,62],hand=[-405,190,170,4,-15,0],saya=[-169,250,119,-2,0],coat=28)
 bounce=alt(down,h=164,lean=-70,nod=16,lead=[404,159,-69,72,47],hand=[-218,126,249,7,-14,0])
 put('Fallen',[(0,hurt),(6,hard),(14,thrown),(20,down),(23,bounce),(29,down),(34,down)])
 put('Rise',[(0,down),(3,bounce),(6,alt(brace,h=221,lean=18,lead=[229,60,-70,78,0],back=[-152,98,99,48,16])),(9,brace),(12,idle)])
 put('Lose',[(0,hurt),(5,thrown),(13,down),(16,bounce),(21,down),(32,alt(down,hand=[-280,49,233,1,-14,0],blink=.04,nod=81)),(72,alt(down,h=108,blink=.045,nod=78)),(128,down)])
 ready=alt(idle,back=[-86,60,52,28,0],lead=[115,60,-51,64,0],h=517,yaw=19,hip=22,lean=-3,hand=[-83,607,213,43,-10,0],saya=[136,622,128,1,0],nod=-6)
 put('Intro',[(0,alt(ready,hand=[-154,526,154,-25,-31,0],look=15,blink=.07,nod=13)),(22,alt(ready,look=34,nod=8)),(37,ready),(47,alt(ready,hand=[-8,669,247,6,-8,0],yaw=36,look=54)),(58,brace),(69,steady),(76,idle)])
 win=alt(ready,look=19,tilt=-2,hand=[-146,622,179,99,-28,0],saya=[156,618,109,-7,0],nod=-6,plume=10)
 put('Win',[(0,idle),(15,brace),(31,alt(ready,hand=[-99,600,212,-13,-24,0])),(46,alt(win,hand=[-115,717,193,104,-23,0],look=45)),(64,win),(82,alt(win,blink=.06,nod=5)),(95,alt(win,nod=-1,look=9)),(128,win)])
 put('Charge',[(0,idle),(4,half),(7,nest),(10,seated),(13,lock),(26,alt(lock,plume=6,h=336,coat=35)),(33,alt(lock,h=341,lean=31)),(36,lock)])
 put('Full',[(0,lock),(4,alt(lock,h=332,nod=5,lean=33)),(10,lock),(31,alt(lock,h=337,plume=3,coat=35)),(48,lock)])
 put('Feint',[(0,lock),(2,seated),(4,nest),(7,alt(half,hand=[132,477,280,-12,-112,0])),(9,alt(idle,h=403,hand=[1,409,252,-22,-52,0])),(11,idle)])

def attacks():
 rows=[r for r in json.loads(Path(__file__).with_name('strikes.json').read_text('utf-8-sig')) if r['id'].startswith('Ran_')]
 for row in rows:
  name=row['id'][4:];a=row['start'];z=a+row['active']-1;n=z+row['recover']
  p=0 if name=='Throw' else 'LMH'.index(name[-1] if name[0] in 'QFDB' else name[-2])
  src=idle;kind='edge';add=[];extra=[]
  crouch=name.startswith('C');jump=name.startswith('J')
  if name[0] in 'QF':
   full=name[0]=='F';pre=alt(lock,x=-74-8*p,h=337-p*6,lean=31+p,nod=5,plume=7)
   prep=alt(release,x=-3+10*p,hand=[267+p*22,532+6*p,269,-4,-172,6])
   cut=alt(slash,x=56+22*p,h=368-16*p,lean=27+4*p,yaw=-9-5*p,hand=[396+51*p+10*full,472+16*p,165,3,-(2-p)*(18 if full else 21),48+8*p],lead=[275+p*37,60,-59,83,0])
   stop=alt(settle,x=65+25*p,h=345-20*p,lean=32+6*p,hand=[366+46*p,462,120,-7,11+4*p,52],lead=cut['lead'])
   sw=alt(through,hand=[354+32*p,494+19*p,251,-16,-82,48],lead=[254+p*34,110,-77,80,18])
   key=[(0,lock),(a-3,alt(pre,open=96)),(a-2,prep),(a-1,sw),(a,cut),(z,alt(cut,plume=-27,coat=51,h=cut['h']-12,hand=cut['hand']+v(-1,-9,0,-3,5,1))),(z+3,stop),(z+row['recover']*.58,alt(stop,x=37,yaw=5,lean=22,hand=[162,431,267,-16,4,0],saya=[98,500,128,-5,0])),(n,idle)]
   put(name,key,False,(a,z,'full' if full else 'edge'),row['title'])
   if not full:
    prefix=[(0,idle),(max(1,(a-3)*.35),half),((a-3)*.7,nest)]
    put('Tap'+name,prefix+key[1:],False,(a,z,'edge'),'点按'+row['title'])
   continue
  if name[0]=='D':
   pre=alt(low,h=299,lean=34,hand=[43,266,211,-8,-73,0],saya=[114,441,107,3,0],plume=-14)
   cut=alt(low,x=80,h=369,lean=17,yaw=-19,look=63,nod=-18,hand=[340,382,221,-8,-58+p*5,15],saya=[0,483,145,8,0],coat=43,plume=21)
   stop=alt(idle,x=84,h=463+p*18,lean=-3,yaw=-18,look=61,nod=-23,hand=[247,862+29*p,191,71+8*p,-17,178],saya=[129,571,141,-6,0],back=[-113,114,85,41,42],lead=[264,60,-55,83,0],coat=11,plume=33)
   add=[(a+(z-a)*.48,alt(cut,hand=[371,678,192,35+3*p,-57+15*p,162],h=424,lean=10))]
   extra=[(z+7,alt(stop,h=436,plume=8,hand=[180,837,180,78+8*p,1,175])),(z+row['recover']*.68,alt(idle,h=390,hand=[131,603,244,12,-52,45]))]
  elif name[0]=='B':
   pre=alt(idle,x=-92,h=351,lean=4,yaw=95,hand=[-156,433,229,-8,-145,51],saya=[38,496,133,6,0],back=[-271,86,55,37,14],lead=[144,117,-80,82,27],plume=25)
   cut=alt(low,h=263,x=-52,lean=39,hip=77,yaw=-23,hand=[301+31*p,248,233,-8,-38+18*p,55],saya=[39,391,139,8,0],lead=[313,60,-96,83,0],back=[-191,62,91,43,0],coat=48,plume=-16)
   stop=alt(cut,hand=[316+19*p,191,212,-6,39-p*12,44],h=251,lean=44,coat=44)
   extra=[(z+5,alt(stop,x=-88,lean=38,plume=-26)),(z+row['recover']*.54,low)]
  elif name=='Throw':
   kind='push'
   pre=alt(idle,h=418,x=-26,lean=23,yaw=68,hand=[-125,446,243,-17,-41,0])
   cut=alt(idle,x=75,h=437,lean=31,yaw=64,hand=[-72,458,200,-14,-44,0],saya=[481,642,124,9,0],lead=[277,60,-93,80,0],coat=21)
   stop=alt(cut,x=87,h=373,lean=24,saya=[405,550,140,2,0])
   extra=[(z+3,alt(stop,x=-23,yaw=47,lean=8,saya=[249,559,132,-1,0])),(z+6,alt(cut,x=163,lean=40,yaw=55,saya=[662,694,175,5,0],coat=42,plume=-25)),(z+10,alt(cut,x=159,lean=46,h=360,saya=[561,507,201,7,0],coat=37))]
  elif name.endswith('K'):
   kind='foot'
   src=low if crouch else air if jump else idle
   pre=alt(src,h=293 if crouch else 434,x=-36 if jump else -114,lean=18,hip=61,lead=[89,205 if crouch else 326,-70,79,43],hand=[-82,487,257,7,-35,0],saya=[86,557,132,-5,0],plume=10)
   ay=(135+6*p if crouch else 275-37*p if jump else [360,610,824][p])
   ax=([446,594,722][p] if crouch else [448,581,688][p] if jump else [445,624,703][p])
   bend=(21 if jump else -29 if crouch else [-8,-28,-46][p])
   cut=alt(src,h=226 if crouch else 478 if jump else 444+p*13,x=([11,125,228] if crouch else [57,164,287] if jump else [22,146,280])[p],lean=bend,hip=76,yaw=42,nod=12 if jump else -8,
     lead=[ax,ay,-48,87,37 if jump else 3 if crouch else 25-p*17],back=[-211+76*p,179,62,52,47] if jump else [-177,79,59,32,12] if crouch else [-27+63*p,60,76,33,0],
     hand=[-163,294,248,-3,-110,0] if crouch else [-204,478,243,-10,-102,0] if not jump else [-134,591,249,31,-121,0],
     saya=[32+82*p,395 if crouch else 619,136,3,0],coat=44 if crouch else 11,plume=-17 if jump else 19)
   stop=alt(cut,lean=bend+4,h=cut['h']-15,lead=cut['lead']+v(-10,-15,6,0,4),plume=cut['plume']+8)
   extra=[(z+max(2,row['recover']*.4),alt(pre,lean=bend*.44,plume=2))]
  elif name in ('LP','CLP','CMP','CHP'):
   src=low if crouch else idle;kind='pommel'
   y=375 if crouch else 655
   pre=alt(src,lean=4,yaw=29,hand=[25,y-39,290,-8,-98,0],saya=[117,y+7,99,0,0])
   cut=alt(src,x=68+85*p,lean=29+2*p,yaw=-14,hip=63,nod=3,hand=[418+105*p,y,172,-4,-167,0],saya=[39,y-39,118,6,0],lead=[271+69*p,60,-58,84,0],back=[-173+48*p,74,82,54,9],plume=-11,coat=33)
   stop=alt(cut,h=cut['h']-10,lean=cut['lean']+2,hand=cut['hand']+v(-12,-9,2,2,2,0))
   extra=[(z+row['recover']*.56,alt(pre,lean=16,hand=[119,y-51,310,-8,-85,0]))]
  elif jump:
   src=air
   pre=alt(air,lean=-4,yaw=63,hand=[-110,842,224,68,-68,0],saya=[78,634,156,-1,0],coat=25,plume=23)
   cut=alt(air,x=46,lean=37,yaw=-11,hand=[345,433,238,-42,-61+18*p,1],saya=[81,586,116,6,0],coat=57,plume=-24,nod=29)
   stop=alt(cut,h=461,lean=42,hand=[325,339,216,-61,-33+p*10,0],lead=[69,202,-110,78,43],plume=-31)
  elif name=='HP':
   pre=alt(idle,h=439,x=-72,lean=-12,yaw=51,hand=[-165,908,189,118,-5,0],saya=[54,579,113,3,0],plume=17)
   cut=alt(slash,h=367,lean=36,yaw=-11,hand=[468,551,177,-8,0,0],saya=[34,509,142,4,0],open=0)
   stop=alt(settle,hand=[404,362,203,-18,0,0],plume=-33)
   extra=[(z+5,alt(stop,h=303,plume=-19)),(z+14,alt(low,h=346,hand=[185,388,239,-10,-10,0]))]
  else:
   pre=alt(idle,h=427,yaw=82,hand=[-141,589,232,3,-114,38],plume=8)
   cut=alt(slash,h=426,x=36,lean=23,hand=[364,629,216,1,-33,57],lead=[274,60,-69,78,0],open=0)
   stop=alt(cut,h=394,yaw=-37,hand=[351,583,171,-5,20,52],plume=-23,coat=27)
  # Different anticipation, plant, cutting and recoil timings. Hold the silhouette on contact.
  prep=max(1,a-(4 if name in ['HP','JHP','HK','BH'] else 3 if a>6 else 2))
  key=[(0,src),(prep,pre)]
  if name=='HP':key=[(0,src),(7,alt(pre,h=493,yaw=32,hand=[-139,882,218,91,-13,0])),(12,pre),(14,alt(pre,lean=7,x=0,hand=[87,901,224,79,-6,0])),(15,alt(cut,h=417,lean=29,hand=[369,741,211,36,0,0]))]
  if name=='MP' or name[0]=='B':key.append((a-1,alt(cut,hand=cut['hand']+v(-124,42,57,3,-55,0),yaw=3,lean=cut['lean']-11)))
  if name[0]=='D':
   pre2=alt(pre,hand=[130,306,262,-11,-60,155]);key.append((a-1,pre2));cut=alt(cut,hand=cut['hand']+v(0,0,0,0,0,152))
  put(name,key+[(a,cut)]+add+[(z,stop)]+extra+[(n,src)],False,(a,z,kind),row['title'])
def poses():
 allmeshes();states();attacks()
if __name__=='__main__':
 poses()
 print(len(clips),sum(map(len,clips.values())))
 q=Viewer(packed())
 sample=['Idle','WalkF','Jump','HitHeavy','LP','MP','HP','LK','MK','HK','CHP','CHK','JHP','JHK','Throw','FH','DH','BH','Win','Lose']
 sheet([q.draw(clips[k][hits[k][0] if k in hits else len(clips[k])//2],window=(164,529,1840,1250),width=405,edge=2.45) for k in sample],4,'keys.png')

