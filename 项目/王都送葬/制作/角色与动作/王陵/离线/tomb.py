# Shared assembly for the second procession
import numpy as np
old_table=table
def character(k,detail):
 global size,wide,kind,bones,metal,cloth,B,K,G,A,quality,role
 role=k;quality=detail
 kind=2 if k==4 else 0
 B=False;G=False;K=False;A=kind==0
 size={0:1,4:1.126,5:1.008}[k]
 wide={0:1,4:1.141,5:.969}[k];metal={0:1,4:2,5:10}[k];cloth={0:4,4:6,5:5}[k]
 bones={};random.seed(878+k);rig()
def halo(borrow=False):
 w='Chest';z=1.702;y=.184
 for s in (-1,1):
  if not borrow:
   tube([(s*.098,.131,1.392),(s*.108,.158,1.485),(s*.109,y,1.546)],[.017,.012,.009],10,w)
   for radius in [.186,.198]:
    tube([(s*radius*sin(a),y,z+radius*cos(a)) for a in [.242+j*.0877 for j in range(32)]],.0045 if radius<.19 else .0065,3,w,8)
   for j in range(1,11):
    a=j*.261
    def raypt(l):return(s*l*sin(a),y,z+l*cos(a))
    tube([raypt(.177),raypt(.193),raypt(.213 if j%3 else .247)],[.001,.01,.0008],3,w,6)
    if j%3==0:ball(raypt(.197),.007,12,w)
  else:
   tube([(s*.193*sin(a),y,z+.193*cos(a)) for a in [j*.027 for j in range(12)]],.008,15,w)
   for j in range(6):
    a=.05+j*.328
    def raypt(l):return(s*l*sin(a),y,z+l*cos(a))
    tube([raypt(.204),raypt(.249),raypt(.354 if j%2==0 else .313)],[.004,.022,.0006],15,w,7)
   for j in range(3):
    a=s*(.164+j*.039)
    tube([(a,.082,1.39),(a*1.32,.093,1.48),(a*1.97,.162,1.789-j*.095)],[.004,.031,.0009],3,w,6)
 if borrow:
  ring(0,-.215,1.327,.057,.007,15,w)
  tube([(0,-.215,1.26),(0,-.227,1.327),(0,-.215,1.398)],[.001,.015,.001],15,w)
def voidhelm():
 w='Head'
 g=form([(1.521,.082,.091),(1.583,.097,.112),(1.678,.104,.134),(1.721,.101,.116),(1.776,.084,.085),(1.804,.044,.064),(1.815,.014,.021)],10,w,48,lambda a,i,r,p:(p[0]*(1+.034*cos(12*a)),p[1]*(1+.034*cos(12*a)),p[2]))
 for j in range(-2,3):
  x=j*.032
  tube([(x,-.129+.008*abs(j),1.664),(x,-.086,1.787-.014*abs(j)),(x*.81,-.037,1.866-.018*abs(j)),(x,.054,1.773-.012*abs(j)),(x,.125-.007*abs(j),1.678)],[.004,.012,.003,.012,.004],3 if j==0 else 2,w,7)
 gr=[]
 for i,(z,x,y) in enumerate([(1.541,.027,.143),(1.558,.063,.148),(1.653,.086,.167),(1.68,.092,.157),(1.699,.051,.15)]):
  gr.append([(x*u,-y+.057*u*u,z+.019*u*u) for u in [j/12-1 for j in range(25)]])
 surface(gr,14,w,False)
 for j in [0,-1]:tube([row[j] for row in gr],.006,3,w)
 tube(gr[-1],.004,3,w);tube([(0,-.153,1.583),(0,-.171,1.668),(0,-.164,1.722)],[.0004,.006,.003],12,w)
 for s in [-1,1]:
  tube([(s*.087,-.113,1.677),(s*.113,0,1.687),(s*.069,.105,1.672)],.005,3,w)
 for i in range(3):
  g=form([(1.424+.029*i,.18-.019*i,.146-.008*i),(1.467+.029*i,.156-.02*i,.13-.009*i)],10,'Chest',32,lambda a,i,r,p:(*p[:2],p[2]-.056*abs(cos(a))**6))
  rim(g,-1,.0038,'Chest')
 # A deeply recessed dark enamel opening with radial gilded bevel and return
 w='Chest'
 ball((0,-.185,1.327),(.072,.02,.072),14,w,32)
 for r in [.069,.079]:ring(0,-.197,1.327,r,.0048,3,w)
 for j in range(18):
  a=j*tau/18
  def dot(r):return(r*sin(a),-.198+(r-.077)*.59,1.327+r*cos(a))
  tube([dot(.075),dot(.089),dot(.129 if j%3 else .161)],[.002,.007,.0006],3,w,5)
 halo()
def mantle_wings():
 # damaged bone linen, open V on back
 for s,k in [(-1,'R'),(1,'L')]:
  for m in range(3):
   gr=[];W=14;L=16
   holes=[random.random()**3 for j in range(W+1)]
   for i in range(L+1):
    t=1-i/L
    row=[]
    for j in range(W+1):
     u=j/W
     x=s*(.011+u*.128+.06*m+t*(.024+.05*m+.106*u)+.014*sin(7*t+m))
     y=.161+.019*m+.11*t+.104*sin(2.5*t)-.092*(1-t)*u+.013*sin(5*u+5*t+m)+.014*sin(u*15+t*2)
     z=1.467+.017*m-(1.154-.222*m+.075*sin(5*u))*t+(.127*holes[j]+.051*cos(8*u+m))*t**5
     if m>0:y-=.034*t*m
     row.append((x,y,z))
    gr.append(row)
   def weights(i,j):
    t=1-i/L
    return both('Chest','Tail'+k,clamp(t*2.2)) if t<.46 else both('Tail'+k,'Hem'+k,clamp((t-.465)*2.7))
   surface(gr,5,weights,False,s>0)
   surface([[(x,y-.004,z) for x,y,z in row] for row in gr],5,weights,False,s<0)
   for j in [0,W]:tube([row[j] for row in gr],.0027,3 if m==0 else 11,lambda i,j:weights(i,0),5)
   tube(gr[0],.0022,11,lambda i,j:weights(0,i),5)
 for s in [-1,1]:
  tube([(s*.156,.106,1.458),(s*.085,.196,1.396),(0,.24,1.377)],[.021,.022,.01],10,'Chest')
 sun(0,.26,1.364,.107,'Chest',1)
def coin(x,y,z,r,w):
 ball((x,y,z),(r,r*.24,r),3,w,10)
 ring(x,y-r*.164,z,r*.816,r*.074,3,w)
 ball((x,y-r*.225,z),(.32*r,.074*r,.32*r),10,w,6)
def riverhelm():
 w='Head'
 form([(1.498,.069,.076),(1.538,.089,.106),(1.634,.103,.113),(1.742,.108,.112),(1.771,.083,.09)],14,w,32)
 for i in range(5):
  tube([((.157-.012*i)*sin(a),-(.131-.008*i)*cos(a),1.466+i*.021+.016*sin(2*a-i*.71)-.051*max(cos(a),0)**3)for a in [tau*j/40 for j in range(40)]],.022,11 if i==2 else 8,'Chest' if i<3 else 'Head',8,True)
 r=form([(1.655,.303,.284),(1.671,.312,.297),(1.682,.307,.293),(1.77,.113,.108),(1.787,.071,.064),(1.826,.052,.047),(1.844,.016,.017)],[0,3,2,10,2,3],w,48,lambda a,i,r,p:(p[0],p[1],p[2]-.009*sin(a)**2-.013*sin(a*2) if i<=2 else p[2]))
 rim(r,1,.005,w);rim(r,4,.004,w)
 for j in range(0,48,2):
  tube([row[j] for row in r[2:]],[.003,.005,.005,.003,.001],3,w)
  if j in [0,2,46]:continue
  x,y,z=r[0][j];x*=.87;y*=.87
  z-=.024;span=.046+.045*cos(j*2)+.019*sin(j*4) if cos(tau*j/48)>.2 else .055
  tube([(x,y,z+.047),(x,y,z-span)],.002,3,w,5)
  for i in range(2 if span<.055 else 3):
   ball((x,y,z-i*span*.5),(.012,.009,.018),3 if i%2==0 else 10,w,7)
 ball((0,0,1.847),.019,3,w,10)

 # Forward facing crossed cords
 for s in [-1,1]:
  for j in range(2):
   path=[]
   for i in range(48):
    t=i/47
    path.append((s*mix(-.181,.181,t)+.013*j+.0025*cos(58*t),-.133-.056*sin(t*pi)-.015*j+.057*max(0,t-.62)/.38+.003*sin(58*t),.966+.52*t+.015*j))
   tube(path,.012,11,'Chest',7)
 for i in range(3):
  tube([(.209*sin(a),.17*cos(a),.967+.024*i+.022*sin(2*a+i))for a in [tau*j/54 for j in range(54)]],.016,11,'Hips',8,True)
 for j in range(5):
  x=-.217+j*.046;y=-.199+x*x*1.27;z=.895-.061*sin(j*.68)
  tube([(x,y+.029,.992),(x,y,z)],.005,8,'Hips')
  coin(x,y,z,.027,'Hips')
 coin(0,-.176,.996,.039,'Hips')
 # stole cuts diagonally across the left pauldron
 for front in [-1,1]:
  g=[]
  for i in range(13):
   t=1-i/12
   g.append([(.079+.154*u+.055*t+.013*sin(5*t),front*(.146+.08*sin(t*2.12)+.069*t-.026*u+.008*cos(16*u+t)),1.521-.449*t+.097*u*t) for u in [j/18 for j in range(19)]])
  for f in [1,-1]:surface([[(x,y+.002*f,z) for x,y,z in row] for row in g],6,'Chest',False,f>0)
  tube(g[0],.003,3,'Chest')
  for j in (0,18):tube([row[j]for row in g],.003,3,'Chest')
  sun(.185,front*.252,1.31,.082,'Chest',front)
def ferrule():
 global xf
 w='Grip';xf=M.Translation(bones[w][0]/size)@M.Rotation(pi/2,4,'X')
 form([(-.79,.012,.012),(-.748,.039,.039),(-.636,.024,.024),(.59,.024,.024),(.641,.047,.047),(.723,.029,.029)],[3,2,8,3,10],w,16)
 for j in range(14):
  z=-.71+j*.101
  form([(z,.025,.025),(z+.007,.029,.029),(z+.017,.029,.029),(z+.021,.025,.025)],3 if j%3==0 else 10,w,14)
 g=form([(.608,.045,.036),(.723,.086,.047),(.95,.149,.057),(1.046,.156,.055),(1.17,.096,.039),(1.269,.009,.011)],10,w,24)
 for j in [0,5,6,7,12,17,18,19]:
  tube([row[j]for row in g],[.002,.006,.006,.004,.003,.002],3,w)
 for s in [-1,1]:
  sun(0,s*.061,.972,.136,w,s)
  tube([(s*.051,0,.673),(s*.138,0,.741),(s*.193,0,.817),(s*.212,0,.915),(s*.196,0,1.039)],[.013,.029,.021,.012,.001],3,w,8)
  ball((s*.104,0,.746),.024,3,w)
 for j in range(3):
  z=.615+j*.022
  tube([(.06*sin(a),.057*cos(a),z+.016*sin(2*a+j))for a in [i*tau/26 for i in range(26)]],.011,11,w,7,True)
 xf=M.Identity(4)
def build(id,detail=True):
 character(id,detail);begin();chest()
 if id==5:voidhelm()
 elif id==4:riverhelm()
 else:helm()
 for s,k in [(-1,'R'),(1,'L')]:limbs(s,k)
 mantle()
 if id==5:mantle_wings()
 hipplates()
 finish('Regalia')
 for n in {0:['Greatsword','Dagger','Staff','Flask'],4:['Oar'],5:['Greatsword','Dagger','Staff','Borrowed']}[id]:
  begin()
  if n=='Oar':ferrule()
  elif n=='Borrowed':halo(True)
  else:item(n)
  obj=finish(n);obj.hide_render=n!=({0:'Greatsword',4:'Oar',5:'Staff'}[id])
 return arm

def hipplates():
 for s,k in [(-1,'R'),(1,'L')]:
  w='Lappet'+k
  for j in range(3):
   gr=[]
   for v in [0,.16,.74,1]:
    row=[]
    for u in [i/14 for i in range(15)]:
     a=.66+.849*u;z=.975-.068*j-.102*v-.027*cos((u-.5)*pi)*v+.015*u
     r=.19*wide+.014*j+.023*v
     row.append((s*(r+.009*sin(u*pi*4))*sin(a),-(.176+.017*j+.024*v)*cos(a),z))
    gr.append(row)
   # hinge from belt to skirt
   wt=both('Hips',w,.52) if j==0 else w
   surface(gr,metal,wt,False,s>0)
   surface([[(x-s*.0025,y+.002,z)for x,y,z in row]for row in gr],10,wt,False,s<0)
   for i in [0,-1]:tube(gr[i],.0036,3,wt,5)
   for u in [0,5,9,14]:tube([row[u]for row in gr],[.001,.003,.004,.002],3 if role else 12,wt,5)
   for u in (2,12):ball(gr[-2][u],.005,3,wt,7)
  # shaped couter cap on the lateral face of the elbow
  q=wide*s;w='Fore'+k
  for x in [.076,.087]:
   tube([((.296*q+x*s),-.016+.052*cos(a),1.129+.061*sin(a))for a in [i*tau/24 for i in range(24)]],.0034,3 if x>.08 else 10,w,5,True)
  ball((.297*q+.099*s,-.016,1.13),(.011,.017,.017),3,w)
  for j in range(3):
   y=.045-.022*j
   tube([(.296*q+s*.028,y,1.191),(.296*q+s*.061,y+.025,1.142),(.296*q+s*.047,y+.01,1.085)],[.002,.004,.002],12 if not role else 3,w,6)
 if role==4:
  for s in [-1,1]:
   ball((s*.178,-.126,.996),.024,3,'Hips',10)
   for i in range(2):
    tube([(s*(.183+.056*sin(a)),.114*cos(a),.966-(.282+.027*i)*sin(a))for a in [j*pi/22 for j in range(23)]],.011,11,'Hips',7)
 if role in [4,5]:
  for v in [0,1]:
   w='Hips'
   for s,k in [(-1,'R'),(1,'L')]:
    g=[]
    for j in range(11):
     k1=1-j/10
     g.append([(s*(.002+u*.062),-.193-.126*k1+.009*sin(8*u+k1)-.006*v,.948-k1*(.513-.034*v)-.057*(1-u)*k1)for u in [a/8 for a in range(9)]])
    def wt(i,j):return both('Hips','Lappet'+k,clamp(1.35*(1-i/10)))
    if v==0:
     for f in [1,-1]:surface([[(x,y+.002*f,z)for x,y,z in row]for row in g],6 if role==4 else 10,wt,False,f>0)
     tube([row[-1] for row in g],.003,3,lambda i,j:wt(i,0))
    tube(g[0],.0028,3,'Lappet'+k)

def table():
 global actions,loops,base
 old_table()
 idle0=base
 def P(z=.887,lean=9,yaw=-8,bank=0,right=(-.311,-.26,.92),prop=(-22,36),left=(.277,-.219,.886),x=0,y=0):
  return (z,lean,yaw,bank,*right,*prop,*left,x,y)
 def clip(n,d,keys,loop=False):
  actions[n]=(d,keys)
  if loop:loops[n]=0
 def cyclic(n,d,p):clip(n,d,[(0,p),(1,p)],True)
 def phase_keys(n,d,keys):
  clip(n,d,[(t/d,p)for t,p in keys])
 if role==0:
  # A single low transverse arc, short stop and high return
  coil=P(.789,19,-58,-6,(-.596,.019,1.161),(-110,18),(.061,-.388,1.266),-.085,.051)
  inroad=P(.746,29,-69,-14,(-.661,.017,.951),(-134,-5),(.108,-.461,1.224),-.098,.016)
  contact=P(.774,25,15,8,(-.091,-.796,1.031),(-4,1),(.441,-.094,1.081),.039,-.092)
  trail=P(.73,25,74,9,(.397,-.449,.947),(110,7),(.507,.052,1.12),.109,-.065)
  phase_keys('Reap',.93,[(0,base),(.157,coil),(.303,inroad),(.41,contact),(.536,trail),(.629,P(.77,22,71,11,(.472,-.328,1.077),(139,18),(.461,.093,.977),.108,-.029)),(.749,P(.831,17,47,7,(.161,-.403,1.263),(67,31),(.313,-.183,.957),.056,-.02)),(.93,base)])
  pref=P(.809,19,-36,-9,(-.372,-.178,1.169),(-6,13),(.123,-.434,1.203),-.041,.018)
  k1=P(.799,23,21,8,(-.103,-.776,1.263),(5,3),(.388,-.1,1.196),.063,-.095)
  p2=P(.795,27,-27,-7,(-.333,-.237,.838),(-11,8),(.157,-.446,1.174),-.039,-.021)
  k2=P(.741,31,18,1,(-.174,-.829,.93),(2,7),(.39,-.129,.929),.01,-.122)
  p3=P(.747,19,-41,-9,(-.469,-.119,1.033),(-22,19),(.109,-.446,1.293),-.077,-.042)
  k3=P(.718,37,34,13,(-.041,-.914,1.028),(1,21),(.318,.133,1.097),.074,-.156)
  phase_keys('Stitch',.81,[(0,base),(.096,pref),(.175,k1),(.262,p2),(.342,k2),(.428,p3),(.509,k3),(.557,k3),(.673,P(.782,23,14,7,(-.19,-.443,1.03),(18,32),(.338,-.18,1.07),.04,-.056)),(.81,base)])
  coil=P(.782,30,-32,7,(-.098,-.409,1.089),(46,57),(-.011,-.354,1.247),-.064,.093)
  high=P(.896,-7,12,-3,(-.293,-.299,1.536),(-29,68),(.224,-.297,1.495),.006,.05)
  release=P(.821,-8,6,-11,(-.681,-.127,1.246),(-66,48),(.632,-.273,1.285),-.024,-.063)
  phase_keys('Repulse',.72,[(0,base),(.177,coil),(.264,high),(.38,release),(.445,P(.749,8,11,-14,(-.643,-.092,.972),(-78,16),(.622,-.14,1.091),-.053,-.071)),(.514,P(.796,11,17,-4,(-.611,-.17,.9),(-69,13),(.578,-.116,.957))),(.72,base)])
  return
 common=['Idle','Walk','Run','Back','StrafeR','StrafeL','Stop','TurnL','TurnR','Hurt','Break','Stumble','Death']
 if role==5:common+=['Light','Heavy','DaggerArt','StaffArt','Switch','Detonate']
 actions={n:v for n,v in actions.items() if n in common}
 loops={n:v for n,v in loops.items() if n in common}
 def rest(p):
  global base
  base=p
  for n,(d,keys) in actions.items():actions[n]=(d,[(t,p if b==idle0 else b)for t,b in keys])
 if role==4:
  onboard=P(.865,16,-12,-4,(-.213,-.445,1.125),(-51,36),(.191,-.323,.885),-.037,.036)
  rest(onboard)
  east=P(.769,18,-55,-11,(-.426,-.37,1.132),(-104,4),(.061,-.384,.903),-.078,.091)
  block=P(.806,13,-9,3,(-.156,-.573,1.154),(-86,-1),(.243,-.449,1.102),-.027,.022)
  snap=P(.76,24,18,14,(-.087,-.692,.994),(-2,-4),(.035,-.397,.955),.039,-.088)
  west=P(.776,27,59,11,(.276,-.559,1.091),(96,1),(.024,-.497,1.124),.071,-.046)
  phase_keys('Sweep',1.70,[(0,base),(.165,block),(.377,east),(.511,east),(.67,snap),(.859,west),(1.013,west),(1.70,base)])
  chin=P(.766,29,-32,-6,(-.401,-.403,1.061),(-61,55),(.11,-.224,.9),-.094,.065)
  carry=P(.893,-11,-24,-3,(-.255,-.208,1.738),(-67,125),(-.012,-.279,1.48),-.053,.06)
  tip=P(.855,-15,-10,-2,(-.128,-.311,1.813),(-5,127),(-.011,-.401,1.484),-.021,.084)
  sink=P(.739,36,19,9,(-.078,-.721,.914),(3,-23),(.054,-.397,1.073),.045,-.096)
  restlow=P(.682,44,27,13,(-.053,-.698,.639),(12,-24),(.058,-.426,.816),.071,-.101)
  phase_keys('Heavy',2.17,[(0,base),(.245,chin),(.652,carry),(.927,tip),(1.11,tip),(1.31,sink),(1.483,restlow),(1.754,restlow),(2.17,base)])
  clip('Recover',.61,[(0,restlow),(.41,chin),(1,base)])
  return
 sword=P(.89,4,-15,1,(-.336,-.256,.931),(-48,37),(.302,-.142,.916),-.023,.009)
 staff=P(.907,0,-12,3,(-.417,-.28,1.041),(-9,71),(.13,-.39,1.32),-.023,.012)
 knife=P(.78,34,-21,-8,(-.418,-.227,.719),(-47,-12),(.13,-.487,1.119),-.068,.081)
 rest(sword)
 loops['Run']=2.56
 cyclic('StaffIdle',2.21,staff);cyclic('DaggerIdle',1.42,knife)
 for n,b in [('DaggerArt',knife),('StaffArt',staff),('Detonate',staff)]:
  d,keys=actions[n];actions[n]=(d,[(t,b if q==base or t==1 else q) for t,q in keys])
 closed=P(.758,31,-31,9,(-.092,-.432,.916),(48,47),(.053,-.426,1.237),-.042,.061)
 spread=P(.905,-11,17,-6,(-.511,-.169,1.423),(-71,38),(.499,-.218,1.282),.01,.035)
 clip('Draw',1.32,[(0,knife),(.281,closed),(.431,P(.81,13,-55,-8,(-.437,.123,1.179),(-113,69),(.094,-.274,1.156))),(.663,spread),(.794,spread),(1,base)])
 brace=P(.649,29,-21,-8,(-.303,-.468,.952),(52,18),(.107,-.377,1.099),-.071,.093)
 clip('Brace',.84,[(0,base),(.21,closed),(.52,brace),(1,brace)])
 cyclic('BraceHold',1.02,brace)
 held=P(.822,-4,-31,-6,(-.422,-.146,1.406),(-59,78),(.023,-.421,1.284),-.072,.031)
 clip('Borrow',.52,[(0,brace),(.16,P(.599,38,-18,-8,(-.325,-.486,.798),(48,13),(.09,-.327,.989),-.064,.084)),(.68,spread),(1,held)])
 cyclic('Held',1.19,held)
 high=P(.899,-18,-23,-7,(-.254,-.122,1.877),(-43,134),(.021,-.406,1.495),-.051,.089)
 peak=P(.904,-17,5,7,(-.106,-.104,1.961),(-3,151),(.091,-.28,1.693),.025,.063)
 bury=P(.705,41,13,7,(-.041,-.802,.821),(3,-26),(.172,-.569,.978),.033,-.112)
 spent=P(.645,49,25,16,(.066,-.671,.501),(17,-19),(.306,-.521,.644),.08,-.074)
 phase_keys('Crash',2.15,[(0,held),(.153,closed),(.406,high),(.643,peak),(.762,peak),(.93,bury),(1.049,spent),(1.468,spent),(1.979,P(.701,39,18,11,(-.205,-.612,.639),(-16,-19),(.254,-.519,.702),.07,-.082)),(2.15,spent)])
 clip('Recover',.96,[(0,spent),(.39,P(.716,39,11,7,(-.261,-.564,.615),(-31,-16),(.167,-.409,.854),.013,.027)),(1,base)])
 for b,p in [('Staff',staff),('Dagger',knife),('Held',held)]:
  for n in ['Walk','Run']:
   d,_=actions[n];clip(b+n,d,[(0,p),(1,p)],True);loops[b+n]=loops[n]

 # Align authored contacts to actual RiverEnemies clocks
 def rephase(n,d,old,new,enter=None):
  k0=actions[n][1]
  def remap(t):
   return t/old*new if t<old else new+(t-old)/(1-old)*(1-new)
  actions[n]=(d,[(remap(t),b)for t,b in k0])
 rephase('Light',1.4,.29/.69,.58/1.4)
 rephase('DaggerArt',.92,.33/.66,.46/.92)
 rephase('StaffArt',1.26,.38/.72,.63/1.26)
 foot=P(.721,35,-41,-6,(-.475,-.056,1.062),(-86,39),(.107,-.42,1.063),-.067,.075)
 stab=P(.75,32,36,12,(-.054,-.802,1.175),(3,-3),(.513,.124,1.18),.065,-.119)
 fall=P(.762,29,56,9,(.19,-.655,.998),(42,-16),(.406,.059,1.201),.093,-.083)
 phase_keys('Follow',1.45,[(0,knife),(.235,foot),(.38,foot),(.56,stab),(.698,fall),(.91,fall),(1.45,knife)])
 shoulder=P(.808,18,-53,-11,(-.586,-.269,1.262),(-69,46),(.112,-.338,1.154),-.056,.057)
 rise=P(.875,-6,-31,-5,(-.319,-.084,1.73),(-71,108),(.073,-.266,1.492),-.069,.063)
 normal=P(.789,28,17,7,(-.125,-.702,.946),(4,-22),(.293,-.421,1.027),.073,-.091)
 phase_keys('Heavy',2.12,[(0,base),(.371,shoulder),(.77,rise),(.96,rise),(1.14,normal),(1.311,spent),(1.588,spent),(2.12,base)])
