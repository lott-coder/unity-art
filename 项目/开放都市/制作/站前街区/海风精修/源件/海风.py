# Original structural source for Yunagi, in metres. Run only on an offline art copy.
exec(compile(open('源件/district.py',encoding='utf-8-sig').read().replace("if __name__=='__main__':generate()",''),'district.py','exec'))
save_base=save
def save():pass
build()
initial=[i for i in G.keys()]
group('14_Ginkgo')
G[name]=G[name][:0]
oldC=C[:]
def basis(x=0,z=0,ang=0):
 global coordSpace
 coordSpace=(x,z,round(cos(radians(ang)),9),round(sin(radians(ang)),9))
def P(x,y,z):
 X,Z,a,b=coordSpace
 return X+x*a-z*b,y,Z+x*b+z*a
def coll(*p,**kw):pass
basis()
rng=random.seed(2717)
# UV1 end result is a surface code and sky visibility.
types={}
style=0
def tag(i):global style;style=i
def face(v,c,u=None,light=0):
 if isinstance(u,str):u=signs[u]
 if u is None:u=solid
 if style:types[(name,len(G[name]))]=style
 G[name].append((tuple(P(*p) for p in v),c,u[:len(v)],light))
def uv(u,v,w,h,pad=.0):
 return [(u+pad,1-v-h+pad),(u+pad,1-v-pad),(u+w-pad,1-v-pad),(u+w-pad,1-v-h+pad)]
def sheet(i):
 return uv(i%16/16,(i//16)/4,1/16,.25,.003) if i<32 else uv((i-32)%8/8,.5+(i-32)//8/8,1/8,1/8,.004)
def mould(x,y,z,w,h,d,r,c,n=3):
 # softly edged extrusion with constant radius
 r=min(r,w*.48,h*.48)
 v=[]
 for j in range(4):
  a=(w/2-r)*([1,-1,-1,1][j]);b=(h/2-r)*([1,1,-1,-1][j])
  for k in range(n+1):
   f=(j+k/n)*pi*.5
   v.append((x+a+r*cos(f),y+b+r*sin(f)))
 for i,(X,Y) in enumerate(v):
  A,B=v[i-1]
  face([(x,y,z),(X,Y,z),(A,B,z)],c)
  face([(A,B,z),(X,Y,z),(X,Y,z+d),(A,B,z+d)],tone(c,.85))
def arch(u,v,z,rx,ry,t,dep,c,N=24):
 for i in range(N):
  a=pi*i/N;b=pi*(i+1)/N
  def p(k,r=0,d=0):return (u+(rx-r)*cos(k),v+(ry-r)*sin(k),z+d)
  face([p(a,t),p(b,t),p(b),p(a)],c);face([p(a),p(b),p(b,0,dep),p(a,0,dep)],tone(c,1.13))
  face([p(a,t),p(a,t,dep),p(b,t,dep),p(b,t)],tone(c,.67))
def bezel(x,y,z,w,h,d,r,c):
 for s in [-1,1]:
  box(x+s*(w-r)*.5,y,z,r,h,d,c)
  box(x,y+s*(h-r)*.5,z,w-2*r,r,d,c)
def halo(x,y,z,r,c,t=.038,N=32):
 for i in range(N):
  a=tau*i/N;b=tau*(i+1)/N
  def p(k,r):return x+r*cos(k),y+r*sin(k),z
  face([p(a,r),p(a,r-t),p(b,r-t),p(b,r)],c)
def curve(p,q,r,w,c,n=10):
 for i in range(n):
  f=lambda t:tuple((1-t)**2*a+2*t*(1-t)*b+t*t*d for a,b,d in zip(p,q,r))
  rod(f(i/n),f((i+1)/n),w,c,5)
def fan(x,y,z,r,col,n=8):
 for i in range(n):
  t=tau*i/n; X=x+cos(t)*r;Z=z+sin(t)*r;Y=y+r*R(.15,1.1)
  mid=((x+X)/2,(y+Y)/2+r*.36,(z+Z)/2)
  ox=sin(t)*r*.23;oz=-cos(t)*r*.23
  for a in [-1,1]:face([(x,y,z),(mid[0]+ox*a,mid[1]-.04,mid[2]+oz*a),(X,Y,Z),mid],tone(col,R(.79,1.34)))
def leaf(x,y,z,w,h,ang,c,slope=0):
 r=w*.5*cos(ang);s=w*.5*sin(ang);u=cos(ang+pi/2)*slope;v=sin(ang+pi/2)*slope
 i=random.randrange(4);tag(8)
 face([(x-r,y,z-s),(x-r+u,y+h,z-s+v),(x+r+u,y+h,z+s+v),(x+r,y,z+s)],c,uv(i%2*.5,i//2*.5,.5,.5,.006),.105)
 tag(0)
def crown(x,y,z,r,h,col):
 # folded clumps and wavy cutout fans break the silhouette of each volume
 for j in range(8):
  a=tau*j/8+.22
  for k in range(2):
   rr=r*(.58+.16*k)
   c=tone(col,R(.94,1.25)*(.93+.09*k))
   leaf(x+cos(a)*rr,y+h*(R(-.96,-.66)+.45*k),z+sin(a)*rr,r*R(1.09,1.81),h*R(1,1.46),a+1.57+R(-.29,.29),c,(-.71 if k else .51)*r)
 tag(7)
 for j in range(8):
  t=tau*j/8
  def q(a,p,Y):return x+r*p*cos(a),y+h*Y,z+r*p*sin(a)
  p=t+tau/8
  face([q(t,.92,-.13),q(t,.61,.54),q(p,.61,.54),q(p,.92,-.13)],tone(col,.918))
  face([q(t,.61,.54),(x,y+h*.77,z),q(p,.61,.54)],tone(col,1.13))
  face([q(t,.92,-.13),q(p,.92,-.13),(x,y-h*.77,z)],tone(col,.69))
 tag(0)
def ginkgo(x,z,s,goldleaf):
 basis();group('14_Ginkgo')
 box(x,.185,z,2.12,.37,2.12,'997263');box(x,.366,z,2.215,.103,2.215,tile)
 box(x,.421,z,1.99,.019,1.99,'4c4640')
 for ang in [0,90,180,270]:
  basis(x,z,ang)
  for i in range(6):
   box(-.91+i*.364,.386,-1.025,.35,.103,.17,'e7cda5')
  box(0,.103,-1.056,2.11,.051,.063,nav)
  for j in range(7):
   u=R(-.91,.91);fan(u,.427,-.846,R(.12,.27),pick(['57884f','81a145','445f42']),6)
  leaf(0,.436,-.68,1.89,.59,0,'77a24a',-.33)
 basis()
 tag(3)
 Q=[(x,.425,z),(x+.07,1.2,z+.08),(x-.11,2.42*s+.11,z-.09),(x+.17,3.4*s,z),(x-.24,4.87*s,z-.22),(x+.07,6.37*s,z)]
 for i in range(5):rod(Q[i],Q[i+1],[.346,.24,.197,.158,.088][i],'735449',11,[.242,.198,.169,.089,.035][i])
 for i in range(6):rod((x,.87,z),(x+.61*cos(i),.44,z+.61*sin(i)),.123,'654847',7,.052)
 tag(0)
 for j in range(13):
  phi=j*2.4;l=(R(1.4,2.06) if j<6 else R(.85,1.52) if j<11 else .61)*s
  X=x+l*cos(phi);Z=z+l*sin(phi);y=(4.13+j*.19+R(-.28,.31))*s
  mid=(x+.53*l*cos(phi),y-.81*s,z+.53*l*sin(phi))
  rod(Q[2 if j<6 else 3],mid,.117,'735047',7,.069)
  rod(mid,(X,y,Z),.074,'735047',6,.023)
  rod(mid,(X-.62*sin(phi),y+.153,Z+.68*cos(phi)),.044,'795042',5,.017)
  k=j/12
  base=pick(['f2a22a','e8a332','e4842d','fabd42']) if goldleaf else pick(['528739','59a144','30865d','84ad32'])
  crown(X,y,Z,R(.94,1.39)*s,R(.79,1.11)*s,tone(base,.85+.28*k))
  for t in [-1,1]:
   crown(X-t*sin(phi)*.61,y+R(-.61,.39)*s,Z+t*cos(phi)*.61,.678*s,.653*s,tone(base,R(.7,1.17)))
for args in [(-13.6,6.6,1.04,True),(-14,-3,.88,False),(13,.45,1.17,True),(9,4,.69,False),(-11.34,25,.77,False),(-3.35,44.6,1,True),(14,45,.79,False),(-26,11,1.2,True),(29.75,8.21,1.16,False)]:ginkgo(*args)
# New foliage within all existing pots, without enlarging their blockers.
for k,x,y,z,w,h,d,a0,b0 in oldC:
 if abs(w-d)<.001 and .1<y<.65 and abs(h/w-1.58/1.8)<.01:
  group(k);r=w/1.8
  for i in range(5):
   t=i*tau/5;leaf(x+.58*r*cos(t),r*1.32,z+.58*r*sin(t),r*1.62,r*R(1.04,1.86),t+1.57,'74a553',r*.43)
  fan(x,1.55*r,z,r*1.13,'80a34a')
group('03_BlossomShortcut')
for j in range(24):
 x=(j-11.5)*.201
 fan(x,.407,5.913,.19,pick(['427c5a','508d4b','739843']))
 leaf(x,.394,5.814,.39,.224,0,'7c9f35',.03)
 for z in [5.762,6.154]:
  y=R(.514,.633)
  rod((x,.436,z),(x,y,z),.009,'45744b',4)
  flower(x,y,z,R(.059,.103))
for ang in [0,180]:
 basis(0,6,ang)
 for i in range(12):box((i-5.5)*.434,.403,-.386,.423,.095,.155,'ffdab2')
 box(0,.069,-.444,5.19,.058,.033,'654a49')
basis()

# Upper urban fabric, roof gardens and the deep reveals of each bay.
def upper(x,z,ang,w,h,id,back):
 basis(x,z,ang);n=max(2,int(w/2.34));L=w/n
 tag(2)
 for y,t,d,c in [(4.119,.25,.21,'6c5355'),(4.288,.092,.36,linen),(h-.24,.19,.26,'715361'),(h-.096,.089,.45,tile),(h+.28,.16,.18,'618989')]:
  box(0,y,-d*.5,w+.15,t,d,c)
 for j in range(int((h-4)/2.75)):
  y=5.68+j*2.78
  for i in range(n):
   u=(i+.5)*L-w/2;W=L*.77
   tag(2)
   cast=[ivory,'b57051',tile,'f0d2a1','d6ccb4','ad826b'][(id+i//3)%6]
   box(u-L*.5,y,-.164,.23,2.631,.312,cast)
   if i%3==0:
    box(u-L*.5,y-.94,-.304,.325,.314,.178,linen)
    box(u-L*.5,y+1,-.302,.311,.174,.21,linen)
   tag(4)
   bezel(u,y,-.206,W+.132,1.78,.138,.05,nav)
   for t in [-1,1]:
    box(u+t*W*.47,y,-.24,.063,1.69,.122,'91b3ac')
   box(u,y-.22,-.216,.035,1.348,.072,steel)
   box(u,y+.514,-.22,W,.046,.058,steel)
   box(u,y+.986,-.261,W+.365,.138,.47,cast)
   box(u,y+1.07,-.333,W+.428,.074,.546,steel)
   if (id+i)%3==0 and h-y>1.5:
    tag(2);arch(u,y+.96,-.308,W*.51,.34,.09,.28,linen,12)
    for k in range(3):box(u+(k-1)*.236,y+1.061,-.214,.155,.134,.169,'925454')
   if (i+j+id)%4==1:
    tag(4);bezel(u+.23,y-.55,-.69,.975,.608,.09,.055,'a2b4a9')
    halo(u+.07,y-.546,-.701,.237,steel,.033,16)
    for t in [-1,1]:
     box(u+.23+t*.36,y-.867,-.513,.069,.096,.695,nav)
    continue
   if (i+id+j)%5 in (0,3) and not back:
    tag(3)
    box(u,y-.756,-.393,W*.83,.238,.318,pick(['935646','a5674e','c36e53']))
    box(u,y-.637,-.415,W*.88,.052,.341,linen)
    for t in [-1,0,1]:leaf(u+t*W*.244,y-.648,-.443,.74,.64+R(0,.21),0,pick(['69964a','54854b','72a14c']),-.22)
   elif (i+id+j)%4==0:
    tag(4);box(u,y-.872,-.556,W+.17,.064,.735,steel)
    box(u,y-.181,-.806,W+.14,.053,.063,'96c4be')
    for t in np.linspace(-.49,.49,7):box(u+t*W,y-.548,-.805,.036,.72,.036,steel)
    tag(5)
    for k in range(2):
     U=u-W*.18+k*.57
     for p in range(6):
      def pt(q,v):
       return U+(q-3)*.08,y-.169-v*(.42+k*.11),-.809-v*(.034+.033*cos(q*2.21))
      face([pt(p,1),pt(p,0),pt(p+1,0),pt(p+1,1)],['bfd7d5','e7aba0'][k])
   if back:
    tag(4)
    for off in [-.094,.06]:
     box(u+off,y+1.136,-.491,1.55,.066,.076,steel)
    if i%3==1:
     for v in [-1,1]:
      rod((u+v*.295,2.95,-.69),(u+v*.295,h+.53,-.69),.035,nav,5)
     for q in np.arange(3.08,h+.41,.365):box(u,q,-.69,.641,.049,.061,'749aa2')
 tag(4)
 for t in [-1,1]:
  X=t*(w*.5-.114)
  box(X,(h+4.05)*.5,-.212,.251,h-4.05,.364,linen)
  rod((X,4.074,-.413),(X,h+.337,-.413),.075,steel,7)
  for y in np.arange(4.471,h,.956):box(X,y,-.396,.241,.08,.264,nav)
 tag(0);basis()
def housing(j,x,z,r,k,h):
 group('Block_'+str(j));w=r-x;l=k-z;X=(x+r)/2;Z=(z+k)/2
 if j in [0,1,2,3]:upper(X,z,0,w,h,j,j==0)
 if j in [1,2,4,5]:upper(X,k,180,w,h,j+2,j in [1,2])
 if j in [0,1,4]:upper(r,Z,90,l,h,j+1,j==0)
 if j in [1,2,5]:upper(x,Z,-90,l,h,j+3,False)
 # warm roof sheds with folded standing-seam tops
 H=h+2.435;W=w*.377;D=l*.494;A=X+.45
 tag(4)
 box(A,H,Z,W+.27,.147,D+.41,steel)
 for s in [-1,1]:
  box(A,H+.095,Z+s*D*.51,W+.18,.119,.124,'95acaa')
  box(A+s*W*.49,H+.065,Z,.093,.13,D+.24,'95acaa')
 for q in np.arange(-W*.46,W*.46,.693):box(A+q,H+.099,Z,.044,.068,D+.16,'628785')
 for ang in [0,180]:
  basis(A,Z,ang)
  for q in range(max(1,round(W/2))):
   a0=(q+.5)*W/max(1,round(W/2))-W/2
   windowWidth=min(1.69,W*.74)
   bezel(a0,h+1.41,-D/2-.071,windowWidth,1.364,.134,.087,linen)
   panel(a0,h+1.41,-D/2-.079,windowWidth-.144,1.213,'w'+str((j+q)%4),.29)
  box(0,H-.196,-D/2-.232,W+.13,.119,.439,tile)
 basis()
 for x0,z0,rot,L in [(X,z+.13,0,w),(X,k-.13,180,w),(r-.13,Z,90,l),(x+.13,Z,-90,l)]:
  basis(x0,z0,rot)
  for y in [.47,1.016]:box(0,h+y,0,L-.114,.048,.055,nav)
  for q in np.arange(-L*.5+.12,L*.5,1.61):box(q,h+.616,0,.046,.85,.061,steel)
 basis()
 for i in range(2):
  a0=X-w*.25+2*i
  rod((a0,h+2.32,Z-1.05),(a0,h+2.604,Z-1.05),.81,'779494',14,.282)
  rod((a0,h+2.604,Z-1.05),(a0,h+2.659,Z-1.05),.304,steel,12)
  rod((a0-.826,h+.3,Z-1.05),(a0-.826,h+2.284,Z-1.05),.062,steel)
 if j in [0,3,5]:
  a0=X+1.48;z0=Z+1.33
  rod((a0,H,z0),(a0,H+3.67,z0),.048,nav,6)
  for q in range(6):box(a0-.81+.31*q,H+3.01,z0,.046,.053,.813+.07*q,steel)
  box(a0,H+3,z0,1.821,.062,.064,steel)
 if j in [1,2,4]:
  for q in range(4):
   a0=X+.18*w+q*.67;z0=z+.842
   box(a0,h+.545,z0,.655,.449,.59,wood)
   leaf(a0,h+.735,z0,.977,.942,0,'72a34f',-.14)
 tag(0)
for j,row in enumerate(lots):housing(j,*row)
# Laundry, fans, line clips, gutter returns and drain brackets on the west lane
group('Block_0');basis(-20,37.5,90)
for j in range(9):
 u=(j-4)*2.32
 box(u,3.177,-.447,2.398,.11,.853,'895343')
 for s in [-1,1]:
  rod((u+s*.812,2.62,-.136),(u+s*.812,3.118,-.766),.035,steel,5)
 if j in [1,4,7]:
  rod((u,0,-.47),(u,6.32,-.47),.098,'637e77')
  for y in [.281,1.345,2.27,4.21,5.719]:rod((u,y,-.47),(u,y+.112,-.47),.125,nav)
 else:
  box(u,2.876,-.42,.731,.068,.652,steel)
  box(u,2.817,-.716,.608,.059,.142,'ffd186',light=.96)
 for a0 in range(4):front(u-.61+.38*a0,.234,-.203,.349,.282,'a7846b')
for i in range(48):
 t=i/48
 for y in [3.72,4.16]:
  rod((-11+t*22,y-.37*abs(sin(4*pi*t)),-.847),(-11+(t+1/48)*22,y-.37*abs(sin(4*pi*(t+1/48))),-.847),.018,nav,4)
basis()

# Windows use the existing transparent pass. The UV carries a probe address on each side of the glazing.
probes=[]
def pane(x,y,z,w,h):
 global name
 key=name;group('TunnelMouth')
 px,py,pz=P(x,y,z)
 # each panel remembers its own origin while sampling the store's shared horizon
 _,_,a,b=coordSpace
 normal=(b,0,-a)
 addr=len(probes)
 probes.append((px,py,pz,b,-a))
 front(x,y,z,w,h,ivory,[(2+addr*2+u,v) for u,v in [(0,0),(0,1),(1,1),(1,0)]])
 group(key)
def framing(w,idx,key):
 gap=min(3.1,w*.49);span=(w-gap)*.5;C=[nav,nav,jade,wood,'984636','893c37','285349','436883',teal,'b42846','446780',nav,'986642',steel,nav,'613e52'][idx]
 for s in [-1,1]:
  u=s*(w+gap)*.25
  tag(4)
  bezel(u,1.492,0,span-.09,1.99,.172,.042,steel)
  for off in [-1,1]:
   box(u+off*(span/2-.113),1.49,-.116,.027,1.98,.063,gold if idx%2 else tile)
  for z in [-.126,.126]:box(u,.575,z,span-.07,.049,.071,steel)
  pane(u,1.68,.015,span-.097,2.304)
  tag(3 if idx in [4,3,9,10,12] else 4)
  for t in [w*.5-.137,gap*.5+.081]:
   box(s*t,1.56,-.215,.115,3.08,.147,C)
   for y,d in [(.178,.292),(.439,.058),(2.46,.115),(2.53,.071)]:
    box(s*t,y,-.207,.178,d,.26,tile if y>.35 else nav)
  for j in range(3):box(u,.129+.118*j,-.134,span-.184,.098,.047,tone(C,.89+.12*j))
  tag(4)
  box(u,.518,-.137,span+.017,.063,.311,ivory)
  box(s*(w*.5-.152),2.389,-.363,.191,.246,.246,nav)
  rod((s*(w*.5-.152),2.39,-.319),(s*(w*.5-.152),2.818,-1.126),.037,steel)
  if key not in ['Books','Soda']:
   x=u+s*span*.137
   if idx in [4,12,2,5,6,9,3]:
    box(x,.602,.157,min(span*.73,.866),.077,.236,C)
    if idx==6:
     leaf(x,.614,.18,.82,.98,.1,'65a247')
    else:
     for j in [-1,0,1]:
      uu=x+j*.135
      rod((uu,.641,.154),(uu,.82,.154),.042,'ede2b5',7,.062);rod((uu,.816,.154),(uu,.885,.154),.041,gold,7,.024)
 tag(4)
 for y in [3.254,4.237]:box(0,y,-.369,w+.048,.091,.505,nav)
 bezel(0,3.721,-.568,w-.097,1.003,.067,.054,'d79861' if idx%2 else ivory)
 for s in [-1,1]:
  for t in [-1,1]:rod((s*(w*.5-.158),3.723+t*.432,-.597),(s*(w*.5-.158),3.723+t*.432,-.621),.026,gold,8)
 # segmented awning roll and underside
 for yy in [2.65,3.111]:
  z=-1.178 if yy==2.65 else -.276
  rod((-w/2,yy,z),(w/2,yy,z),.042,steel,8)
 for u in np.linspace(-w*.482,w*.482,5):
  rod((u,2.647,-1.17),(u,3.084,-.221),.028,steel,5)
 n=13 if w<6 else 17
 for j in range(n):
  l=-w*.5+j*w/n;r=l+w/n
  c=[red,nav,tile,teal,red,nav,jade,steel,teal,red,nav,jade,'b96d4a',nav,red,red][idx] if j%2==0 or idx in [8,9,3,11] else ivory
  tag(5)
  for k in range(5):
   def p(i,v):return l+(r-l)*i/5,2.723-.275*v-.085*sin(pi*i/5)*v,-1.253-.031*sin(pi*i/5)*v
   face([p(k,1),p(k,0),p(k+1,0),p(k+1,1)],c)
  tag(0)
  if j%3==1:box((l+r)*.5,2.728,-1.18,.174,.081,.072,'ffd183',light=.917)
 tag(0)
for key,x,z,angle,w,d,idx in rooms:
 group('Store_'+str(idx)+'_'+str(x)+'_'+str(z));basis(x,z,angle);framing(w-.055,idx,key)
for key,x,z,angle,w,h in [('Cafe',-23.5,9,180,9,3.25),('Hotel',23,4,180,10,3.25),('Ramen',8.47,32.8,0,5.58,3.25),('Clock',-11,4,-90,5.78,2.91)]:
 group('Inside_'+key);basis(x,z,angle);pane(0,(h+.65)*.5,0,w-.06,h-.65)
 for x0 in np.arange(-w/2,w/2,.725):box(x0,h-.192,-.094,.038,.381,.166,'c69961')
basis(-13,38.85,-90);group('Inside_Books')
for s in [-1,1]:pane(s*1.587,1.56,.011,1.008,2.081)
basis()
assert len(probes)==40
json.dump(probes,open('核验/窗位.json','w'))
print('raw groups',len(G),[k for k in G if k not in initial],flush=True)

# Individual casework, stock and equipment
def openbook(x,y,z,size=.243):
 for t in [-1,1]:
  for i in range(6):
   q=i/6;u=x+t*q*size
   def p(q,s):return (x+t*q*size,y+.028+.045*sin(q*pi*.96),z+size*.683*s)
   pts=[p(q,-1),p(q+1/6,-1),p(q+1/6,1),p(q,1)]
   face(pts,'fff6dc')
   face([(a,b-.023,c) for a,b,c in pts],wood)
   if i in [1,2,3,4]:
    for j in range(5):
     zz=z+(j-2)*size*.178
     face([(a,b+.002,zz+v) for (a,b,_),v in zip(pts,[0,0,.006,.006])],'756266')
def syrup(x,y,z,r,j):
 tag(4)
 for lo,hi,r1,r2,c in [(0,.1,.86,1,steel),(.1,2.63,1,1,['ec9138','d55343','76a34b','438eb1'][j%4]),(2.63,2.99,.99,.526,'9accbe'),(2.98,3.46,.49,.49,'c0f1d1'),(3.46,3.74,.556,.556,gold)]:
  rod((x,y+lo*r,z),(x,y+hi*r,z),r1*r,c,10,r*r2)
 tag(6)
 front(x,y+1.413*r,z-r*1.021,1.366*r,1.775*r,'ffffff',sheet(32+j%8))
 tag(0)
def study(t,x,z):
 for j in range(3):
  u=z+j*1.506
  tag(3)
  for k in range(6):
   y=.153+k*.415
   box(x-t*.329,y,u,.061,.071,1.426,'8e5839')
   tag(4);box(x-t*.362,y+.029,u,.012,.009,1.398,'ecb676');tag(3)
   if k==5:continue
   for l in range(11):
    zz=u-.58+l*.115
    tag(6)
    V=.286+.047*sin((j*3+k+l//4)*3.45)+.012*cos(l)
    code=(j*2+k*3+l//5+(t+1)*2)%8*4+l%4
    sideart(x-t*.325,y+.047+V/2,zz,.108,V,sheet(code),-t,.02)
   tag(4)
   for q in [-1,1]:box(x-t*.366,y,u+.58*q,.014,.042,.079,gold)
  for k in [0,1]:
   box(x-t*.277,1.169,u+(k-.5)*1.41,.128,2.377,.085,'6c493c')
  tag(0)
 # front reading niche oriented to the open shopping street
 if t==1:
  tag(3);box(x+.07,.989,1.017,.549,.105,.343,wood)
  tag(0);openbook(x+.081,1.054,.935,.169)
  rod((x+.17,1.248,1.796),(x+.17,1.723,1.796),.022,gold)
  rod((x+.17,1.699,1.796),(x-.02,1.776,1.776),.022,gold)
  rod((x-.014,1.587,1.776),(x-.02,1.782,1.776),.162,jade,13,.056)
  rod((x-.014,1.582,1.776),(x-.014,1.603,1.776),.143,hot,12,light=.96)
 for j in range(3):
  U=t*(1.26+j*.291)
  tag(3);box(U,.595,.113,.284,.131,.192,'643932')
  tag(6)
  front(U,.834,.117,.235,.332,'ffffff',sheet(48+(j+t+1)%8),.11)
  tag(0)
for key,x,z,ang,w,d,idx in rooms:
 group('Inside_'+key);basis(x,z,ang);S=w*.5;V=d-.81
 # real shadow coves and stepped skirtings, panelled wood & brass trim
 for t in [-1,1]:
  if key in ['Cafe','Ramen','Hotel'] and t==1:continue
  tag(3)
  for j in range(round(d/.62)):
   l=(j+.5)*d/round(d/.62)
   box(t*(S-.164),.711,l,.051,.977,.036,walnut)
  for y,h,c in [(.09,.097,nav),(1.322,.044,'cf9755'),(3.484,.034,'ffc983'),(3.677,.124,wood),(3.757,.157,tile)]:
   box(t*(S-.206),y,d*.51,.143,h,d*.968,c)
  for j in range(3):
   z0=d*(j+1)/4;box(t*(S-.232),3.685,z0,.168,.284,.148,walnut)
   box(t*(S-.281),3.421,z0,.223,.153,.213,steel)
  tag(0)
 for j in range(round(d/1.5)):
  box(0,3.766,(j+.5)*d/round(d/1.5),w-.327,.121,.079,wood)
 for t in [-1,1]:
  X=t*min(2.232,w*.351)
  rod((X,3.263,d-1.08),(X,3.34,d-1.08),.084,gold,9)
  rod((X,3.746,d-1.08),(X,3.807,d-1.08),.107,steel,9)
 if key=='Books':
  for t in [1,-1]:study(t,t*(S-.45),3.17)
 if key in ['Soda','Juice']:
  for t in [-1,1]:
   X=t*(S-.765)
   for q in range(3):
    y=.54+q*.423
    box(X,y,d-1.198,.799,.035,.149,linen)
    for j in range(5):syrup(X+(j-2)*.146,y+.023,d-1.193,.061,j+q)
   for j in range(4):
    U=t*(1.83+.392*j)
    box(U,.571,.135,.356,.064,.239,wood)
    if j!=1:syrup(U,.604,.154,.071,j+1)
  for j in range(3):rod((-1.04+j*.42,1.618,V+.223),(-1.04+j*.42,1.688,V+.223),.192,'f7e5c7',12)
  for j in range(8):
   X=.126+j*.15
   rod((X,1.045,V+.176),(X,1.38+.038*(j%3),V+.176),.067,'fffbcf',9,.075)
 if key in ['Cafe','Roast']:
  for t in [-1,1]:
   for q in range(3):
    U=t*(1.211+.254*q)
    rod((U,1.045,V+.224),(U,1.49,V+.224),.096,['955739','b38b5e','b97445'][q],10)
    rod((U,1.473,V+.224),(U,1.509,V+.224),.099,nav,12)
    tag(6);front(U,1.257,V+.119,.146,.169,cream,sheet(43));tag(0)
  openbook(S-.99,.791,2.562,.19)
  box(-S+.99,.81,5.64,.339,.05,.32,cream)
  for i in range(3):roll(-S+.971+i*.017,.872+i*.062,5.639,.121,.04,.128,'d79b46')
 if key=='Ramen':
  for j in range(4):
   V0=1.45+j*.631;X=-1.603
   box(X,2.651,V0,.768,.043,.412,'ffb441',light=.96)
   for off in [-1,1]:box(X,2.936,V0+off*.21,.872,.546,.04,nav)
   for q in [-1,1]:syrup(-1.82,1.04,V0+.16*q,.051,1 if q<0 else 3)
  for u in np.arange(-1.4,1.17,.451):
   for j in range(3):rod((u+.042*j-.068,1.248,V-.061),(u+.042*j-.066,1.312,V+.023),.026,'98ac54',6)
 if key=='Bakery':
  for t in [-1,1]:
   X=t*1.638
   for yy in [.88,1.307,1.741]:
    for j in range(8):
     v=2.26+j*.448
     box(X,yy+.037,v,.704,.046,.412,'964f35')
     if j%2==0:
      box(X-t*.403,yy+.019,v,.051,.108,.247,nav)
      tag(6);sideart(X-t*.437,yy+.021,v,.218,.092,sheet(56+j),-t);tag(0)
   for v in [1.994,3.796,5.714]:
    for q in [-1,1]:box(X+.352*q,1.279,v,.057,1.013,.067,walnut)
 if key in ['Market','Local','Vinyl']:
  for t in [-1,1]:
   for X,K in [(t*(S-.41),3 if d<9 else 4)]+([(t*1.676,2)] if key=='Local' else []):
    for j in range(K):
     u=3.14+j*1.506+(.24 if key=='Local' and K==2 else 0)
     for k in range(5):
      y=.153+k*.415
      box(X-t*.336,y,u,.036,.048,1.365,'839491')
      for l in range(4 if key=='Vinyl' else 7):
       zz=u+(-.463+l*.31 if key=='Vinyl' else -.527+l*.176)
       tag(6)
       if key=='Vinyl' and (l+j+k)%2==0:sideart(X-t*.333,y+.205,zz,.281,.281,sheet(48+(l*3+j+k)%8),-t)
       elif key!='Vinyl' and k%3:sideart(X-t*.294,y+.177,zz,.137,.232,sheet(40+(k+j+l//3)%8),-t)
       elif key!='Vinyl':sideart(X-t*.268,y+.143,zz,.097,.121,sheet(32+(j+k)%8),-t)
       tag(0)
   if key=='Vinyl':
    X=t*1.61
    for h in [.017,.026,.049,.058,.083,.105]:
     rod((X,1.071,3.81),(X,1.074+.004*h,3.81),.406-h,'33445c' if h in [.017,.049,.083] else ink,22)
    for j in range(5):box(X+t*.427,1.056,3.513+.13*j,.087,.039,.063,gold if j==0 else red)

 if key=='Flower':
  for t in [-1,1]:
   for j in range(3):
    X=t*1.462;v=1.427+j*1.204
    for l in range(5):
     f=tau*l/5;leaf(X+.31*cos(f),2.36,v+.31*sin(f),.715,.769,f+1.57,'568445',-.12)
  for i in range(11):
   X=.29+.381*cos(i*2.4);v=V+.13*sin(i*2.4);h=1.42+.132*sin(i)
   rod((.29,1.043,V),(X,h,v),.009,jade,4)
   flower(X,h,v,.089)
 if key in ['Film','Portrait']:
  for t in [-1,1]:
   X=t*(S-.83);z0=5.71
   for q in [-1,1]:
    box(X+q*.402,2.16,z0-.268,.048,.89,.249,steel)
    box(X,2.16+q*.405,z0-.271,.896,.044,.247,nav)
   for j in range(3):
    U=t*(S-.752)
    rod((U+.086,2.92,2.17+j*1.151),(U+.086,3.78,2.17+j*1.151),.041,steel)
    rod((U+.086,2.935,2.17+j*1.151),(U+.086,2.653,2.17+j*1.151),.091,nav,8,.223)
  for u in [-1.253,-.884]:rod((u,1.74,3.913),(u,1.806,3.913),.071,steel,10)
  for h,c in [(4.17,nav),(4.282,ink),(4.376,gold)]:rod((-1.041,1.521,h),(-1.041,1.521,h+.069),.197,c,14)
  bezel(-1.04,1.533,3.72,.453,.278,.029,.016,steel)
 if key in ['Inn','Hotel']:
  for j in range(7):
   for i in range(2):
    U=(j-3)*.48;Y=1.409+i*.337
    bezel(U,Y,d-.29,.458,.309,.141,.024,copper)
    halo(U,Y+.01,d-.38,.056,ivory,.013,10)
    box(U-.043,Y-.054,d-.39,.044,.091,.017,gold)
  for j in range(6):
   X=-1.47+j*.116
   box(X,1.27,d-1.866,.093,.27,.127,pick(merch))
   tag(6);front(X,1.27,d-1.934,.087,.239,'ffffff',sheet(j+8));tag(0)
  openbook(.018,1.146,d-1.819)
 if key=='Cinema':
  for t in [-1,1]:
   for j in range(3):
    v=2.56+j*1.595
    for k in range(3):
     u=t*(1.186+k*.822)
     mould(u,.982,v-.458,.68,.783,.179,.156,'953245')
     mould(u,1.092,v-.464,.536,.421,.021,.106,'ae4143')
     box(u+t*.364,.718,v,.076,.139,.651,nav)
     box(u+t*.364,.812,v,.086,.074,.651,copper)
    box(t*.804,.171,v-.383,.068,.114,.168,'ffd28e',light=.97)
 if key=='Garage':
  for j in range(8):
   X=(j-3.5)*.423
   halo(X,1.986,d-.349,.107,mist,.035,10)
   box(X,1.597,d-.334,.083,.264,.051,'823f31' if j%2 else jade)
   box(X,.671,d-1.194,.381,.082,.073,nav)
  for t in [-1,1]:
   u=t*2.612
   for i in range(4):
    for j in range(16):
     a=j*pi/8
     box(u+.496*cos(a),.141+i*.269,4+.496*sin(a),.077,.137,.076,'27354a')
   for j in range(5):
    box(u,.341+.216*j,2.224,.539,.184,.104,'c94b38')
    box(u,.382+.216*j,2.146,.356,.04,.061,steel)
  for j in range(5):syrup(.57+j*.235,1.049,d-.721,.084,3)
 tag(0);basis()
# station columns, boarding doors, perforated headers, platform truss and stamped upholstery
group('Inside_Lobby')
for x in [-5.8,6]:
 for z in [-11.32,-15.77]:
  for t in [-1,1]:
   for q in [-1,1]:
    box(x+.784*t,2.307,z+.84*q,.089,4.55,.083,'829e9c')
   for j in range(6):box(x+.801*t,.558+.114*j,z,.063,.066,1.692,'54696e')
  for y in [.155,1.528,3.18,4.41]:
   box(x,y,z,1.762,.046,1.827,'dcaf64')
for i in range(29):
 u=i-14;box(u,4.704,-15,.069,.118,10.32,'526979')
for u,w in [(0,5.8),(-6.49,5.87),(8.46,7)]:
 bezel(u,2.462,-19.881,w+.117,2.692,.084,.068,'725c50')
 box(u,3.818,-19.788,w+.207,.095,.342,'8b7348')
for z in [-11,-14.1,-18.85]:
 for i in range(6):box(-13.1+i*5.23,4.448,z,.21,.279,.521,'51726d')
for u in [0,1]:
 for t in [-1,1]:
  for j in range(4):
   if not u:floor(t*(.05+j*.038),-13.24,.017,6.99,'ffdc65',.063)
   else:floor(-6,-17+t*(.05+j*.038),12.39,.017,'ffdc65',.063)
group('Inside_Wait')
for x,y,z,n in [(u,0,-19.15,4) for u in [-10,2,9]]+[(u,0,-12.82,5) for u in [-9,9.57]]+[(u,7.8,-18.94,5) for u in [-10.43,-2.03,5.75]]:
 for i in range(n):
  u=x+(i-(n-1)*.5)*.7
  col='368482' if y==0 and z<-15 else 'c86242'
  mould(u,y+.81,z+.169,.593,.413,.046,.087,col)
  mould(u,y+.452,z-.333,.646,.174,.081,.059,col)
  for j in [-1,1]:
   rod((u+j*.296,y+.44,z-.211),(u+j*.296,y+.689,z+.193),.028,steel)
  for j in [-1,0,1]:front(u+j*.136,y+.797,z+.159,.066,.031,nav)
group('Inside_Platform')
for u in [-12.8,-5.6,2.05,9.18]:
 for j in range(6):
  z=-19.82+j*.96
  box(u,11.285,z,.123,.824,.081,steel)
  beam((u,10.89,z),(u,11.814,z+.96),.123,.111,'709898')
 box(u,10.849,-16.887,.192,.117,6.097,steel)
for j in range(21):
 z=-19.916+j*.294
 box(0,11.973,z,28.56,.082,.039,'637b84')
for j in range(40):
 for q in range(3):floor(-13.64+.7*j,-14.726+.102*q,.631,.041,'ffe173',7.85)
group('07_Local')
for X in [-17.78,-2.56,12.66]:
 for j in range(-5,6):
  xx=X+j*1.311
  if not -18<xx<19:continue
  if j in [-3,0,3]:
   for t in [-1,1]:
    bezel(xx+t*.303,9.25,-13.636,.503,.952,.058,.031,'617481')
    box(xx+t*.506,8.62,-13.64,.039,.418,.046,steel)
   box(xx,10.059,-13.648,1.277,.107,.14,steel)
  else:
   bezel(xx,9.25,-13.59,1.154,1.261,.049,.047,'516370')
   box(xx,9.512,-13.61,1.131,.029,.044,steel)
   for i in range(6):box(xx,7.926+i*.042,-13.529,1.269,.012,.054,'6f9397')
  box(xx,10.257,-13.509,1.319,.074,.145,jade)
basis()

# Light pavilion, tidal compass, wind vane and clockwork
group('02_SunsetClock')
for ang in [0,90,180,270]:
 basis(-6,4,ang)
 tag(4)
 for r,c in [(1.091,'b57b4d'),(1.023,'f4c471'),(.986,'875342')]:
  halo(0,9,-1.325,r,c,.028,48)
 for s in [-1,1]:
  for t in [-1,1]:halo(s*.951,9+t*.957,-1.331,.079,'efc882',.032,12)
  box(s*1.184,9,-1.306,.129,2.223,.17,'7e4439')
  box(s*.908,5.732,-1.077,.076,2.982,.166,'b6e0c7')
  rod((s*.974,6.366,-1.121),(s*1.435,7.451,-1.336),.057,gold)
 for u in np.linspace(-.71,.71,6):box(u,6.941,-1.018,.051,.683,.073,'dfb267')
 for u in np.linspace(-1.286,1.286,10):
  rod((u,10.555,-1.429),(u*.14,11.655,-.187),.023,'70b19e',5)
 box(0,7.324,-1.229,2.573,.063,.474,'7b5245')
 arch(0,6.342,-1.034,.631,.664,.061,.077,'b78351')
 tag(0)
basis(-6,4)
rod((-1.13,12.038,0),(1.13,12.038,0),.033,gold,6)
face([(-1.1,12.04,0),(-.09,12.13,0),(-.287,12.92,0)],'c14c39')
face([(.11,12.126,0),(.823,12.16,0),(.62,12.49,0),(.11,12.764,0)],linen)
basis()
group('Inside_Clock')
for ang in [0,90,180,270]:
 basis(-7.99,4,ang)
 for s in [-1,1]:
  curve((2.795*s,2.385,-2.824),(2.681*s,3.479,-2.824),(1.674*s,3.459,-2.824),.086,'b98750',8)
  rod((2.70*s,.769,-2.943),(2.70*s,3.142,-2.943),.048,'6fbda7',6)
 for u in np.arange(-2.76,2.84,.367):
  box(u,3.294,-2.94,.093,.232,.277,'be935a')
 box(0,3.177,-2.933,5.535,.068,.187,nav)
 for q in [3.908,4.04]:box(0,q,-3.167,6.447,.081,.163,steel)
basis(-7.03,4,-90)
bezel(0,1.958,-.137,1.926,2.971,.098,.082,'c19653')
for x,y,r in [(.11,2.24,.564),(-.53,1.56,.285),(.535,1.47,.288)]:
 halo(x,y,-.278,r*.762,'fff2c1',.017,28)
 rod((x,y,-.267),(x,y,-.331),r*.114,'bb7a44',10)
 for i in range(8):
  u=tau*i/8;X=x+cos(u)*r*.724;Y=y+sin(u)*r*.724
  rod((X,Y,-.254),(X,Y,-.293),.02,walnut,6)
basis()
group('01_Promenade')
# Inset compass rose, brass and seaglass setts. All below foot level.
def pavingRing(x,z,r,width,c,y=.012,N=96):
 for i in range(N):
  def v(j,l):return x+cos(tau*j/N)*l,y,z+sin(tau*j/N)*l
  face([v(i,r-width),v(i+1,r-width),v(i+1,r),v(i,r)],c if not isinstance(c,list) else c[i%len(c)])
for j,(r,l,c) in enumerate([(3.267,.038,'754746'),(3.218,.38,['c77b59','ce8b6b','ae654c','e4a479']),(2.841,.054,'ffda82'),(2.776,.127,'6c9992'),(2.636,.037,'925845'),(1.098,.067,'b76a4b'),(1.219,.018,'795452')]):pavingRing(0,2.23,r,l,c,.0135+j*.00049)
for j in range(16):
 t=tau*j/16;r=[2.424,1.45,1.781,1.45][j%4]
 def pt(a,b):return cos(t)*a+sin(t)*b,.012,sin(t)*a+2.23-cos(t)*b
 for s in [-1,1]:face([pt(.345,0),pt(.699,.134*s),pt(r,0)],'c67e55' if s==-1 else 'f6d49d')
pavingRing(0,2.23,.458,.23,jade,.016,32)
for z in [10.836,25.167]:
 for j in range(-24,25):
  if -3.28<j<3.28 or -18.11<j<-14.52:continue
  floor(j,z, .989,.271,'be8d5b',.017)
  for q in [-1,0,1]:floor(j,z+q*.073,.876,.03,'ffd173',.018)
for x in [-16.4,0]:
 for z in [11.327,24.649]:
  w=3.35 if x else 5.78
  floor(x,z,w,.361,'e99632',.021)
  for j in range(int(w/.142)):
   for t in [-1,1]:floor(x-w*.5+.094+j*.142,z+t*.075,.077,.064,'ffd973',.025)
for x in [-14.528,-17.983]:
 for j in range(24):floor(x,25.62+j,.214,.956,'786a67',.014)
group('05_Footbridge')
for x,z,l in [(20,18,23.41),(16.621,18,5.635)]:
 for i in range(round(l/.495)):
  Z=z+(i-(round(l/.495)-1)*.5)*.495
  floor(x,Z,3.71 if x==20 else 2.65,.476,'538985' if i%2 else '568f8b',4.093)
  for s in [-1,1]:
   X=x+s*(1.56 if x==20 else 1.116)
   floor(X,Z,.127,.421,'a4ae95',4.095)
for x in [15.28,18.08,21.92]:
 for z in np.arange(6.18,30,1.78):
  if x==15.28 and not 15.12<z<20.93 or x==18.08 and (z<10 or z>26 or 15<z<21):continue
  box(x,4.228,z,.227,.25,.233,'33656e')
  box(x,4.378,z,.218,.053,.202,'91a191')
  rod((x,5.42,z-.139),(x,5.42,z+.138),.075,'ad482d',8)
group('21_Masts')
for x,z in [(-4.4,11.1),(4.4,24.9),(-19.15,11.1),(-13.56,24.9)]:
 for y in [.481,1.527,1.71,1.876,3.757,4.437]:rod((x,y,z),(x,y+.079,z),.147,'88a39b',9)
 for y in [2.465,3.212]:
  for q in [-1,1]:bezel(x,y,z+q*.238,.798,.734,.042,.043,steel)
 L=15 if z<18 else 21;s=1 if z<18 else -1
 for u in [-1,0,1]:
  box(x+s*.405,5.281,L+u*.733,.365,.059,.622,'374453')
  box(x-s*.279,4.932,L+u*.733,.067,.596,.571,'36596a')
  for k in [-1,1]:box(x-s*.346,4.928,L+u*.733+k*.211,.064,.441,.037,'75878b')
group('08_NorthExit')
for q in np.arange(-8.6,8.8,.243):
 box(q,3.829,-8.574,.123,.104,1.883,'785e53')
for x in [-6,-2,2,6]:
 for s in [-1,1]:
  box(x+s*.19,2.21,-9.084,.065,2.627,.114,'e89057')
  rod((x+s*.16,2.81,-9.002),(x+s*.16,3.75,-7.644),.047,steel)
 for y in [.314,1,3.03,3.599]:box(x,y,-9.41,.559,.064,1.08,'dfb26e')
for X in [-4,4]:
 for j in [-1,0,1]:
  x=X+j;bezel(x,1.126,-8.751,.798,.511,.073,.033,steel)
  for k in range(4):
   for q in range(2):box(x-.259+k*.165,.912+.152*q,-8.765,.146,.101,.039,'4e9c94',light=.53)
group('04_SeaBreeze')
for ang in [0,180]:
 basis(0,27,ang)
 for t in [-1,1]:
  halo(t*4.181,6.084,-.311,.228,gold,.035,16)
  for h in [1.01,4.047,4.213,4.369]:
   box(t*5.1,h,-.294,.604,.074,.179,copper)
  for j in range(6):
   rod((t*4.15,4.813+j*.149,-.013),(t*4.15,4.834+j*.149,-.013),.296,'ffb34c',11)
 for j in range(20):
  u=(j-9.5)*.298
  box(u,4.598,-.307,.093,.057,.071,'ffcb66',light=.896)
 # brass flying gull above the arcade
 for s in [-1,1]:
  curve((0,6.698,-.221),(s*.52,7.706,-.225),(s*1.437,7.151,-.226),.061,'ffdc8a',9)
  curve((0,6.639,-.201),(s*.693,7.416,-.216),(s*1.437,7.151,-.226),.052,'f4b65d',8)
basis()

# Port silhouette, bay rail and high silhouettes.
group('18_Afterglow')
# Pier observation wheel framed by the two returns
basis(7,73,18)
for side in [-1,1]:
 for j in range(56):
  def p(i,r=13.48):return r*cos(tau*i/56),15.35+r*sin(tau*i/56),side*.612
  rod(p(j),p(j+1),.157,'ba6954',5)
  rod(p(j,12.79),p(j+1,12.79),.087,tile,5)
  rod(p(j,12.79),p(j+1),.052,'903949',4)
  if j%2==0:
   rod((0,15.35,side*.766),p(j,12.79),.058,'b2766a',4)
   if side==-1:
    U,Y,_=p(j);box(U,Y-.786,0,.976,1.191,1.792,[red,teal,gold,ivory][j//2%4])
    front(U,Y-.644,-.91,.83,.692,nav,light=.49)
    box(U,Y-.18,0,1.121,.137,1.842,ivory)
    rod((U,Y,-.61),(U,Y,.61),.139,'f8ce6a',5,light=.973)
 for t in [-1,1]:rod((t*6.86,0,side*2.811),(0,15.35,side),.442,steel,6,.219)
rod((0,15.35,-1.27),(0,15.35,1.27),1.378,red,18)
disc(0,15.35,-1.34,1.021,ivory,16)
basis()
for j,(x,z,h,w) in enumerate([(-24,74,29,10),(-33,85,42,9),(31,71,26,7),(40,75,34,7),(-73,7,30,11),(76,14,34,11),(-69,-22,34,7),(26,-61,23,7)]):
 tag(10);box(x,h/2,z,w,h,w,['9f8c92','6899a3','6b7d98','b58f85'][j%4])
 for ang in ([0,90] if x<0 else [0,-90]):
  basis(x,z,ang)
  for q in range(9):
   box((q-4)*w*.11,h*.536,-w*.5-.1,.151,h*.95,.256,ivory)
  for q in range(4,int(h),2):
   front(0,q,-w*.5-.078,w,.986,steel)
   if q%3==0:front(w*.192,q,-w*.5-.091,w*.323,.76,'ffdf8e',light=.832)
  for t in [-1,1]:
   rod((t*w*.431,h,-w*.429),(t*w*.23,h+3.05,-w*.329),.184,ivory,5)
  box(0,h+3.083,-w*.329,w*.47,.329,.371,ivory)
 tag(0);basis()
# Cantilever port cranes and white suspension pylons
for s in [-1,1]:
 for z in [-6,22,46]:
  x=s*58
  box(x,11,z,1.02,22,1.486,'baa49e')
  for q in [-3.25,3.25]:box(x+q,14,z,1.112,28,.996,'c0aaa1')
  for y in [10,19,25,27]:box(x,y,z,7.18,.724,.85,'ac8076')
  for q in [-1,1]:
   for t in np.arange(-1,1,.25):
    rod((x+q*3.251,26,z),(x+q*3.211,8.05,z+11.939*t),.066,'ccc3ab',4)
 for z in [39,58]:
  x=s*39
  box(x,8,z,2.364,16,2.252,'ad605d')
  beam((x,15,z),(x+4,15,z+15),.597,1.13,'d9744c')
  rod((x,21,z),(x+4,15,z+15),.128,'d89666',4)
  rod((x,15,z),(x,21,z),.166,'d89666',4)
for j in range(3):
 c=['62909d','779cb0','98afb4'][j]
 for q in range(104):
  def m(i,y=False):
   a=tau*i/104;r=141+j*20
   return r*cos(a),(-3 if not y else 21+j*5+6*sin(7*a+j)+4*cos(11*a)+3*sin(19*a+j*2)),18+r*sin(a)
  face([m(q),m(q,True),m(q+1,True),m(q+1)],c)
exec(compile(open('源件/近景.py',encoding='utf-8-sig').read(),'近景.py','exec'))
# retain all established mesh names and exactly the old static blockers
assert tuple(G)==tuple(initial)
save_base()
# shader surface ID per polygon / second UV
data={}
for key,F in G.items():
 arr=np.zeros(len(F),np.float32)
 for i,(vs,c,uvs,light) in enumerate(F):
  manual=types.get((key,i),0)
  if manual:arr[i]=manual;continue
  if key=='Sky' or 'Signal_' in key or key=='TunnelMouth':continue
  if key=='12_Bunting' and len(vs)==3:arr[i]=11;continue
  if key.startswith('Store_') and min(v[2] for v in vs)<1e6 and len(vs)==4 and min(v[1] for v in vs)>2.38 and max(v[1] for v in vs)<3.20 and max(v[1] for v in vs)-min(v[1] for v in vs)>.18 and max(v[0] for v in vs)-min(v[0] for v in vs)+max(v[2] for v in vs)-min(v[2] for v in vs)>.23:
   arr[i]=5;continue
  if uvs[0][0]>=4.25:arr[i]=1;continue
  if uvs[0]!=solid[0]:
   if key.startswith(('Block_','07_')) and any(uvs==signs['w'+str(t)] for t in range(8)):arr[i]=9
   else:arr[i]=12
  elif key=='01_Promenade' and c=='635f72':arr[i]=13
  elif key=='01_Promenade' and 11<vs[0][2]<25 and vs[0][1]>=.014:arr[i]=15
  elif key.startswith('Distant_') or key=='18_Afterglow':arr[i]=10
  elif c in (wood,walnut,copper,'9c5144','c49765','dcac83','ae4f28','8d4b39','ae5943'):arr[i]=3
  elif c in (steel,nav,ink,jade,'637e77','91a191','7ca2a5',gold) or key in ['05_Footbridge','06_Railway','07_Local','15_Furniture','21_Masts','16_Parking','11_Catenary']:arr[i]=4
  else:arr[i]=2
 data[key]=arr
pickle.dump(data,open('核验/category.bin','wb'))



