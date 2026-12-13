# cut facing, lapel, top pocket, storm flap
arm='Arm'+a;hand='Hand'+a;fore='Fore'+a;thigh='Thigh'+a
M=A([s,1,1])
def seam(ps,t,col,w=trunk,n=7):tube(A(ps)*M,t,col,w,n,1,X)
def button(co,r,col,w=trunk,u=X,v=Z):disk(A(co)*M,u,v,r,.28,col,w,16)
edge=q[:,0]-Y*.11
tube(edge,.176,'blue',coat,7,1,X)
for j,k in [(1,'sand'),(12,'cream')]:
 tube(q[:,j]*[1.01,1.01,1],.121,k,coat,7,1,X)
for j,k in [(1,'blue'),(0,'red')]:
 tube(q[j]*[1.012,1.019,1],.185,k,coat,7,1,Z)
grid(np.stack([q[:,0],q[:,0]*[.93,.92,1]]),'sand',coat,False,False,s>0)
grid(np.stack([q[0],q[0]*[.8,.78,1]]),'blue',coat,False,False,s<0)
def panel(left,right,col,wt=trunk,ts=.173):
 u=A(left)*M;v=A(right)*M
 g=np.stack([u,(u+v)*.5-Y*.32,v],1)
 grid(g,col,wt,False,False,s<0)
 grid(g+Y*.29,'sand',wt,False,False,s>0)
 for e in [u,v,g[0],g[-1]]:tube(e,ts,'cream',wt,7,1)
panel([(5,-13.21,119),(5.4,-14.11,125),(5.9,-11.82,131),(5.76,-9.32,136),(4.9,-6.06,142.34)],[(5.2,-13.28,119),(10.9,-11.78,127.8),(9.24,-10.58,130.3),(14,-7.19,135.16),(6.4,-4.65,142.56)],'milk')
seam([(5.02,-13.54,119),(10.98,-12.01,127.8),(9.4,-10.93,130.27),(14,-7.33,135.16),(6.37,-4.82,142.67)],.206,'denim')
seam([(5.61,-13.36,121.03),(10.14,-12.39,127.61)],.119,'peel')
button([8.8,-12.75,127.5],.61,'gold')
for i in range(3):button([6.25,-12.83+.67*i,116-3.32*i],.437,'blue',coat)
for i,k in [(10,'peel'),(12.5,'blue')]:
 tube([su+(i-1.2)*dr,su+(i+1.2)*dr],[6.63,6.63],k,arm,26,1,Y)
for i in (1.9,4.72):tube([el+dr*i,el+dr*(i+.34)],6.885,'teal' if i<3 else 'cream',armw,28,1,Y)
disk([10.9*s,-9.48,134.64],X,Z,1.23,1.34,'blue',trunk,20)
button((10.9,-10.26,134.64),.87,'gold')
button((10.9,-10.46,134.64),.47,'peel')
# Fold over the high collar to close the shoulder opening.
top=q[-1]
inside=top.copy();inside[:,0]*=.59;inside[:,1]*=.62;inside[:,2]-=1.64
grid([top,inside],'cream',trunk,False,False,s<0)
tube(top,.204,'milk',trunk,8,1,Z)

# belt loops and tailored cuff, side piping
def wt(x,y,z):return W(thigh,'Hips',ramp(z,81,96))
for z0,r1,r2,col in [(75.8,9.31,11.15,'denim'),(76.35,9.39,11.23,'cream'),(78.85,9.36,11.03,'ink')]:
 loft([(z0,9.26*s,-.4,r1,r2),(z0+(3 if col=='denim' else .31),9.21*s,-.36,r1-.09,r2-.13)],col,thigh,36,1,powr=.81)
for d,col,width in [(-1.14,'peel',.58),(.25,'cream',.16)]:
 seam([(18.44,d,77),(18.05,d,84),(17.12,d+.45,91),(14.23,d+.36,98.9)],width,col,wt)
seam([(7.5,-9.76,98.87),(10,-10.55,94.12),(13,-10.11,91),(16.3,-7.9,89.85)],.23,'trim',wt)
button((10,-10.97,94.49),.389,'gold',wt)
patch(A([(7,-9.91,98),(8.87,-9,98),(8.68,-8.4,104),(6.84,-9.05,104)])*M,'denim','Hips',.31)
# shoes
for z0,r1,r2,col,ht in [(1.4,6.18,12.68,'peel',.62),(2.08,6.18,12.65,'cream',1.5),(3.56,6.04,12.53,'blue',.49)]:
 loft([(z0,12*s,-5.5,r1,r2),(z0+ht,12*s,-5.5,r1-.03,r2-.04)],col,foot,40,1,powr=.69)
for z0,col,ht in [(18,'blue',2),(19,'peel',2.6),(22,'blue',.84),(22.8,'trim',.55),(25.4,'milk',.47),(26.5,'peel',.61)]:
 sock=z0>=25
 loft([(z0+dz,12*s,(.55 if sock else .24),4.48 if sock else 5.77,4.89 if sock else 6.12) for dz in [0,ht]],col,('Shin'+a if sock else foot),30,1)
for i in range(9):
 yy=-14+i*2.24
 seam([(17.72-abs(4-i)**2*.058,yy,.36),(18.18-abs(4-i)**2*.063,yy,1.38)],.171,'ink',foot)
panel([(8.4,-13.4,8.8),(8.77,-9.89,11.54),(8.92,-6.16,15.2),(9.17,-5.01,18.73),(9.63,-5.64,23.36)],[(15.6,-13.4,8.8),(15.23,-9.89,11.54),(15.08,-6.16,15.2),(14.83,-5.01,18.73),(14.37,-5.64,23.36)],'blue',foot)
seam([(17.68,-11,5.9),(17.58,-7.4,7.5),(16.88,-3.2,12.1),(16.13,2.59,13.02),(14.65,4.65,10.9)],.62,'denim',foot)
seam([(17.77,-10.2,5.48),(17.4,-6.8,7.1),(16.98,-2.57,10.76),(16.52,1.96,11.22)],.29,'teal',foot)
disk([17.03*s,-.11,15.71],Y,Z,1.97,.89,'blue',foot,22)
disk([17.51*s,-.11,15.71],Y,Z,1.5,.17,'cream',foot,22)
disk([17.63*s,-.11,15.71],Y,Z,.94,.14,'peel',foot,22)
zs=[9.43,11.04,12.68,14.55,16.53,18.16]
ys=[-13.67,-11.13,-9.11,-7.41,-6.27,-5.86]
for i in range(5):
 for d in (-1,1):
  x0=12+3.18*d;x1=12-3.08*d
  button((x0,ys[i]+.2,zs[i]),.51,'gold',foot)
  seam([(x0,ys[i]-.2,zs[i]),(12,(ys[i]+ys[i+1])*.5-.68,zs[i]+.71+.31*d),(x1,ys[i+1],zs[i+1])],.232,'milk',foot,8)
patch(A([[9,-5.97,19],[15,-5.97,19],[15,-5.97,22.5],[9,-5.97,22.5]])*M,'peel',foot,.32)
for i in (-1,0,1):button((12+1.54*i,-6.38,20.89),.456,'ink',foot)
# palm, glove, jointed fingers
D=unit(wr-el);U=unit(cross(Y,D));V=cross(D,U)
# U points across, index toward forward so use V as spread
def hp(r,f,b):return wr+D*r+V*f+U*b*s
tube([hp(f,0,0) for f in [-2,0,2,4,6.4,7.66,8.21]],[2.8,2.62,2.54,2.48,2,1.73,1.26],'blue',hand,20,2,Y,1.45)
tube([wr-D*2.1,wr-D*1.67,wr+D*.65],[3.22,3.41,3.27],'black',hand,20,1,Y,1.19)
tube([wr-D,wr-D*.4],3.45,'peel',hand,20,1,Y,1.193)
for j,(nn,gap,length,radius) in enumerate([('Index',2.46,7.35,.831),('Middle',.86,7.93,.874),('Ring',-.86,7.33,.794),('Little',-2.43,5.86,.704),('Thumb',3.13,5.84,1.03)]):
 t=j==4
 def finger(b):
  if t:return hp(3.08+length*b,2.43+2.59*b,1.21+1.4*b)
  return hp(7.42-.32*abs(1-j)+length*b,gap*(1+.31*b),.25*b+.91*b*b+.25*(j-1)*b)
 kn=bone(nn+'1'+a,hand,finger(0),finger(.47));kn2=bone(nn+'2'+a,kn,finger(.47),finger(1))
 def fk(x,y,z):
  f=(A([x,y,z])-finger(0))@D/length
  return W(hand,kn,ramp(f,-.18,.17)) if f<.2 else W(kn,kn2,ramp(f,.33,.65))
 tube([finger(f) for f in [-.13,.09,.33,.51,.71,.87,.95,1]],A([1.17,1,.91,.94,.79,.8,.61,.16])*radius,'skin',fk,11,2,Y)
 tube([finger(f) for f in [-.21,.04,.19,.25]],A([1.12,1.07,1.02,.99])*radius,'black',fk,11,1,Y)
 tube([finger(f) for f in [.19,.23]],radius*1.056,'trim',fk,12,1,Y)
 tube([finger(f)-s*U*h*radius for f,h in [(.75,.77),(.86,.81),(.95,.62)]],[.32,.44,.25],'nail',kn2,8,2,U,.16)
if s==1:
 tube([el+D*f for f in [6.5,7.14,18,19]],[4.97,5,4.26,4.31],'blue',fore,24,1,Y)
 for h in [7.21,17.15]:tube([el+D*h,el+D*(h+1.43)],5.14 if h<9 else 4.6,'peel',fore,24,1,Y)

