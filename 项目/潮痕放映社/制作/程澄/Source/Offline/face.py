part='Portrait'
head='Head'
# z, half-span, temple depth, central profile, occiput
sections=A([[147.45,.48,-7,-7.65,-6],[147.8,1.66,-6.1,-8.35,-4.5],[148.7,3.15,-4.9,-8.78,-1.5],[150.3,5.35,-3.2,-9.24,3.1],[151.6,6.62,-2.2,-9.44,5.9],[153.5,7.85,-1.35,-9.64,8],[155.5,8.5,-.85,-9.72,9.15],[157.4,8.77,-.5,-9.6,9.92],[160,8.97,-.05,-9.97,10.3],[163,9,.1,-9.98,10.2],[166,8,.3,-8.66,9.2],[168.6,5.6,.44,-6,6.9],[170,2.8,.5,-3.2,4],[170.4,.35,.55,0,1]])
interp=PchipInterpolator(sections[:,0],sections[:,1:])
def profile(x,z):
 rx,c,f,b=np.moveaxis(interp(z),-1,0);q=abs(x)/rx
 def sp(h,v,r,d):return exp(-(x/r)**2-((z-h)/v)**2)*d
 def eye(dx,dz,a,h):return exp(-((abs(x)-dx)/a)**2-((z-dz)/h)**2)
 return c+(f-c)*np.maximum(0,1-q**2)**.391-sp(154.06,.67,.75,1.02)-sp(155.04,1.89,.82,.76)-sp(151.73,.68,1.76,.38)-sp(150.88,.45,1.5,.20)+.15*eye(4,157.6,2.97,1.4)-.2*eye(4.8,155,2.38,1.6)
zz=np.unique(np.r_[L(147.45,170.4,53),L(150,155,28),sections[:,0]]);zz=zz[np.r_[True,np.diff(zz)>.04]]
rx,c,f,b=interp(zz).T[:,:,None];an=L(-pi,pi,113)[:-1][None,:];xx=rx*sin(an);zz=zz[:,None]+0*xx
yy=np.where(cos(an)>1.e-5,profile(xx,zz),c-(b-c)*cos(an))
grid(np.stack([xx,yy,zz],-1),'face',head,uv=np.stack([xx/20+.5,(zz-147.5)/24],-1))
def trace(x,z,h):return np.stack(np.broadcast_arrays(x,profile(x,z)-h,z),-1)
gaze=bone('Gaze',head,[0,-10,157.45])
for s in [1,-1]:
 a=side(s);up=bone('LidTop'+a,head,[s*4,-9,158.7]);lo=bone('LidLow'+a,head,[s*4,-9,156.3]);brow=bone('Brow'+a,head,[s*4,-9,160])
 def eye(t,r):
  curve=np.maximum(0,sin(pi*t))**.77
  x=(1.54+5.32*t)*s;z=156.91+.99*t-.90*curve+2.17*r*curve+.24*curve*(.5-t)
  return trace(x,z,.079+(.23+.27*sin(pi*r))*curve)
 def lids(t,r,inside=False):
  cv=max(0,math.sin(pi*t))**.77;w1=(.72*r)*cv;w2=(.28*(1-r))*cv
  wg=.16*min(1,math.sin(pi*r)*1.4)*cv if inside else 0
  return {h:f for h,f in [(up,w1),(lo,w2),(gaze,wg),(head,1-w1-w2-wg)] if f>.00001}
 ts=L(.002,.998,43);rs=L(0,1,18);T,F=np.meshgrid(ts,rs)
 e=eye(T,F);x,y,z=e.transpose(2,0,1);uv=np.stack([.5+(x-3.92*s)/6.81,.5+(z-157.47)/6.95],-1)
 grid(e,'iris',[lids(t,r,True) for r in rs for t in ts],False,False,s<0,uv)
 for hi in (0,1):
  ed=eye(ts,hi);width=(.044+.136*ts+.122*sin(ts*pi)) if hi else .032+.056*ts**5
  q=[ed+A([0,-.021,0])+np.outer(width*v,[0,-.4,1]) for v in (-.48,.48,1.45)]
  grid(q,'lash' if hi else 'brow',[lids(t,hi) for j in range(3) for t in ts],False,False,s<0)
  tube(ed-Y*.035,width*.59,'lash' if hi else 'brow',lids(.54,hi),5,1,Y) if False else None
 for j,t in enumerate([.78,.88,.955]):
  p=eye(t,1)-Y*.07
  tip=p+A([s*(.53+j*.1),.25,.79-j*.11]);tube([p,(p+tip)*.5-Z*.09,tip],[.176-j*.017,.092,.008],'lash',lids(t,1),8,2,Y)
 t=L(.12,.93,12);p=eye(t,1);p=trace(p[:,0],p[:,2]+.58+.07*cos(t*pi),.065)
 tube(p,.067*sin(pi*L(.02,.98,len(t)))**.5,'lip',head,6,1,Y)
 t=L(0,1,18);x=s*(1.89+t*4.8);z=159.94+.81*t+.49*sin(t*pi)+s*.12
 tube(trace(x,z,.084),.042+.179*sin(t*pi)**.66*(1.26-.86*t),'brow',brow,8,1,Y,.58)
 # warm half-tone lines and nose
 for j in range(4):
  x=s*(4.78+j*.43);z=155.13+.07*j
  tube(trace(A([x,x+.22*s]),A([z-.24,z+.21]),.028),[.029,.018],'cheek',head,5)
 tube(trace(s*A([.31,.49,.66]),A([153.42,153.52,153.6]),.036),[.006,.061,.01],'lip',head,7,3,Y)
 # ears and asymmetric drop
 a1=L(0,2*pi,27);ep=A([s*8.47,-1.69,155.16]);U=A([s*.66,.76,0]);N=cross(U,Z)*s
 disk(ep,U,Z*1.59,1.19,.85,'shade',head,24)
 ring(ep+N*.34,U,Z*1.61,1.02,.35,'skin',head,26)
 ring(ep+N*.51,U,Z*1.54,.58,.15,'skin',head,16,6,-1,3.5)
 ep=A([s*8.4,-2.1,153.5]);disk(ep,X,Z,.42,.5,'gold',head,16)
 ring(ep-Z*.87,X,Z,1,.128,'gold',head,20)
 if s>0:
  patch([ep+A([0,-.1,-1.8]),ep+A([.47,-.1,-2.76]),ep+A([0,-.1,-4.3]),ep+A([-.47,-.1,-2.76])],'teal',head)
# mouth has separate corners for expression
for s in [1,-1]:bone('Smile'+side(s),head,[2*s,-9,151.9])
def smile(x,y,z):return W(head,'Smile'+side(x),ramp(abs(x),.7,2.33))
t=L(-1,1,37);x=t*2.15;z=151.49+.33*t*t+.089*t
for k,off,wid,depth in [('lip',.11,.155,.055),('coral',-.155,.194,.045),('lip2',0,.066,.133)]:
 tube(trace(x,z+off*(1-t*t),depth),.007+wid*(1-t*t)**.6,k,smile,8,1,Y,.55)
tube(trace(A([-.71,-.37,.14]),A([151.24,151.21,151.23]),.173),[.012,.055,.011],'milk',head,6,3,Y)
for xx,zz,r in [(5.9,155.75,.099),(.04,154.32,.12)]:disk(trace(xx,zz,.045),X,Z*.63,r,.055,'brow' if xx>1 else 'milk',head,12)
part='Bob'
loft([(149.45,0,5.1,7.76,4),(151,0,4.4,9.56,6.28),(155,0,3.7,10.02,7.95),(158,0,2.56,10.24,8.92),(161,0,1.48,10.24,9.82),(163,0,.4,10,10.87),(166,0,.46,8.84,9.58),(169,0,.39,6.5,7.4),(170.7,0,.5,3.5,4),(171.3,0,.2,.62,.96)],'hair',head,48)
for s in [1,-1]:bone('Bob'+side(s),head,[9*s,0,157],[10*s,0,148])
bone('Fringe',head,[0,-9,164],[0,-11,159])
def hw(x,y,z):return W(head,'Bob'+side(x),ramp(z,157,147)*.83)
def fw(x,y,z):return W(head,'Fringe',ramp(z,165,158)*.67)
def lock(p,r,ref,k='wave',w=hw,d=.4,n=12):
 tube(p,r,k,w,n,3,ref,d,uv=True)
for j,ang in enumerate(L(53,307,21)):
 a=math.radians(ang);e=A([math.sin(a),-math.cos(a),0]);u=cross(Z,e);z=147.3+1.9*cos(j*2.35);dx=1.25*sin(j*1.7)
 l=[(1.4,170.25,0),(5.1,169.35,.35),(9,165.5,.7),(10.25,159.6,.5),(10.38,154.6,0),(10.57,z+3.25,dx),(12.18+1.6*cos(j*1.4),z,dx*1.7)]
 lock([e*r+u*b+Z*h+Y*.68 for r,h,b in l],[1.1,2.11,2.28,2.07,1.87,1.19,.028],e,'wave' if j%3 else 'lock',hw,.46)
 if j%2:
  lock([e*(r+.72)+u*(b-1.45)+Z*(h-.53)+Y*.68 for r,h,b in l[2:]],[.06,.62,.47,.42,.016],e,'lock',hw,.5,8)
for s in (1,-1):
 def swept(coords,width,d=.4,k='wave'):
  lock(A(coords)*[s,1,1],width,[.53*s,-.88,0],k,hw,d,14)
 swept([(2,-3,170.1),(7,-5,167.4),(9,-5,163),(9.8,-4.6,158),(10,-4.8,153),(10.6,-4.7,150),(13.6,-4.1,149)],[1.2,2,2.05,1.88,1.65,1.31,.017])
 swept([(5,-5,167.9),(8.23,-7.19,162.35),(8.42,-6.35,157.1),(8.53,-5.9,153.4),(7.6,-6.3,150.55),(6.06,-6.9,149.18)],[1.1,1.86,1.33,1.22,.68,.018],.47,'lock')
 swept([(9.5,-6,160),(9.39,-6.66,154),(9.6,-5.6,151),(8.77,-4.37,147.4)],[.46,.91,.84,.021],.42)
 swept([(7.96,-7,160),(7.32,-7.4,156),(7.59,-6.82,153),(6.5,-6.6,151.4)],[.25,.19,.22,.006],.43,'silk')
def bang(path,r,d=.37,k='wave'):lock(path,r,[0,-1,.07],k,fw,d,16)
bang([(2,1,170.9),(.75,-5,169.4),(-2,-8.7,166.55),(-4.4,-10,163.65),(-6.87,-8.76,161.38),(-10.7,-6.1,159.4)],[1.29,3.22,3.38,2.89,1.79,.03],.48)
bang([(2,-3,170.3),(1.46,-7.45,167.7),(-.6,-10.07,164.44),(-2.55,-11.06,161.7),(-4.48,-10.53,159.94),(-8.24,-9.48,159.81)],[1.4,2.43,2.42,2,1.02,.019],.46,'lock')
bang([(2,-4.6,169),(1,-8.76,166.4),(-.24,-10.71,163.84),(-.64,-11.41,160.88),(-.18,-11.42,157.9)],[1.01,1.57,1.2,.7,.015],.5)
bang([(1.86,-2,170.78),(3.82,-6,168.4),(5.82,-8.62,165),(7.26,-8.24,162.77),(10.16,-6.75,160.73)],[1.55,3.14,2.48,1.67,.017],.52)
bang([(1.95,-3,170.6),(2,-8,167.4),(2.7,-10.33,164.3),(3.9,-10.34,162.44),(5.8,-9.74,161.2)],[.83,1.83,1.28,.86,.014],.56,'lock')
bang([(1.88,-4,169.6),(.83,-10.72,165.1),(.97,-11.66,162),(1.99,-11.24,160.33)],[.4,.54,.37,.015],.56)
bang([(1.2,0,171.2),(-.83,-1,172.3),(-3.4,-1,172.18),(-5.5,-1,171.17)],[.15,.335,.26,.007])
# double perforated enamel grips, inset dark stock
for i in range(2):
 c=A([7.85+.54*i,-9.58+.74*i,164.34-1.65*i]);U=unit(A([1,.74,-.39]));V=unit(cross([.59,-.81,.15],U));N=cross(U,V)
 def bar(co,u,v,a,b,h,k):patch([co+u*a+v*b,co-u*a+v*b,co-u*a-v*b,co+u*a-v*b],k,head,h,N)
 bar(c,U,V,3.36,.656,.177,'red');bar(c+N*.178,U,V,3.29,.56,.123,'peel')
 for j in range(-2,3):bar(c+N*.308+U*(j*1.21),U,V,.376,.335,.012,'ink')
 for j in [-1,1]:disk(c+N*.329+U*j*3.06,U,V,.127,.04,'gold',head,10)

