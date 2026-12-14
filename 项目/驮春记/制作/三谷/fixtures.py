import valley as v
from trim import *
def insignia(name):
 if name=='ReturnBell':
  part('Timber')
  for k in [-1,1]:
   x=.671*k
   post((x,-.14,0),(x,2.24,0),.114,2)
   post((x,-.21,0),(x,.261,0),.197,27,9)
   beam((x,1.51,0),(0,2.23,0),.093,3)
   wrap((x,1.63,0),Y,.123)
  beam((-1.017,2.16,0),(1.017,2.16,0),.23,3)
  for k in [-1,1]:beam((0,2.701,0),(k*1.129,2.113,0),.63,15,.106)
  part('Bell')
  pipe([(0,2.125,0),(0,1.743,0),(0,1.628,0),(0,1.341,0),(0,1.236,0)],[.049,.091,.267,.31,.409],11,28)
  for y,w in [(1.246,.411),(1.31,.36),(1.52,.31),(1.709,.17)]:ring3((0,y,0),w,.024,7)
  oval((0,1.22,0),.089,2)
  post((0,1.19,0),(0,.58,0),.026,9)
  for j in range(9):post((0,.64,0),polar(j)*.091+Y*.31,.024,9,6)
  flower((0,1.423,-.302),.123,-Z,True)
 if name=='KeepsakeStand':
  part('Offering')
  for h,r,c in [(0,.648,25),(.161,.578,29),(.336,.429,2),(.47,.471,9),(.62,.523,3),(.739,.65,6),(.815,.643,5)]:
   post((0,h-.093,0),(0,h+.077,0),r,c,12)
  wrap((0,.38,0),Y,.468)
  oval((0,.912,0),(.643,.641,.071),9,24,8,rot(pi/2,X),.68)
  ring3((0,.949,0),.589,.02,11,n=29)
  for t in np.arange(8)*pi/4:
   flower(polar(t)*.465+Y*.631,.101,polar(t),True)
  for n in range(27):
   a=tau*n/27
   post(polar(a)*.56+Y*.959,polar(a+.122)*.56+Y*.959,.011,13,5)
  part('Beacon')
  for s in [-1,1]:
   pipe([(s*.51,.2,.35),(s*.62,1.03,.41),(s*.79,2.16,.51),(s*.43,2.65,.46),(0,2.79,.45)],[.083,.069,.049,.029,.018],4,8,smooth=True)
   for h in np.arange(1.51,2.22,.134):
    flower((s*(.727-.5*(h-1.52)**2),h,.423),.128,-Z)
  lantern((.736,1.911,.377),.374)
 if name=='SpringFont':
  part('RootChalice')
  for h,w,c in [(-.04,1.43,25),(.161,1.28,27),(.32,1.02,11),(.412,.95,15),(.581,.812,7)]:
   post((0,h-.1,0),(0,h+.127,0),w,c,28)
  for n in range(12):
   a=tau*n/12
   pipe([Y*.31+polar(a)*1.16,Y*.762+polar(a+.381)*.86,Y*.98+polar(a+.91)*.571],[.112,.114,.064],3,9,smooth=True)
   oval(Y*.913+polar(a)*.586,(.274,.135,.537),45+n%3,12,6,rot(-a+pi/2)@rot(-.368,X))
  part('Vein/Heart')
  oval((0,1.61,0),(.34,.34,.56),11,30,16,rot(pi/2,X))
  for j in range(6):
   t=j*tau/6
   pipe([Y*1.084,polar(t)*.247+Y*1.19,polar(t)*.357+Y*1.59,polar(t)*.19+Y*2.066,Y*2.18],[.043,.046,.037,.026,.006],13,7,smooth=True)
  flower((0,1.681,-.337),.261,-Z,True)
  clay.job.keys['Pulse']=['Vein','y',3,.091]
def dryroot():
 part('Weathered')
 for j in [-1,1]:
  for n in range(3):
   p=V([j*1.66,0,-.6]);q=p+[.211*j,.56,-.116*n];t=p+[-.266*j,.97+.23*n,.19*n];f=p+[.11*j,1.18+.24*n,.44*n]
   pipe([p-Y*.261,q,t,f],[.311,.239,.11,.016],C([2,6]),11,smooth=True)
   pipe([p+Y*.41,[j*1.21,.133,-.67],[j*.848,.065,-1.178],[j*.642,.053,-1.94]],[.151,.087,.057,.009],2,7,smooth=True)
   flower(f,.102,-Z)
  wrap((j*1.766,.445,-.66),Y,.273,4,9)
 for rad in [.61,.71]:
  ring3((0,.069,-.887),rad,.027,11,Y)
 for t in np.arange(5)*tau/5:
  for s in [-1,1]:pipe([[0,.076,-.887],polar(t+s*.69)*.31+[0,.079,-.887],polar(t)*.563+[0,.078,-.887]],.021,12,6,smooth=True)
def flowerbridge(L):
 n=round(L/.33)
 part('Woven/Slats')
 for j in range(n):
  z=(j+.5)*L/n
  beam((-1.782,-.068,z),(1.782,-.068,z),L/n+.003,3+j%3,.142)
  for k in [-1,1]:
   oval((1.29*k,.018,z),(.048,.027,.047),11,6,4)
 part('Woven/Roots')
 for k in [-1,1]:
  for j in range(5):
   path=[]
   for t in np.linspace(-.04,1.04,29):
    x=1.494+.152*cos(t*17+j*1.257);y=(-.38 if j==0 else .13)+.14*sin(t*17+j*1.257)+.179*sin(t*pi)
    path.append((x*k,y,t*L))
   pipe(path,.117,2+(j%3),8)
  for t in np.linspace(0,1,19):
   p=V([k*1.54,.361+.169*sin(t*pi),t*L])
   oval(p-Y*.121,(.182,.154,.254),C([49,50,51]),7,4,rug=.124)
   flower(p,U(.128,.252),unit(Y-X*.47*k),True if t in [0,.5,1] else False)
  pipe([(k*1.25,-.55,-.48),(k*1.266,-.276,L*.33),(k*1.266,-.277,L*.72),(k*1.25,-.56,L+.48)],.21,2,10,smooth=True)
 part('Woven/Arc')
 for k in [-1,1]:
  def arm(t):return V([k*1.692,.31+.64*sin(t*pi),L*t])
  for w,c,h in [(.086,9,0),(.023,11,.081),(.039,8,-.201)]:
   pipe([arm(t)+Y*h for t in np.linspace(0,1,36)],w,c,9)
  for t in np.linspace(0,1,9):
   p=arm(t);post((p[0],-.21,p[2]),p+Y*.091,.065,2)
   oval(p+Y*.101,.101,11,8,5);flower(p-Z*.068-X*k*.061,.116,unit(-Z-X*k))
 part('Deck');face([(-1.52,.013,-.065),(-1.52,.013,L+.065),(1.52,.013,L+.065),(1.52,.013,-.065)],4)
 clay.job.node('Deck',mode='collider')
def fixture(name,fn):
 seed(384);j=start(name);fn()
 if name=='Watermill':
  j.node('Rotor',[0,2.6,0]);j.node('Thawed',active=False)
  j.keys['Stream']=['Rotor','spin',23,360]
  j.keys['Splash']=['Thawed/Foam','y',1.8,.098]
  j.hits+=[['Frame/Jetty',[0,-.21,-5.039],[6.8,.412,4.63]],['Frame/Bearing',[0,1.11,-1.551],[1.26,3.82,.821]]]
 if name in ['PaperHouse','Teahouse']:
  j.hits.append(['Framework/Floor',[0,-.238,-.231],[7.94,.48,7]])
  j.hits.append(['Framework/Brackets',[0,3.41,0],[8.77,.43,7.4]])
  for x in [-3.61,-1.21,1.21,3.61]:
   for z in [-2.6,2.6]:j.hits.append(['Framework/Stilts',[x,1.5,z],[.29,3,.29]])
  j.hits.append(['Framework/Floor',[0,.48,-2.969],[4.68,.948,1.07]])
  if name=='PaperHouse':
   for x in [-3.63,3.63]:j.hits.append(['Framework/Lattice',[x,1.5,0],[.22,3,5.2]])
   j.hits.append(['Framework/Back',[0,1.5,2.57],[7.2,3,.21]])
 if name=='StarPool':
  j.keys['Ripples']=['Spring/Ripples','turn',32,360]
  j.node('Spring',active=False);j.node('GrandApricot/Spring',active=False)
  j.hits.append(['GrandApricot/Bark',[0,2.5,3.25],[1.43,5.2,1.22]])
 if name in ['Watermill','PaperHouse','StarPool']:
  i=['Watermill','PaperHouse','StarPool'].index(name);v.init(i)
  v.spot=V([0.,0,0]);v.ang=0;v.focus=Y*2.7
  v.views(j,i);j.cam=j.cam[10:]
 if name=='Teahouse':j.cam=[['Stove',[1.7,2.11,-6.71],[.58,1.27,-3],44],['Tea',[7.4,4.86,-11.78],[0,2,0],48]]
 j.save()
if __name__=='__main__':
 for n,f in [('Watermill',mill),('PaperHouse',store),('StarPool',dial),('Teahouse',tea),('DryRoot',dryroot),('Bloom7',lambda:flowerbridge(7)),('Bloom8',lambda:flowerbridge(8))]:fixture(n,f)
 for n in ['ReturnBell','KeepsakeStand','SpringFont']:fixture(n,lambda:insignia(n))

