from carve import *
HC=V(0,-8,16.5)
def lock(p,q,way,r,shade,n=7,streak=False):
 p=V(p);q=V(q);w=unit(V(way));u=unit(cr(w,q-p));length=np.linalg.norm(q-p)
 ctrl=[p-w*r*.5,p*.72+q*.28+w*r*.38,p*.32+q*.68+w*r*.48+u*r*.16,q]
 stroke(ctrl,[r*.36,r,r*.69,.009],shade,n,7,ratio=.46,ref=u)
 if streak:
  for s in [-.38,.29]:
   stroke([ctrl[1]+w*r*.405+u*r*s,ctrl[2]+w*r*.32+u*r*s*.9,q],[.004,.046*r,.002],Cream if shade in [Cloud,Cream] else Cloud,5,7)
def rose(p,d,r,shade):
 u,v,h=basis(d)
 for i in range(5):
  a=2*pi*i/5;w=u*sin(a)+v*cos(a);m=u*cos(a)-v*sin(a)
  egg(V(p)+r*(w*.51+h*.05),V(.32,.49,.105)*r,shade,18,10,B=(m,w,h))
  stroke([p,V(p)+w*.35*r+h*.155*r,V(p)+w*.69*r+h*.15*r],[r*.06,r*.04,.002],Gold,6,7)
 egg(V(p)+h*r*.16,r*.207,Gold,14)
def ear(s):
 base=V(5.38*s,3.86,-1.08);node(H+'/Ear'+('R' if s==1 else 'L'),base)
 egg(base+Y*.16,(2.62,2.36,2.28),Fur,26)
 for j in range(52):
  a=j*pi/26;w=cos(a)*X+sin(a)*Z
  lock(base+w*1.42,base+w*2.63+Y*R(.68,2.4),w,.55,pick([Fur,Night,Lagoon]),7,True)
 a=arc(56);sa,ca=np.sin(a),np.cos(a)
 def rim(f,z):
  dx=2.98*f*ca*(1+.17*sa);dy=(1+sa*f)*4.91
  return base+np.column_stack([dx+s*(.225*dy+.25*sa*f),dy-.11*dx*s,z+dx*s*.14+dy*.051+.18*sa])
 profile=[(.004,-1.55),(.27,-1.47),(.64,-1.2),(.89,-.69),(.98,-.26),(1,0),(.985,.22),(.94,.47),(.86,.55),(.79,.46),(.76,.29),(.67,-.14),(.48,-.41),(.26,-.52),(.002,-.55)]
 for k in range(len(profile)-1):
  grid([rim(f,z) for f,z in spline(profile,43)[k*3:k*3+4]],Fur if k<4 else Cream if k<8 else Plum if k<10 else Rose if k<12 else Lip,False)
 for f,z,w,c in [(.96,.39,.09,Cloud),(.835,.531,.12,Milk),(.773,.33,.085,Blush)]:
  tube(rim(f,z),w,c,10,ref=Z)
 for i in range(62):
  t=i/62;a=int(t*56);p=rim(.88,.42)[a];u=unit(V(ca[a],sa[a],0))
  lock(p,p+u*R(.32,.64)-Y*R(.16,.71)+Z*R(-.1,.24),Z,R(.12,.245),pick([Cream,Milk,Pearl]),7)
 for i in range(23):
  x=R(-1.45,1.45);p=base+V(x+s*.5,R(.65,1.88),.72+x*.12*s)
  lock(p,p+V(x*.3+s*.22,R(1.3,2.8),-.43),Z,R(.16,.35),pick([Fur,Lagoon,Cloud]),9,True)
 # reverse nap on the town-facing surface
 for i in range(4):
  r=.31+.155*i
  for j in range(26):
   k=round(56*j/26)
   p=rim(r,[-1.41,-1.28,-1.08,-.87][i])[k]
   w=unit(V(ca[k],sa[k],0));lock(p,p+w*R(.72,1.27)+V(.13*s,-.49,.126),-Z,R(.213,.414),pick([Night,Fur,Fur,Lagoon]),7,i==3)
 for i in range(3):
  q=base+V(1.4*s,5.7,-1.37)+V((i-1)*s*.79,(i%2)*.34,-.08)
  stroke([q-Y*.91,q+X*s*.15,q+Y*.41],[.013,.177,.017],Cream,8,10)
 # embroidered ear loop and paired pendants
 p=base+V(s*3.43,3.56,0)
 tor(p,Y,.79,.109,Gold,36,9,1.17)
 for j in range(3):
  end=p+V(s*(.56+j*.26),-1-.25*j,.6)
  stroke([p+Z*.87,end+V(.11,.49,.1),end],.053,Poppy)
  egg(end,(.15,.22,.15),Gold,14)
  stroke([end,end-Y*.36,end+V(.14*s,-.8,0)],[.065,.142,.056],Red,10)
def eye(s):
 cent=V(s*5.31,.41,6.41);h=unit(V(.602*s,.06,.8));u=unit(cr(Y,h));v=cr(h,u)
 nm=H+'/Orb'+('R' if s==1 else 'L');node(nm,cent)
 egg(cent-h*.82-v*.18,(2.78,2.76,1.47),Fur,52,32,(u,v,h))
 for i in range(58):
  a=i*2*pi/58;w=u*cos(a)+v*sin(a)
  p=cent+w*R(1.49,1.76)+h*.23
  lock(p,p+w*R(.63,1.17)+u*.39*s-v*.38-h*.5,h,R(.17,.33),pick([Fur,Night] if sin(a)>.1 else [Lagoon,Lagoon,Cloud]),8,i%3==1)
 # eye surface. Bulged cornea, limbal ring and layered amber striae
 def at(x,y,off=.0):return cent+u*x+v*y+h*(sqrt(max(.002,1.54**2-x*x-y*y))*.65+off)
 def circ(r,off=0):return [at(r*cos(a)-.115*s,r*sin(a),off) for a in arc(64)]
 egg(cent,(1.54,1.54,.99),Iris,56,32,(u,v,h))
 for a,b,col in [(1.08,1.18,Coal),(.90,1.08,Iris),(.56,.9,Amber),(.002,.57,Coal)]:
  grid([circ(i,.012) for i in np.linspace(a,b,7)],col,True)
 for i in range(82):
  a=i*2*pi/82;start=R(.56,.68);end=R(.75,1.02)
  stroke([at(r*cos(a)-.115*s,r*sin(a),.024) for r in [start,(start+end)/2,end]],[.004,R(.006,.025),.003],pick([Gold,Bronze,Brass] if sin(a)<0 else [Bronze,Iris]),5,5)
 for x,y,r in [(.35,.43,.185),(.69,.22,.069),(-.33,-.64,.061),(-.48,-.65,.032)]:
  egg(at(x,y,.035),(r,r*1.04,.052),Glow,22,14,(u,v,h))
 def lid(f):
  # As the margins part they roll over the dome, then tuck into the orbital fold
  for top in [1,-1]:
   def seam(t,g=0):
    x=1.49*t;sy=sqrt(max(.00001,1-t*t))
    y=(.099*s*t-.146*sy+sy*f*(.997 if top==1 else -.68)+top*sy*g)
    return x,y
   def line(g):
    pts=[]
    for t in np.linspace(-1,1,53):
     x,y=seam(t)
     q=atan2(y,sqrt(max(.001,1.54**2-x*x-y*y))) if abs(t)<.989 else 0
     q=q*(1-g)+top*1.94*g;d=sqrt(1.54**2-x*x)
     pts.append(cent+u*x+v*(sin(q)*d+.099*s*t*g)+h*(cos(q)*d*.65+.124+.087*sin(g*pi)))
    return pts
   grid([line(g) for g in np.linspace(0,1,20)],Fur if top==1 else Lagoon,top<0,False)
   for g,r,c in [(0,.071 if top==1 else .043,Coal),(.095,.033,Cloud if top<0 else Night)]:
    tube(line(g),[r*(.25+.75*sin(a)) for a in np.linspace(0,pi,53)],c,9)
   if top==1:
    for t in [.74,.83,.92]:
     p=line(0)[round((t*s+1)*26)]
     stroke([p,p+u*.16*s+h*.065,p+u*.34*s+v*.14],[.055,.044,.001],Ink,6,6)
 name=node(nm+'/Lids',cent)
 morph(name,lid)
 node(H)
 for j in range(7):
  p=cent+u*(-s*(1.31-j*.225))+v*(1.54+.22*sin(j*.6))+h*.738
  lock(p,p+s*u*(1.55-j*.068)+v*(.41-j*.156)+h*.014,h,.225+sin(j*.57)*.104,Cream,10,True)
 for j in range(9):
  p=cent+u*(j%3-.7)*.33+v*(-1.71-.2*(j//3))+h*.16
  egg(p,(.083,.06,.054),Milk,10,B=(u,v,h))
def face():
 frame(HC);node(H)
 # cross sections from occiput to upper lip
 keys=[(-8.9,-.4,.42,.74),(-7,-.02,5.34,5),(-4,.04,8,6.62),(-1,.06,8.96,7.14),(2,-.05,8.8,6.86),(4,-.31,7.88,6.25),(6,-.72,6.33,5.43),(7.5,-1.08,4.65,4.43),(8.82,-1.5,3.46,3.18),(9.7,-1.92,2.54,2.2),(10.3,-2.04,1.45,1.53),(10.7,-2.08,.01,.018)]
 a=arc(96)
 def skull(t,a):
  z,y,w,b=t;return V(w*cos(a)*(1-.106*sin(a)),y+b*sin(a),z)
 ts=spline(keys,100)
 grid([[skull(t,g) for g in a] for t in ts],Fur)
 egg((0,-4.29,5.53),(4.08,1.78,3.94),Lagoon,38)
 for s in [-1,1]:
  ear(s);node(H)
  # shingled tapered locks aligned down the zygomatic and neck volumes
  for j,t in enumerate(ts[9:68:3]):
   for k in range(16):
    a=(k-7.9)*.158+R(-.066,.066);a=pi-a if s<0 else a
    p=skull(t,a);w=unit(V(cos(a),sin(a),.082*t[0]))
    if p[2]>3.65 and abs(p[1]-.41)<2.36:continue
    if p[1]>5.68 and p[2]<1:continue
    q=p+w*R(.59,1.04)+V(.24*s,-R(1.08,1.92),-R(1.2,2.42))
    tone=pick([Night,Night,Fur,Lagoon] if p[1]>0 else [Lagoon,Fur,Lagoon,Cloud])
    lock(p+.07*w,q,w,R(.39,.73),tone,7,j%3==0)
  egg((5.09*s,-2.22,5.35),(2.72,2.62,2.29),Lagoon,34)
  for j in range(4):
   for k in range(10):
    x=(k-4.5)*.38;y=.46-j*.61;p=V(s*(5.22+x),-2.22+y,5.55+2.22*sqrt(max(.01,1-(x/2.38)**2-(y/2.55)**2)))
    lock(p,p+V(s*R(.68,1.6),-R(.54,1.23),-.53-x*.31),unit(V(.3*s,.05,1)),R(.26,.54),pick([Cloud,Lagoon,Cloud,Pearl] if j<1 else [Cloud,Lagoon]),8,True)
  eye(s)
  stroke([(0,-4.73,9.04),(s*1.94,-4.42,8.87),(s*3.55,-3.86,7.99),(s*4.25,-3.26,7.51)],[.11,.18,.132,.009],Cream,12,25)
  for j in range(5):
   p=V(s*(2.7+j*.27),-1.67-.38*j,8.81-j*.28)
   stroke([p,p+V(1.16*s,-.12,.14),p+V(2.46*s,.15-.16*j,-.42)],[.035,.024,.001],Pearl,5,9)
 # modeled blaze follows forehead curvature
 node(H)
 for i in range(19):
  x=R(-2.4,2.4);p=V(x,5.64-.07*x*x,R(3.9,4.85))
  lock(p,p+V(x*.3-.48,-1.29,2.56),unit(Y+Z),R(.43,.75),pick([Lagoon,Lagoon,Cloud]),10,True)
 for i in range(66):
  x=R(-4.8,4.8);p=V(x,4.5-.067*x*x,5.7)
  q=p+V(x*.21-.68,-1.23,1.93-.017*x*x)
  if 1.39<abs(q[0])<3.81:lock(p,q,unit(Y+Z),R(.19,.49),pick([Fur,Lagoon,Fur]),9,True)
 normal=unit(V(0,.61,.79));rose(V(0,2.84,7.87),normal,1.43,Poppy)
 for s in (-1,1):
  stroke([(s*.14,1.68,8.9),(s*.48,1.39,8.96),(s*1.34,1.59,8.79),(s*2.17,2.31,7.98),(s*2.65,2.21,7.87)],[.063,.097,.116,.075,.009],Gold,8,27)
  for i in range(4):egg((s*(1.17+i*.28),3.58-i*.19,7.09+i*.09),.115-i*.012,Milk,11)
 # soft trunk and nostril deformation in one continuous section
 name=node(H+'/Muzzle',(0,-1.89,8))
 def prob(f):
  rows=spline([(7,-1.81,3.92,2.72),(8.55,-1.61,3.22,2.56),(9.5,-1.66,2.72,2.34),(10.5,-2+f*.12,2.39,2.12),(11.41,-2.83+f*.24,2.12,1.91),(11.96,-3.89+f*.37,1.99,1.59)],42)
  v=[]
  for i,(z,y,w,h) in enumerate(rows):
   q=(i/41)**1.8*.97;fwd=V(0,cos(q),sin(q));v.append([V(0,y,z)+(w*X*cos(a)+h*fwd*sin(a))*(1+.013*sin(i*1.46)) for a in arc(56)])
  grid(v,Lagoon)
  p=V(0,-4.02+f*.37,12.13);h=unit(V(0,-.54,.84));up=cr(h,X)
  egg(p,(2.07+f*.12,1.37,.76),Skin,46,28,(X,up,h))
  for s in [-1,1]:
   c=p+s*.86*X+h*.633
   egg(c,(.47+.08*f,.6+f*.077,.135),Ink,34,20,(X,up,h))
   tube([c+X*((.506+.08*f)*cos(a)+s*.14*sin(a))+up*(.646+.08*f)*sin(a)+h*(.074-s*.108*cos(a)) for a in arc(40)],.115,Blush,12,ref=h)
   for i in range(4):
    stroke([(s*(1.64-j*.2),v[21+i*4][j+7][1]+.078,v[21+i*4][j+7][2]+.05) for j in range(7)],[.014,.054,.013],Cloud,7,11)
 morph(name,prob);frame()
