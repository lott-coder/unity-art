from nave import *
def weir():
 node('Pump')
 for j in [-1,1]:
  x=19+4.41*j
  pier(x,1.97,111.03,.871,12.54,2)
  needle(x,14.48,111.13,.85,4.54,1)
  block('Iron',(x-j*.73,9.4,111.5),(.41,15.8,1.22))
  rod('Gold',(x,8.32,110.27),(x,13.64,110.27),.16)
  for i in range(4):rod('Gold',(x,8.4+i*1.52,109.92),(x,8.4+i*1.52,110.44),.228,8)
  pennant(x+j*1.42,13.62,110.7,1.96,5.31,180)
  funerary_lamp((x,9,109.66),True,1.89)
  block('Wall',(x,8.48,109.77),(.89,.96,.85))
  point((x,10.05,109),2.14,6.75)
  for a in [-.67,.67]:block('Gold',(x+a,14.5,110.41),(.17,.76,.37))
  rod('Gold',(19+j*3,12.69,111.51),(19+j*3,14.62,111.51),.108)
 arch(19,14.22,111.32,3.59,4.98,.91,2,'Pale',12,2)
 star((19,16.27,110.24),1.68,12,'Gold',.081,2)
 block('Wall',(19,14.33,111.32),(10.72,.82,1.47))
 block('Iron',(19,8.45,109.95),(2.64,.91,.77))
 for i in [-1,1]:
  x=19+i*1.27
  pier(x,8,110.19,.263,2.71,2)
  cluster(x,8.07,109.44,11,1.13)
 block('Dark',(19,9.49,110.17),(2.58,2.57,.51))
 rod('Gold',(19,9.46,109.52),(19,9.46,110.27),.496,16)
 point((19,10.36,107.8),3.14,6.24)
 node('Sluice')
 for i in range(13):
  x=19+(i-6)*.543
  block('Dock',(x,9.22,111.04),(.523,8.36,.33))
  block('Iron',(x,9.22,110.79),(.14,8.34,.23))
  for h in [5.17,6.74,8.17,9.48,11,12.34]:
   rod('Gold',(x,h,110.46),(x,h,110.66),.089,7)
 for h in [5.17,6.74,8.17,9.48,11,12.34]:
  block('Iron',(19,h,111.07),(7.07,.28,1.01))
  block('Gold',(19,h-.095,110.54),(7.07,.039,.08))
 for j in [-1,1]:
  chain((19+3.23*j,8,110.38),(19+3.23*j,14.04,110.38),0,.138)
  beam('Gold',(19+3.1*j,8.32,110.54),(19+.41*j,12.19,110.54),.117)
 # bronze lip and visible drain apertures above the open threshold
 block('Gold',(19,5.11,110.42),(7.07,.16,.23))
 node('Pump')
 for x in (16.57,21.43):
  block('Iron',(x,7.34,110.52),(2.15,1.35,.54))
  block('Pale',(x,7.93,110.28),(2.17,.18,.32))
  point((x,8.66,112.34),2.85,6.8,(.36,.8,.95))
  for k in [-1,1]:
   rod('Gold',(x+k*.91,7.6,110.22),(x+k*.91,8.71,110.22),.072)
  chain((x-.91,8.65,110.22),(x+.91,8.65,110.22),.31,.095)
 node('Wheel',(19,9.53,109.27))
 for r,m,w in [(1.16,'Gold',.079),(1.07,'Iron',.077),(.954,'Gold',.036),(.34,'Gold',.047)]:hoop(m,(0,0,0),r,w,Z,48,8)
 turn('Bell',(0,0,0),[(-.51,.02),(-.42,.159),(-.33,.26),(-.14,.308),(-.111,.41),(.34,.43)],32,Z)
 for i in range(12):
  with move(axis=Z,d=i*30):
   rod('Gold',(0,.25,0),(0,1.12,0),.064,7)
   rod('Iron',(0,1.12,.08),(0,1.12,-.227),.088,8)
   orb('Gold',(0,1.12,-.241),(.093,.093,.052),9,5)
   if i%3==0:rod('Gold',(0,1.12,0),(0,1.41,0),.066,8,.099)
 node('Winch')
 x=11;z=106.39
 block('Iron',(x,13.47,z),(1.06,.52,7.64))
 chain((x,13.74,z-3.74),(x,17,z),.146,.16)
 # see the warning bell from both approaches
 chain((x,13.42,103.54),(x,12.34,103.54),0,.177)
 hoop('Gold',(x,12.26,103.54),.26,.07,Z)
 node('Herald',(x,12.16,103.54))
 with move(axis=Y,d=-18,m=rot(Y,-18)*.88):bell()
def river():
 scales['Soaked']=4
 node('Tide',(0,5.11,0))
 x,z=np.meshgrid(np.linspace(-21,32,124),np.linspace(76,159,222))
 w=np.sin(x*3.7+np.sin(z*1.74))*.021+np.cos(5.93*z+.72*np.sin(3*x))*.013+np.sin(2.1*z+.8*np.sin(x))*.019
 # world space UVs make it possible to paint the shoal transition as one continuous sheet
 grid('Water',np.stack([x,w,z],2),np.stack([(x+21)/53,(z-76)/83],2),flip=True)
 node('Wake',(0,5.11,0),active=False)
 for k in range(5):
  t=np.linspace(-3.98,3.98,116)
  z=95.14+k*2.39+.21*np.sin(.74*t+k)+.065*np.sin(4.21*t+k*16)+.038*np.cos(t*9+2*k)
  y=.038+.019*np.cos(17*t)
  p=np.stack([t,y,z],1)
  for a in range(4):
   i=2+a*28
   pts=p[i:i+24]
   tube('Foam',pts,np.sin(np.linspace(.1,pi-.1,len(pts)))*.014,5)
   for b in range(4):
    v=pts[2+b*5]
    orb('Foam',v+[0,rnd(-.04,.05),rnd(-.22,.22)],(.1,.012,.046),6,4)
 for x in [-3.7,3.7]:
  for z in [94.8,105.3]:
   phi=np.linspace(.31,2.72,21)
   for f in [1,1.26]:
    pts=np.stack([x-.47*np.sin(phi)*f*np.sign(x),np.full_like(phi,.041),z+.61*np.cos(phi)*f],1)
    tube('Foam',pts,.015,5)
