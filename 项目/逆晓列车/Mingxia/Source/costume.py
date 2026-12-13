part='Inspector'
# Tapered underlayer and short double-breasted jacket
loft([(83,0,.65,13,8),(88,0,.77,15.6,10.97),(94,0,.84,15.1,10.12),(101,0,0,12.34,8.76),(107,0,0,11.44,8.26),(114,0,.2,12.04,8.57),(120,0,-.52,13.26,9.11),(126,0,-1.53,14.2,10.62),(131,0,-.9,14.66,9.92),(135,0,0,15.12,7.86),(138,0,0,12.11,5.67),(140,0,.2,5.34,4.7)],'night',trunk,36,3)
def coatfx(x,y,z,a):
 f=.4*sin(10*a+z*.28)*sm((125-z)/24)+.24*sin(z*1.5+3*a)*exp(-((z-111)/5)**2)
 return x+sin(a)*f,y-cos(a)*f,z
coat=[(102,0,.06,13.52,9.95),(104,0,.09,13.3,9.7),(107,0,.02,12.29,9.44),(110,0,-.27,12.83,9.54),(114,0,-.18,13.31,9.77),(119,0,-.45,14.09,10.01),(124,0,-1.4,15.19,11.33),(128,0,-1.53,15.48,11.56),(133,0,-.49,16.53,9.54),(135.7,0,0,16.98,8.74),(138.12,0,0,13.74,6.49),(139.7,0,0,7.52,5.22)]
bone('Hem',(0,9,98),'Hips')
def jacket(s):
 rows=[]
 for z,x,y,rx,ry in profile(coat,3):
  cut=.21+.29*sm((z-115)/21)
  rows.append([coatfx(s*rx*sin(a),y-ry*cos(a),z,s*a) for a in [cut+(pi+.012-cut)*j/24 for j in range(25)]])
 grid(rows,'coat',trunk,False,False,s<0)
 wire([row[0] for row in rows],.235,'gold',trunk,1)
 wire([row[1] for row in rows],.12,'fold',trunk,1)
 for i in (4,6):
  wire([row[i] for row in rows[:26]],.08,'silver',trunk,1)
for s,d in sides:
 jacket(s)
 # lapel, back vent and shoulder tabs
 patch([(s*x,y,z) for x,y,z in [(3.4,-13.28,123.1),(5.28,-12.62,128),(6.74,-9.46,135),(5.82,-6.74,138.6),(11.76,-6.75,136.58),(9.76,-9.8,133.81),(11.45,-10.36,132.7)]],'silk',trunk,.54)
 wire([(s*x,y,z) for x,y,z in [(11.76,-6.81,136.68),(9.76,-9.88,133.81),(11.45,-10.44,132.7),(3.4,-13.33,123.11)]],.22,'navy',trunk,1)
 wire([(s*5.96,-8.61,136.2),(s*5.09,-12.85,128.62),(s*3.5,-13.42,123.3)],[.64,.46,.18],'orange',trunk)
 for j,(y,z) in enumerate([(-13.13,125.6),(-10.55,119.24),(-9.38,112.86),(-9.52,106.61)]):
  gem((s*5.78,y,z),(.63,.39,.64),'metal',trunk)
  gem((s*5.78,y-.25,z+.1),(.48,.29,.44),'sun',trunk)
 tube([(s*7.18,-3.33,139.24),(s*11,-3.67,138.72),(s*16.92,-3.2,136.64),(s*19.55,-3,134.63)],[(1.13,.67),(1.61,.87),(1.83,.84),(1.21,.54)],'navy','Chest',10,2,(0,0,1))
 wire([(s*8.39,-3.33,140.02),(s*11,-3.67,139.57),(s*16.92,-3.2,137.49),(s*19.55,-3,135.17)],.21,'gold','Chest')
 # flared tails with saffron lining
 rows=[];back=[];hem=[];rail=[]
 for i in range(17):
  t=i/16;left=[];right=[]
  for j in range(27):
   a=.54+j*2.53/26+.05*t
   f=(.81*sin(8*a+1.5*t)+.35*sin(15*a-3*t))*t**1.7
   z=103-t*(18+9*sin(a*.68)**2+4*cos(a-2.65)-4*sm((a-2.67)/.4))
   rx=13.19+8.66*t+1.07*sin(t*pi)+f;ry=10.22+6.27*t+f
   y=2.2*t*t+2.86*t**4*sm((a-1.3)/.8)
   left.append((s*rx*sin(a),y-ry*cos(a),z))
   right.append((s*(rx-.47)*sin(a),y-(ry-.47)*cos(a),z-.28))
  rows.append(left);back.append(right)
 def skirt(x,y,z,t):
  b=sm((97-z)/22)*(.19+.73*sm((7-y)/16))
  return around('Hips','Hem',sm((98-z)/18)) if y>6 else around('Hips','Thigh_'+d,b)
 grid(rows,lambda t,j:'navy' if .82<t<.92 else 'coat',skirt,False,False,s>0)
 grid(back,'orange',skirt,False,False,s<0)
 for arr in ([row[0] for row in rows],[row[-1] for row in rows],rows[-1],rows[-4]):
  wire(arr,.219,'gold',skirt,1)
 for k in [4,19]:wire([row[k] for row in rows],.135,'fold',skirt,1)
 for j in [0,1]:
  i=22-j*2;wire([row[i] for row in rows[1:-3]],.153,'navy',skirt,1)
# uniform braid & badge
for i in range(2):
 wire([(5.47,-13.31,125.63),(10.26,-10.4,123.26-i*1.03),(14.06,-6.02,124.44-i*.93),(17,-4.41,130.77)],.18,'gold','Chest')
patch([(-5.32,-13.31,126),(-9.73,-11.34,126.7),(-9.91,-11.57,128.66),(-5.42,-13.48,128.33)],'navy','Chest')
for j in range(3):wire([(-5.95-j*.97,-13.41+j*.44,126.65),(-6.55-j*.97,-13.28+j*.44,127.79)],.195,'sun','Chest')
wire([(0,-10.36,104),(0,-9.37,111),(0,-10.5,119),(0,-12.9,126),(0,-11,131)],.185,'metal',trunk)
# Sunburst on back yoke
for s,d in sides:
 wire([(s*.07,10.51,115.41),(s*6.52,9.25,120.68),(s*13.19,6.28,128.54),(s*17,3.17,135.23)],.54,'navy',trunk)
 wire([(s*.07,10.83,116.79),(s*6.52,9.5,122.01),(s*13.19,6.48,129.93)],.19,'gold',trunk)
for r,mat in [(5.08,'gold'),(4.17,'navy'),(2.85,'gold')]:
 wire([(r*sin(a),10.39-.018*(r*sin(a))**2,126+r*cos(a)) for a in [i*tau/32 for i in range(33)]],.35,mat,trunk,1)
patch([(0,10.73,132.39),(1.42,10.73,126.08),(0,10.73,118.2),(-1.42,10.73,126.08)],'red',trunk)
# belt and ticket pouch
loft([(97.48,0,.21,14.78,10.97),(98,0,.21,15.11,11.01),(101.45,0,.09,14.27,10.71),(102.71,0,.09,14.15,10.65)],'hide','Hips',40)
for z in [98.16,102.46]:ellipse(0,.19,z,15.14 if z<100 else 14.17,11.07 if z<100 else 10.66,.18,'metal','Hips')
patch([(-2.99,-11.27,98.01),(2.99,-11.27,98.01),(3.26,-11.27,102.44),(-3.26,-11.27,102.44)],'gold','Hips',.84)
patch([(-2.29,-11.45,98.72),(2.29,-11.45,98.72),(2.42,-11.45,101.8),(-2.42,-11.45,101.8)],'night','Hips')
wire([(-.84,-11.7,99.3),(0,-11.7,101.31),(.84,-11.7,99.3)],.281,'sun','Hips',1)
part='Punchbag'
loft([(87.33,-13.94,-7.88,3.62,2.97),(88.66,-13.94,-7.88,5,3.86),(96.7,-13.56,-7.87,5.11,3.71),(98.15,-13.56,-7.87,4.68,3.59)],'tan','Hips',24,2,None,.5)
loft([(93.68,-13.73,-8,5.21,4.05),(94.43,-13.73,-8.16,5.31,4.02),(98.53,-13.57,-7.72,5.21,3.97),(99.33,-13.33,-7.7,4.03,3.39)],'hide','Hips',24,2,None,.49)
wire([(-18,-11.63,94.16),(-13.74,-12.31,94.2),(-9.33,-11.63,94.22)],.15,'sun','Hips')
for j in [0,1]:
 x=-16.1+j*5
 wire([(x,-11.62,89.77),(x,-12.32,94.14),(x,-12.18,97.7),(x,-9.42,99.31),(x,-6.2,99.81)],(.62,.18),'metal','Hips')
 gem((x,-12.26,92.96),(.67,.32,.64),'sun','Hips')
for j in range(2):
 x=-16+j*2
 patch([(x,-9.33,98),(x+3,-9.33,98),(x+2.7,-9.55,101.52+j),(x-.48,-9.55,101.14+j)],'coat','Hips')
# scarf collar and twin flights
part='Signal'
def drape(x,y,z,a):return x,y,z-1.72*cos(a)+.7*sin(a*2+.36*z)
loft([(136.81,0,0,7.64,6.5),(138.3,0,0,10.43,9.91),(140.6,0,0,9.72,8.97),(142.11,0,0,8.76,8.48),(143.9,0,0,8.64,7.24),(145,0,0,7.58,6.57)],'red','Chest',40,3,drape)
for z,rx,ry,m in [(137.88,10,9.38,'wine'),(139.5,10.43,9.71,'rose'),(142.51,8.98,8.35,'wine'),(144.79,7.84,6.91,'rose')]:
 tube([drape(rx*sin(a),-ry*cos(a),z,a) for a in [i*tau/42 for i in range(43)]],(.41,.57),m,'Chest',7,1,(0,0,1))
for s,d in sides:
 w=chain('Silk'+d,[(125,138),(112,126)])
 path=profile([(s*2.6,7,141,4.4),(s*8,12,139.5,5.22),(s*12,21,133,4.42),(s*15,27,125,4.86),(s*21,35,118,5.01),(s*27,37,111-5*s,4.24),(s*29,43,102-7*s,4.62),(s*34,47,97-7*s,4.05)],4)
 rows=[]
 for i,(x,y,z,r) in enumerate(path):
  a=i*.226+s
  rows.append([(x+s*u*r*cos(.6*sin(a)),y+u*r*sin(a)*.6+.47*cos(u*pi),z+u*r*.63+max(0,1-abs(u))*4.01*sm((i-24)/4)) for u in [j/4-1 for j in range(9)]])
 def scarf(t,j):return 'gold' if .827<t<.864 or .75<t<.787 else 'wine' if j in [0,7] else 'rose' if j==2 else 'red'
 grid(rows,scarf,w,False,False,s<0)
 grid([[(x,y+.29,z) for x,y,z in r] for r in rows],scarf,w,False,False,s>0)
 for j in [0,-1]:wire([r[j] for r in rows],.168,'rose',w,1)
 wire(rows[-1],.159,'gold',w,1)
