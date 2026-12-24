from Yue import *
import Yue as src
from scipy.interpolate import PchipInterpolator
data={e["id"][4:]:e for e in json.loads(Path("strikes.json").read_text(encoding="utf-8-sig")) if e["id"].startswith('Yue_')}
clips={};events={};poses={}
def mix(b,c,x):return {k:b[k]*(1-x)+c[k]*x for k in b}
def trace(qs,start,active,which,power,name):
 # Sample only the outgoing arc, from three previous tip positions up to contact.
 for f in range(max(1,start-2),start+active+2):
  if f>=len(qs):break
  q=qs[f];tip=q[which][:3,3];prev=qs[max(0,min(f,start)-3)][which][:3,3]
  delta=(tip-prev)[:2];u=unit(delta)
  if name.startswith('Q') or name=='Follow':u=V(1,0)
  if name.startswith('D'):u=unit(V(.39,.96))
  if name.startswith('B'):u=V(1,-.01)
  if np.linalg.norm(u)<.5:u=V(1,0)
  v=V(-u[1],u[0])
  mult=max(.05,1-abs(f-start)/(active+1)) if f>=start else [.25,.6][f-start+2]
  length=(min(32,np.linalg.norm(delta))*.42+12+power*5.2)*mult
  if name in ("MP","HP","JHP","JMP","JLP"):length*=.78
  width=5.3+power*.77
  for i in range(6):
   side=-1 if i>=3 else 1
   j=i%3
   lead=(-1.2-3.2*j)*mult
   loc=tip[:2]+u*lead+v*side*(width+j*1.68)*(.52+.48*mult)
   if loc[1]<2.2 or (side<0 and loc[1]<10 and name.startswith(('B','C'))):continue
   mat=np.eye(3);mat[:2,0]=u*length*(1-.23*j);mat[:2,1]=v*side*(6+2*power)*mult;mat[2,2]=side
   edge=loc[1]+min(0,-mat[1,0])+min(0,mat[1,1]*1.04)
   if edge<.14:
    if side<0 or loc[1]<.8:continue
    mat[:,0]*=(loc[1]-.44)/max(.01,-mat[1,0])
   q['Wake'+str(i)]=tr(V(*loc,tip[2]+10-j*.3),mat)
def untwist(qs):
 # Transport the plane of each bend before smoothing axial roll. Keep endpoints,
 # joint centres, foot contacts and piston travel exact.
 for side in 'RL':
  for stem in ('Shoulder','Barrel','Thigh','Shin'):
   key=stem+side
   a=np.stack([q[key][:3,:3] for q in qs])
   axes=a/np.linalg.norm(a,axis=1,keepdims=True)
   x=axes[0,:,0];angles=[]
   for j,r in enumerate(axes):
    if j:
     b=axes[j-1,:,1];n=r[:,1];v=np.cross(b,n)
     x=x+np.cross(v,x)+np.cross(v,np.cross(v,x))/max(1e-5,1+b@n)
     x=unit(x-n*(x@n))
    angles.append(atan2(r[:,2]@x,r[:,0]@x))
   angle=np.unwrap(angles)
   D=np.diff(np.eye(len(qs)),axis=0);D2=np.diff(D,axis=0)
   mask=np.ones(len(qs));mask[[0,-1]]=1e7
   smooth=np.linalg.solve(np.diag(mask)+1.47*D.T@D+1.82*D2.T@D2,mask*angle)
   for f,(q,theta) in enumerate(zip(qs,smooth-angle)):
    if f in (0,len(qs)-1):continue
    spin=yaw(-np.degrees(theta))
    q[key][:3,:3]=q[key][:3,:3]@spin
    if stem=='Barrel':
     for end in ('Ram','Fist','FistTip'):q[end+side][:3,:3]=q[key][:3,:3].copy()
def clip(name,keys,wind=None):
 keys=sorted(dict(keys).items())
 t=np.arange(keys[-1][0]+1);ds=[dict()for f in t]
 for key in idle:
  vals=PchipInterpolator([f for f,d in keys],[d[key]for f,d in keys])(t)
  for i,v in enumerate(vals):ds[i][key]=v
 qs=[solve(d,i) for i,d in enumerate(ds)]
 untwist(qs)
 if wind:
  events[name]=wind
  trace(qs,*wind,name)
 clips[name]=qs;poses[name]=ds
 return qs
neutral=P(hip=(0,53),tor=11,turn=14,look=25,bend=1,nod=-5,r=(-24,51,-8),l=(24,52,5),a=(-12,6,4,0),b=(14,6,29,0),z=3)
guard=P(hip=(-5,43),bend=16,tor=46,nod=8,r=(21,74,-12),l=(26,88,7),er=(-1,-1,-.33),twist=-33,mouth=.44)
low=P(hip=(-5,24),bend=22,tor=33,turn=51,r=(12,43,-19),l=(32,59,9),nod=6,a=(-23,7,30,7),b=(22,6,75,0),z=12)
lowguard=P(low,r=(24,55,-14),l=(29,67,7),mouth=.4,bend=17,er=(-1,-1,-.2))
load=P(hip=(-10,38),tor=62,bend=24,nod=10,r=(-21,51,-15),l=(32,67,6),look=55,roll=-5,twist=-36,strap=32)
brace=P(hip=(-1,31),tor=69,bend=38,r=(-22,43,-16),l=(42,56,4),a=(-31,11,67,26),b=(20,6,75,0),er=(-1,-1,.1),nod=14,strap=-9,tie=-15)
drive=P(hip=(12,36),turn=16,tor=-49,bend=35,nod=10,look=60,r=(77,61,-5),l=(2,51,19),a=(-27,12,71,31),b=(29,6,80,0),roll=1,er=(-.5,-.65,-1),tie=-20,strap=37,twist=-34)
jump=P(hip=(0,51),tor=52,bend=19,r=(1,68,-23),l=(32,91,2),a=(-25,26,48,56),b=(31,37,72,40),tie=-19,strap=37)
drop=P(jump,hip=(2,49),tor=29,bend=13,r=(12,78,-19),l=(40,82,6),a=(-21,15,21,20),b=(27,19,73,15),tie=-32,strap=32)
down=P(hip=(-6,11),tor=68,turn=72,bend=-93,nod=-91,look=47,r=(-15,11,-23),l=(-47,11,20),er=(0,1,-1),el=(0,1,1),kneelift=.52,a=(37,6,53,2),b=(40,6,88,0),eyes=.08,mouth=.25,strap=-80,tie=-84)
def base():
 ready=P(neutral,r=(5,68,-17),l=(17,69,-9),look=21,nod=13,eyes=.13)
 clip("Intro",[(0,neutral),(13,P(neutral,hip=(-4,50),r=(-39,65,-17),l=(41,63,12),nod=8)),(21,ready),(26,P(ready,r=(-1,70,-20),l=(23,69,-8))),(31,ready),(43,P(ready,eyes=1,look=55,nod=-4,mouth=1.22)),(55,P(load,b=(19,12,62,16))),(61,P(hip=(-4,40),bend=21,tor=41,l=(33,72,8))),(76,idle)])
 clip("Idle",[(0,idle),(15,P(hip=(.4,43),tor=31,bend=16,nod=6,r=(11,66,-20),l=(35,80,9),strap=7)),(32,P(hip=(-4,47),tor=23,bend=11,r=(5,66,-21),l=(28,85,9),nod=2)),(46,P(hip=(-4,44),tor=31,nod=7,l=(33,82,11))),(48,P(hip=(-4,44),tor=31,nod=7,l=(33,82,11),eyes=.08)),(51,P(hip=(-4,44),tor=31,nod=6,l=(33,82,11))),(64,idle)])
 for k,q in [('Crouch',low),('Guard',guard),('GuardLow',lowguard)]:
  clip(k,[(0,q),(13,P(q,hip=q['hip']-V(0,1.7),nod=8,r=q['r']+Y*1.27)),(32,q)])
 for key,speed in [('WalkF',2.4),('WalkB',-1.7)]:
  keys=[]
  for f in range(25):
   a=f*pi/12;sign=1 if speed>0 else -1
   # half-cycle support travels exactly opposite to the root
   def foot(front):
    offset=0 if front==(speed>0) else 12
    j=(f+offset)%24
    x=(22 if front else -22)+speed*(6-j if j<=12 else -6+12*(.5-.5*cos((j-12)*pi/12)))
    lift=0 if j<=12 else sin((j-12)*pi/12)
    return (x,6+6*lift,74 if front else 34,13*lift)
   keys.append((f,P(hip=(-2+sign*3*cos(a),42+2*cos(2*a)),a=foot(False),b=foot(True),tor=31+8*sin(a),r=(9+3*sin(a),65+2*sin(a-.4),-19),l=(32-3*sin(a),82-2*cos(a),11),nod=4+2*sin(2*a),strap=7*cos(a))))
  clip(key,keys)
 clip('CrouchIn',[(0,idle),(3,P(hip=(-3,32),bend=22,r=(11,53,-22),l=(32,73,10))),(6,low)])
 clip('JumpStart',[(0,idle),(3,P(hip=(0,36),bend=26,r=(-5,51,-19),l=(32,66,11))),(6,P(hip=(1,51),bend=8,b=(19,8,71,10),a=(-18,10,46,18)))])
 clip('DashF',[(0,idle),(2,load),(4,brace),(7,P(brace,hip=(3,38),b=(31,17,70,20),a=(-37,14,67,42),l=(34,63,7))),(9,P(hip=(8,36),bend=30,b=(37,6,75,0),a=(-21,18,40,55),r=(-11,53,-17),l=(39,68,7))),(11,P(hip=(4,41),a=(-13,11,40,17),b=(29,6,75,0))),(13,idle)])
 clip('DashB',[(0,idle),(2,P(hip=(2,38),tor=51)),(6,P(hip=(-8,48),bend=-12,tor=58,a=(-31,16,29,10),b=(30,16,79,43),r=(-1,79,-18),l=(32,67,5))),(10,P(hip=(-6,41),bend=4,a=(-32,6,23,0),b=(17,14,74,16),r=(7,74,-14))),(15,idle)])
 clip('Jump',[(0,idle),(3,P(hip=(0,52),a=(-16,14,47,57),b=(21,20,76,42),bend=6)),(12,jump),(23,P(jump,tor=43,bend=22,strap=53,tie=-2)),(36,drop),(46,P(drop,a=(-24,9,38,17),b=(22,6,76,0)))])
 clip('Land',[(0,P(hip=(-3,40),bend=19)),(3,P(low,hip=(1,30),r=(6,43,-19))),(7,P(hip=(-2,41),bend=21)),(12,idle)])
 recoil=P(hip=(-7,44),tor=5,bend=-11,look=25,nod=-22,r=(-4,63,-16),l=(26,72,12),eyes=.12,mouth=.25)
 heavy=P(hip=(-10,41),bend=-30,tor=21,look=34,nod=-44,r=(-27,57,-20),l=(16,71,14),b=(22,12,71,-28),eyes=.07,mouth=.24,strap=31)
 clip('HitLight',[(0,idle),(2,recoil),(5,P(recoil,eyes=.54,nod=-14)),(10,P(hip=(-4,42),bend=18,nod=15)),(14,idle)])
 clip('HitHeavy',[(0,idle),(3,heavy),(6,P(heavy,tor=11,nod=-31)),(12,recoil),(18,P(hip=(-8,34),bend=29,r=(-9,54,-16),l=(26,52,4),mouth=.56)),(24,idle)])
 clip('Caught',[(0,guard),(5,P(hip=(4,39),bend=28,nod=17,mouth=.27,r=(18,57,-22),l=(33,59,14))),(10,guard)])
 clip('Tech',[(0,guard),(3,P(recoil,tor=26,l=(31,72,9))),(8,P(hip=(-8,37),r=(12,63,-21),l=(29,72,12))),(13,idle)])
 fly=P(heavy,hip=(-3,39),bend=-63,nod=-67,a=(14,12,45,32),b=(35,25,80,-7),r=(-36,50,-13),l=(-2,64,20))
 land=P(down,hip=(-6,14),b=(40,16,71,18),r=(-15,17,-21),nod=-81)
 clip('Fallen',[(0,recoil),(4,heavy),(9,fly),(15,down),(18,land),(22,down),(34,down)])
 clip('Rise',[(0,down),(3,P(land,bend=-45,nod=1,eyes=.68,r=(-17,11,-18),l=(17,22,13),b=(36,8,79,0))),(6,P(low,r=(-6,14,-20),bend=33,nod=27)),(9,P(load,tor=35)),(12,idle)])
 clip('Lose',[(0,heavy),(5,fly),(12,down),(15,land),(21,down),(46,P(down,r=(-18,14,-22),nod=-86)),(65,down),(128,down)])
 win=P(neutral,hip=(-3,51),turn=8,tor=4,bend=-4,r=(-23,119,-9),l=(27,55,10),nod=-9,look=17,er=(-1,-.5,-.6),twist=-43,mouth=1.19)
 clip('Win',[(0,idle),(12,load),(25,ready),(33,P(ready,look=8,eyes=1)),(39,P(ready,hip=(-4,47),r=(-13,61,-24),tor=20,bend=13)),(46,win),(55,P(win,r=(-22,112,-11),tor=-6,nod=3)),(68,P(win,eyes=.18,nod=-13)),(83,P(win,eyes=.85)),(106,P(win,r=(-28,116,-9),mouth=1.01,nod=-7)),(128,win)])
 for k in ('WalkF','WalkB','Idle','Crouch','Guard','GuardLow'):clips[k][-1]=dict(clips[k][0])


def attacks():
 for name,row in data.items():
  n=row['start'];active=row['active'];end=n+active+row['recover'];w=n+active-1
  power=2 if name in ('Throw','Follow') else 'LMH'.index(name[-2] if name[-1] in 'PK' else name[-1])
  start=finish=idle;prep=load;hit=drive;tip='FistTipR';pre=.59*n;extra=[];follow=None
  if name=='LP':
   tip='FistTipL';prep=P(hip=(-3,43),tor=23,l=(28,77,14),nod=7)
   hit=P(hip=(2,44),turn=54,tor=59,bend=17,l=(52,76,3),r=(13,68,-16),nod=8)
  if name=='MP':
   prep=P(load,hip=(-5,41),r=(-8,56,-18),tor=44,bend=19)
   hit=P(hip=(10,40),turn=15,tor=-54,bend=30,r=(66,70,-9),l=(3,58,19),a=(-24,9,62,15),nod=6,twist=-26)
  if name=='HP':
   prep=P(load,hip=(-9,44),tor=63,bend=10,r=(-29,82,-19),l=(33,68,5),nod=-6)
   extra=[(n-3,P(hip=(0,46),r=(6,109,-22),l=(29,67,14),tor=17,bend=16,nod=7,twist=-58))]
   hit=P(drive,r=(76,67,-8),hip=(16,36),tor=-66,bend=38,twist=-41,roll=-11)
   follow=P(hit,hip=(12,32),r=(62,42,-4),tor=-65,nod=28,bend=43)
  if name in ('LK','MK','HK'):
   tip='ToeL'
   prep=P(hip=(-8,45),b=(17,28,63,42),tor=34,bend=-4,r=(9,71,-20),l=(20,75,16))
   if name=='LK':hit=P(hip=(1,42),bend=-7,tor=27,b=(48,39,82,6),r=(14,72,-15),l=(19,82,15))
   if name=='MK':
    prep=P(prep,b=(13,40,72,66),turn=61,bend=-10)
    hit=P(hip=(10,43),bend=-21,turn=64,tor=34,a=(-8,6,49,0),b=(65,62,85,11),r=(11,70,-22),l=(0,72,15),nod=-4)
   if name=='HK':
    prep=P(prep,hip=(-1,47),turn=69,tor=47,b=(38,83,82,-3),a=(-10,6,24,0),bend=-18,r=(-20,76,-26),l=(13,81,17))
    extra=[(7,P(prep,hip=(-6,44),b=(9,32,73,29),bend=3)),(17,P(prep,hip=(5,51),b=(30,106,88,-43),bend=-26,r=(-34,78,-16),l=(2,87,15),nod=-15))]
    hit=P(hip=(12,44),turn=64,tor=46,bend=-11,a=(-6,6,43,0),b=(63,80,87,-6),r=(-13,64,-22),l=(17,77,14),nod=7)
    follow=P(hit,hip=(14,33),b=(62,19,87,11),bend=10,nod=21,l=(27,61,17))
  if name.startswith('C'):
   start=finish=low
   if name.endswith('P'):
    tip='FistTipL'
    prep=P(low,hip=(-9,22),tor=22,r=(10,47,-19),l=(22,44,16),nod=12)
    hit=P(low,hip=(1+power*4,24),tor=57,bend=25+power*4,l=(51+power*8,44+power*2,3),r=(7,45,-17),nod=12)
   else:
    tip='ToeL'
    prep=P(low,hip=(-11,22),r=(-15,18,-19),l=(28,55,14),b=(7,8,74,9))
    hit=P(low,hip=(3+power*5,18),bend=-16-power*9,turn=63,tor=27,a=(-15,7,29,7),b=(39+14*power,10,84,-6),r=(-21-power*6,16,-14),l=(14,50,13),nod=-7)
  if name.startswith('J'):
   start=jump;finish=drop
   if name.endswith('P'):
    prep=P(jump,r=(-24,97,-15),l=(26,76,12),tor=47,bend=1,nod=13)
    hit=P(jump,hip=(5+7.6*power,47),tor=-39-6*power,bend=51+3*power,nod=33,r=(56+12*power,43-3*power,-5),l=(10,59,21),a=(-26,31,26,63),b=(14,25,68,42),strap=33)
   else:
    tip='ToeL';prep=P(jump,b=(15,45,62,66),bend=-16,r=(7,82,-18),l=(15,78,21))
    hit=P(jump,hip=(6+4*power,48),tor=37,turn=64,bend=-23,nod=12,b=(48+power*11,17,84,29),a=(-18,39,15,73),r=(-28,74,-24),l=(15,70,16),strap=11)
  if name.startswith('Q'):
   prep=P(brace,hip=(-3,32-power*2.7),bend=31+power*6,r=(-20,42-power*3,-17),l=(41,65-power,2))
   extra=[(n//4,P(load,hip=(-10,35),tor=64,bend=29,nod=7,l=(38,69,3))),(n-3,P(prep,hip=(3,32),r=(-12,43,-17),l=(39,61,6),b=(27,12,78,21)))]
   pre=max(n//4+1,n-5)
   hit=P(drive,r=(68+power*5,61,-6),hip=(9+3*power,36),a=(-26,12,69,30))
   follow=P(hit,hip=(13,34),bend=39,nod=16,r=(67+power*4,59,-6))
  if name=='Follow':
   start=drive;prep=P(drive,hip=(7,33),r=(60,58,-6),ram=0,tor=-28,nod=16)
   hit=P(drive,hip=(19,40),r=(80,65,-5),ram=11.5,tor=-61,bend=35,twist=-36,strap=42)
   follow=P(hit,hip=(17,39),nod=13,ram=10.7,r=(80,63,-7))
  if name.startswith('D'):
   prep=P(low,hip=(-5,26),r=(-13,28,-17),l=(30,59,9),tor=44,nod=11,bend=27)
   hit=P(hip=(8+4*power,43),turn=9,tor=-45,bend=23+power*5,nod=-12,r=(59+power*2,85+power*2,-9),l=(10,60,17),a=(-19,11,51,25),b=(23,6,72,0),twist=-39)
   follow=P(hit,hip=(12,50+power*6),bend=2,nod=-23,tor=-52,r=(39,113+power*7,-9),a=(-12,13+power*8,51,44),b=(29,13+power*10,71,42),twist=-24,tie=9,strap=21)
   extra=[(w+4,P(follow,r=(26,114+power*7,-8),hip=(11,51+power*6),bend=-5)),(w+12,P(hip=(8,38),bend=21,nod=11,r=(23,73,-18),tor=-9,l=(27,68,20)))]
  if name.startswith('B'):
   tip='ToeL'
   prep=P(low,hip=(-6,23),bend=32,nod=17,r=(-9,22,-20),l=(32,55,11))
   pre=n*.4
   hit=P(hip=(8+power*4,12),turn=61,tor=27,bend=-53,nod=-13,r=(-27,16,-19),er=(0,.75,-1),kneelift=.38,l=(6,42,13),a=(-22,8,19,-11),b=(54+power*4,9,86,-13),strap=7)
   extra=[(n-3,P(hit,hip=(4,15),a=(-22,7,20,0),b=(37,11,72,-9),bend=-37,l=(10,47,14)))]
   follow=P(hit,hip=(13+power*3,11),bend=-59,tor=22,b=(56+power*4,8,84,-10))
  if name=='Throw':
   prep=P(hip=(-3,39),bend=19,tor=28,r=(10,52,-20),l=(33,64,8))
   hit=P(hip=(6,38),bend=25,tor=11,r=(39,58,-12),l=(41,64,11),a=(-23,9,43,16))
   follow=P(hit,hip=(8,40),tor=0,r=(47,63,-12),l=(43,68,9))
   extra=[(8,P(drive,hip=(11,43),bend=18,tor=-22,r=(59,78,-9),l=(44,75,12),nod=-4)),(12,P(drive,hip=(11,39),r=(61,71,-11),l=(42,66,13)))]
  if follow is None:
   follow=P(hit,nod=hit['nod']+3,hip=hit['hip']+V(1,-1),tie=hit['tie']-8)
  recover=mix(follow,finish,.57)
  recover.update(P(recover,hip=finish['hip']+V(1,-4),nod=11))
  if name.startswith('D'):recover=P(recover,r=(13,68,-16))
  if name in ('HK','MK','LK'):recover=P(recover,b=(19,22,77,46))
  if name=='Throw':recover=P(hip=(6,40),tor=9,bend=20,r=(19,57,-18))
  if name.startswith('B'):recover=P(low,r=(-12,16,-17),l=(27,56,12),bend=10)
  if name=='Follow':recover=P(recover,ram=0)
  frames=[(0,start),(round(pre),prep),(n,hit),(w,follow),(w+round(row['recover']*.63),recover),(end,finish)]+extra
  clip(name,frames,(8 if name=='Throw' else n,active,tip,power))
def contact_sheet():
 model();mesh();init()
 from PIL import ImageDraw
 ims=[]
 for k,(n,active,tip,power) in events.items():
  q=clips[k][n];im=shot(q,348,260,22,57,128,aa=1.4)
  ImageDraw.Draw(im).text((8,8),k+'  '+str(n),fill='#352e42')
  ims.append(im)
  p=q[tip][:3,3];print(k,n,np.round(p[:2],1),'reach',data[k]['reach']/10-15)
 montage(ims,5).save(out/'Strike.png')
 montage([shot(clips[k][i],365,300,20,54,119,aa=1.5) for k,i in [('QH',0),('QH',5),('QH',14),('QH',19),('QH',21),('QH',25),('Follow',3),('Follow',5),('Follow',8),('Follow',16),('Follow',24),('Follow',32)]],4).save(out/'Ram.png')
if __name__=='__main__':
 model();mesh();base();attacks();contact_sheet()

