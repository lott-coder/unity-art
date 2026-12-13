part='Reel'
E=bones['Fore.L'][1];D=unit(bones['Hand.L'][1]-E);C=E+D*13.15
hub=bone('ReelBrace','Fore.L',C,C-Y*8.1);C=C-Y*8.1
rotor=bone('ReelSpin',hub,C,C-Y*3)
bone('ReelFace',hub,C-Y*4.34,C-Y*7.34)
bone('ChestPoint','Chest',[0,-15,123]);bone('SweepPoint','Shin.R',[-11,-6,34])
disk(C+Y*2.3,X,Z,4.78,4.58,'black',hub)
disk(C+Y*1.32,X,Z,5.89,1.17,'trim',hub)
for y,h,r,k in [(.73,.81,15.54,'blue'),(-.79,.85,15.68,'ink'),(-1.48,.39,16.1,'peel'),(-1.99,.34,15.91,'gold'),(-2.13,.44,14.93,'cream'),(-2.51,.17,13.66,'denim'),(-2.69,.14,12.69,'red')]:
 ring(C+Y*y,X,Z,r,h,k,rotor,72,8)
def wall(r,front,back,k,w):
 a=L(0,2*pi,73)[:,None];p=C+r*(cos(a)*X+sin(a)*Z)
 grid([p+back*Y,p+front*Y],k,w,False,False)
wall(15.86,-1.63,.89,'blue',rotor);wall(14.65,.81,-1.41,'ink',rotor)
for i in range(6):
 a=pi*i/3;u=cos(a)*X+sin(a)*Z;v=cross(-Y,u)
 def vec(phi):return (np.cos(phi)[:,None]*u+np.sin(phi)[:,None]*v)
 outer=np.concatenate([15.07*vec(L(-pi/6,pi/6,11)[:-1]),L(15.07,4.18,11)[:-1,None]*vec(A([pi/6])),4.18*vec(L(pi/6,-pi/6,11)[:-1]),L(4.18,15.07,11)[:-1,None]*vec(A([-pi/6]))])
 inner=9.01*u+3.03*vec(L(-pi/4,2*pi-pi/4,41)[:-1])
 for yy,col,rv in [(-2.27,'milk',False),(-1.72,'sand',True),(.46,'trim',False),(1.01,'blue',True)]:
  grid([C+Y*yy+outer,C+Y*yy+inner],col,rotor,True,False,rv)
 for yy in [-2.06,.75]:
  grid([C+Y*(yy-.32)+inner,C+Y*(yy+.33)+inner],'red',rotor,True,False)
  ring(C+9.01*u+Y*(yy-.24),u,v,3.1,.177,'gold' if yy<0 else 'light',rotor,28,6)
 disk(C+u*12.08+v*4.19-2.33*Y,u,v,.53,.26,'blue',rotor,12)
 disk(C+u*12.08+v*4.19-2.48*Y,u,v,.22,.145,'gold',rotor,10)
 ring(C-Y*2.56,u,v,13.86,.29,'glow' if i%2 else 'peel',rotor,10,6,-.174,.174)
 for j in range(-3,4):
  theta=j*pi/21;h=u*cos(theta)+v*sin(theta);t=cross(-Y,h);pt=C+h*14.63-Y*2.54
  patch([pt+t*.52+h*.28,pt-t*.52+h*.28,pt-t*.52-h*.28,pt+t*.52-h*.28],'blue',rotor,.06)
for y,r,d,c in [(0,5.01,5.13,'blue'),(-2.43,4.59,.84,'peel'),(-2.97,3.55,.5,'gold'),(-3.33,3.16,.74,'ink'),(-3.76,2.51,.45,'deep'),(-4.04,1.9,.45,'glow')]:
 disk(C+Y*y,X,Z,r,d,c,rotor,36)
disk(C-4.36*Y+X*.86+Z*.86,X,Z,.54,.16,'white',rotor,14)
for s in [-1,1]:
 ring(C-Y*3.8,X*s,Z*s,2.8,.18,'teal',rotor,10,6,.4,2)

for j in range(3):
 ring(C+Y*1.12,X,Z,13.46,.32,'teal' if j else 'peel',rotor,21,6,2*pi*j/3+.17,2*pi*(j+1)/3-.17)
for i in range(6):
 a=2*pi*(i+.5)/6
 disk(C+Y*1.13+11.94*(cos(a)*X+sin(a)*Z),X,Z,.53,.27,'gold',rotor,12)

