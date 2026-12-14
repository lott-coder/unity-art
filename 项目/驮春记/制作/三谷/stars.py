from loom import *
def apricot(prefix,height=1,high=False):
 with frame(scale=height):
  part(prefix+'/Bark')
  pts=[(0,-.63,0),(-.25,.54,0),(-.29,1.23,.23),(.14,2.44,0),(.11,3.11,0),(-.41,4.01,.32)]
  pipe(pts,[.93,.912,.792,.68,.53,.24],6,16,smooth=True)
  for j in range(11 if high else 5):
   a=j*tau/11
   pipe([pt+polar(a+n*.13)*h for n,(pt,h) in enumerate(zip(pts,[.891,.922,.762,.65,.49,.22]))],[.071,.081,.096,.081,.05,.013],C([1,2,55]),6,smooth=True)
  for k in [-1,1]:
   for j in range(4 if high else 2):
    x=0;y=2.14+.213*j;z=.11;t=U(-.76,.89);path=[V([x,y,z])]
    for l in range(5):
     x+=k*U(.48,1.28);y+=U(.14,1.14)+j*.086;z+=t+U(-.41,.62)
     path.append(V([x,y,z]))
    part(prefix+'/Bark')
    pipe(path,[.49,.391,.286,.201,.134,.031],C([1,6,55]),10,smooth=True)
    part(prefix+'/Frozen')
    pipe([p+Y*d for p,d in zip(path,[.43,.37,.26,.184,.134,.032])],[.215,.219,.17,.153,.07,.014],37,7,smooth=True,aspect=.71)
    for l in range(2,6):
     p=path[l];q=p+V([U(-.84,.96),U(.61,1.51),U(-.81,.82)])
     f=mix(p,q,.48)+polar(U(0,tau))*.39
     part(prefix+'/Bark')
     pipe([p,f,q],[.097,.056,.012],6,7,smooth=True)
     w=f+polar(U(0,tau))*.69+Y*.43
     post(f,w,[.042,.006],1,6)
     part(prefix+'/Spring')
     for b in (w,q):
      oval(b,(.312,.24,.304),C([44,45,46]),8,5,powr=.86,rug=.19)
      if high:
       for _ in range(4):
        n=unit(np.random.normal(size=3))
        flower(b+n*.24,U(.13,.23),n)
      else:oval(b+V([.16,.083,0]),(.32,.22,.39),46,7,4,rug=.22)
def dial():
 part('Sundial/Masonry')
 post((0,-.86,0),(0,.116,0),4.12,25,72)
 for n in range(4):
  r=4.25-.34*n;y=.135*(n+1)
  for j in range(24):
   a=(j+.47*(n%2))*pi/12
   h=y+U(-.012,.009);d=.251+U(-.008,.008)
   if j in (3,6,10,14,23):h-=.043
   part('Sundial/Masonry')
   segment(r-.384,r+U(-.041,.043),-.1,h,a,a+d,C([26,27,29,30]),7,.026)
   part('Sundial/ChiselledHours')
   ring3((0,h+.006,0),r-.18,.014,11 if n==3 else 63,Y,8,5,pi-a-d,pi-a)
   for t in [a+.061,a+.12,a+.181]:
    u=polar(t)
    post((r-.29)*u+Y*h,(r-.09)*u+Y*h,.014,12 if n==3 else 25,5)
   if j%3==0:
    t=a+.12;u=polar(t);v=polar(t+pi*.5)
    for s in [-1,1]:
     p=(r-.185)*u+Y*(h+.012)
     pipe([p-u*.116,p+v*.079*s,p+u*.116],.012,12,5)
   if U(0,1)<.36:
    p=polar(a+.02)*r+Y*h
    pipe([p,p-polar(a-.13)*.105,p-polar(a-.26)*.21,p-polar(a+.14)*.352],.009,24,4)
   if sin(a)>.0 or j in (13,16,22):
    part('Frozen/Drifts')
    ps=[(r-.165)*polar(t)+Y*(h+.019) for t in np.linspace(a,a+U(.13,.316),9)]
    pipe(ps,[.031,.119,.158,.161,.159,.149,.168,.11,.016],37,9,aspect=.57)
 part('Sundial/Basin')
 post((0,.1,0),(0,.439,0),2.96,32,96)
 for n in range(6):ring3((0,.445,0),.5+.433*n,.019,35 if n%2 else 11,Y,86,6)
 for j in range(28):
  t=j*pi/14
  p=polar(t)
  pipe([r*polar(u)+Y*.449 for r,u in [(1.2,t-.076),(2.69,t),(1.2,t+.076)]],.014,12 if j%4==0 else 34,5)
  oval(2.643*p+Y*.46,.065 if j%4==0 else .034,13,7,5)
  for n in range(4):
   v=polar(t+.056*n)
   post(v*(2.74 if n else 2.71)+Y*.45,v*2.846+Y*.45,.009,11,5)
 part('Frozen/Facets')
 for j in range(58):
  t=U(0,tau);l=U(1.85,2.72);p=polar(t)*l+Y*.478
  pipe([2.87*polar(t)+.478*Y,p,p+polar(t+2.63)*U(.06,.36),p+polar(t+3.34)*U(.38,.7)],[.024,.021,.008,.001],C([34,35,36]),5)
 for j in range(37):
  t=U(0,tau);oval(polar(t)*U(.26,2.6)+Y*.459,(.065,.019,.04),34,6,4)
 part('Sundial/Crystal')
 post((0,.491,0),(0,.498,0),2.912,35,112)
 part('Sundial/Brass')
 for r in (1.402,1.586):
  ring3((0,3.75,2.31),r,.057,11,Z,96,10)
  ring3((0,3.75,2.255),r,.014,12,Z,96,6)
 for j in range(48):
  a=tau*j/48;p=V([cos(a),sin(a),0]);q=V([0,3.75,2.31])
  post(q+p*1.38,q+p*1.622,.029,11,6)
  if j%6==0:oval(q+p*1.496-Z*.061,.113,14,12,8)
 for s in (-1,1):
  beam((s*.69,2.33,2.31),(s*.31,1.31,3.31),.15,7)
  wrap((s*.604,2.11,2.52),(s*.38,1,-1),.098)
  part('Roots')
  for j in range(4 if s>0 else 3):
   path=[(0,1.11+.14*j,3.21),(1.25*s,1.01+.08*j,3.09),(s*(1.85+j*.263),.71,2.44),(s*(3+j*.259),.51,1.21),(s*(3.01+j*.259),.38,-.63),(s*(2.22+.528*j),.17,-2.41+.28*j),(s*(2.12+.62*j),-.14,-3.82+.31*j)]
   path=V(path)+np.random.normal(size=(7,3))*[.12,.06,.18]
   rr=V([.55,.431,.325,.236,.169,.103,.014])
   pipe(path,rr,1+j%2,12,smooth=True)
   for t in [-.53,0,.67]:
    pipe(path+rr[:,None]*[sin(t)*.81,cos(t)*.937,0],rr*.139,6 if t else 3,6,smooth=True)
   for l in (3,4):
    v=path[l]+[s*U(-.5,.5),0,-.37];pipe([path[l],v,v+[s*.41,-.33,-.78]],[.127,.086,.01],6,7,smooth=True)
 with frame((0,0,3.25)):apricot('GrandApricot',1,True)
 part('Sundial/Armillary')
 for axis in [unit(X+Y*1.2),unit(Z+Y*.79)]:
  ring3((0,3.76,2.31),1.93,.049,11,axis,79,8)
  ring3((0,3.76,2.31),1.889,.013,12,axis,79,5)
  for t in np.arange(5)*tau/5:
   q=V([0,3.76,2.31])+pose(axis)@V([1.937*cos(t),1.937*sin(t),0])
   oval(q,.097,12,11,7)
 part('Spring/Reflection')
 for s in [-1,1]:
  path=[(0,.483,2.8),(.28*s,.483,1.78),(-.01,.483,1.31),(1.08*s,.483,.49),(1.443*s,.483,.26),(1.95*s,.483,-.79)]
  # interrupted mirror silhouette just above the inlaid disk
  widths=[.29,.23,.159,.098,.055,.022]
  grid([[V(p)-X*t,V(p)+X*t] for p,t in zip(path,widths)],16)
  for j in range(9):
   p=V(C(path[2:]));q=p+[U(-.528,.55),0,U(-1.06,-.21)]
   face([p-.056*X,p+.056*X,q+.008*X,q-.008*X],16,both=True)
   for n in range(5):
    oval(q+[U(-.269,.264),0,U(-.194,.191)],(.093,.007,.058),C([44,45,46,43]),7,4)
 part('Spring/Ripples')
 for j in range(18):
  a=U(0,tau);r=U(.27,2.65)
  ring3((0,.516,0),r,.014,36,Y,14,5,a,a+U(.37,1.18))

