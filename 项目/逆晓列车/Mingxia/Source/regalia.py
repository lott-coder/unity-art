part='Pass'
W='Ticket'
# stiff, gold-foiled station coupon in the gloved pinch
def stub(ul,vl,ur,vr,y,m):
 patch([(-23+u,-5+y,73+v) for u,v in [(ul,vl),(ur,vl),(ur,vr),(ul,vr)]],m,W,.044)
stub(-4.3,-2.38,4.3,2.38,0,'coat')
for sign in [-1,1]:
 y=.12*sign
 stub(-4.3,1.23,4.3,2.38,y,'orange')
 stub(-4.3,-2.39,4.3,-1.84,y,'navy')
 stub(-3.74,-.88,-2.14,.73,y,'gold')
 for i in range(3):stub(-1.52,.35-i*.53,2.4-i*.45,.57-i*.53,y,'navy')
 for i in range(5):stub(2.91+i*.21,-1.13,3+i*.21,.76,y,'night')
def radial(a,r,y=0):return (r*sin(a),y,r*cos(a))
def hoop(r,t,y,m,w,start=0,end=tau,n=48):
 tube([radial(mix(start,end,i/n),r,y) for i in range(n+1)],t,m,w,8,1)
def arcband(r1,r2,th,a0,a1,col,w,n=24,dy=0):
 rows=[]
 for i in range(n+1):
  u=i/n;a=mix(a0,a1,u);lo=r1(u) if callable(r1) else r1;hi=r2(u) if callable(r2) else r2
  b=min(.43,(hi-lo)*.23);h=min(th,(hi-lo)*.46)
  rows.append([radial(a,r,dy+y) for r,y in [(lo,h*.57),(lo+b,h),(hi-b,h),(hi,h*.51),(hi,-h*.51),(hi-b,-h),(lo+b,-h),(lo,-h*.57)]])
 grid(rows,col,w)
for s,d in sides:
 W=part='Arc_'+d
 # Open, stepped crescent of glass; swept double fins
 low=lambda t:25.91-9.78*sin(pi*t)**1.63
 high=lambda t:26.28+1.08*sin(pi*t)
 arcband(low,high,1.45,-2.19,2.19,lambda t,j:['ice','aqua','ice','ice','ice','aqua','ice','cy'][j],W,54)
 arcband(lambda t:18.91-4.72*sin(pi*t)**1.59,lambda t:19.32+1.75*sin(pi*t),2.02,-1.36,1.36,lambda t,j:'navy' if j in (1,5) else 'gold',W,38)
 for q in [-1,1]:
  hoop(25,.29,q*1.54,'ice',W,-1.63,1.63)
  hoop(18.33,.36,q*2.03,'gold',W,-.94,.94)
  patch([radial(a,r,q*2.28) for a,r in [(0,24),(.29,18.12),(0,11.25),(-.29,18.12)]],'gold',W,.32)
  patch([radial(a,r,q*2.77) for a,r in [(0,22),(.17,18.12),(0,13.45),(-.17,18.12)]],'cy',W,.22)
  gem(radial(0,18,q*3.05),(1.62,.63,2.77),'ice',W)
  arcband(lambda t:22-2.23*sin(pi*t),lambda t:22.11+1.05*sin(t*pi),.91,q*1.76,q*2.75,'ice',W,16)
  hoop(22.03,.43,0,'cy',W,q*1.42,q*2.56,16)
  for j in range(3):arcband(20.83,24.47,1.67,q*(.49+.122*j),q*(.54+.122*j),'gold',W,3)
W=part='SunWheel'
arcband(24.03,33.07,3.02,0,tau,lambda t,j:'gold' if j in [0,2,4,6] else 'metal' if j in [3,7] else 'wine',W,64)
arcband(13,23.63,1.06,0,tau,lambda t,j:'gold' if j in [0,2,4,6] else 'night',W,64)
for j in range(12):
 a=j*pi/6
 arcband(26,35.5 if j%3 else 37.5,3.57,a-.208,a+.208,lambda t,j:'sun' if j in (0,2,4,6) else 'gold',W,5)
 arcband(29,37,2.96,a+.224,a+.3,'amber',W,3)
 arcband(11.3 if j%3 else 7.94,21.25,1.64,a-.047,a+.047,'core' if j%3==0 else 'sun',W,2)
 for k in range(1,5):arcband(19.62,21.24,1.36,a+k*tau/60-.013,a+k*tau/60+.013,'gold',W,1)
 for q in [-1,1]:
  patch([radial(a+da,r,q*3.68) for da,r in [(0,35.31),(.126,30.53),(0,26.62),(-.126,30.53)]],'metal',W,.14)
  gem(radial(a,30.91,q*3.93),(1.17,.58,1.21),'core',W,8)
for q in [-1,1]:
 for r,th,m,y in [(12.97,.63,'gold',1.22),(23.91,1.32,'amber',2.11),(33.97,.37,'ruby',3.59),(26.77,.4,'sun',3.65),(5.75,.82,'amber',.65)]:hoop(r,th,y*q,m,W)
 for a,r in [(-1.04,13.84),(.47,18.43)]:
  patch([radial(a+da,rr,q*2.11) for da,rr in [(0,r),(.21,5.72),(0,.41),(-.21,5.72)]],'sun',W,.35)
gem((0,0,0),(4.55,3.92,4.55),'gold',W,24)
gem((0,0,0),(3.42,4.63,3.42),'core',W,24)

