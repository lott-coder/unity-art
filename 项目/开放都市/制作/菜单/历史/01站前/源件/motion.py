from layout import *
# Anticipation / transfer / overshoot. All page pairs have authored variations.
pushL=[1115,752,2.04,-20,-25,8, 48,15,28, -21,-78,-72, -33,27,0, 30,59,10, -14,6]
takeL=[901,517,1.53,-43,-12,13, 76,64,69, -55,-108,-115, -68,39,4, 53,66,-37, -2,7]
flyL=[660,395,1.03,-38,6,12, 103,87,76, -84,-99,-94, -78,-19,11, 75,91,-53, -4,12]
swingR=[422,549,1.17,10,-18,-27, -37,-61,-73, 40,104,80, 41,5,-18, -67,-33,58, 81,89]
flyR=[783,386,1.01,33,-6,10, 58,112,101, -77,-64,-66, 88,-11,10, -40,-93,51, 166,154]
plant=[1163,493,1.32,-18,-27,21, -24,-74,-81, 69,63,45, -46,8,-3, 31,69,-35, 51,34]
dip=[1321,545,1.57,-61,-27,-4, -12,-35,-14, 88,60,71, -90,52,-6, 47,85,-61, -4,17]
def plus(l,**kwargs):
 m=l.copy()
 for key,v in kwargs.items():m['x y s b h t u v g a c z n m f p q j long short'.split().index(key)]=v
 return m
def peak(j,dir):
 if j==3:return plus(T0,x=110,y=696,b=-7,u=10,v=26,t=15,n=-12,m=27,long=9,short=24)
 if j==0:return plus(R0,x=1130+dir*23,y=866,s=2.82,b=13,h=-13,u=-12,v=-46,a=27,c=39,t=-31,long=-4,short=19)
 if j==1:return plus(D0,x=343,y=457,s=1.45,b=-30,h=-12,n=-104,m=31,p=44,q=96,v=52,a=-79,c=-109,long=-19,short=1)
 return plus(C0,x=1374,y=519,s=1.89,b=-60,h=-28,u=-22,v=-25,a=112,c=70,n=-84,m=37,p=58,q=83,t=14,long=-50,short=-21)
stories={
 (1,3):[plus(D0,x=357,y=478,n=-76,v=28,a=-63,c=-86),plus(D0,x=304,y=503,s=1.08,n=-59,m=-12,p=36,q=75,b=-32,u=61,v=29),plus(T0,x=207,y=603,s=.81,n=-36,m=-5,p=46,q=51,b=-32,u=66,v=18,a=-64,c=-93,h=-17,long=-18,short=-5),plus(T0,x=134,y=669,s=.62,b=-29,n=-47,m=22,p=31,q=32,u=35,v=28,h=-22,short=-10,long=-32)],
 (3,1):[plus(T0,x=103,y=704,b=-21,h=-26,n=-35,m=42,a=-22,c=-58),plus(T0,x=142,y=653,s=.69,n=-56,m=29,p=40,q=60,b=-32,u=48,v=-10,a=-37,c=-68),plus(D0,x=226,y=525,s=.94,n=-93,m=56,b=-27,u=71,v=25,t=33,a=-69,c=-144,long=19),plus(D0,x=339,y=450,s=1.12,b=-21,n=-83,m=22,p=63,q=97,t=15,a=-74,c=-138)],
 (0,1):[pushL,takeL,flyL,plus(D0,x=459,y=420,s=1.15,b=-36,u=92,v=80,n=-94,m=6,long=1)],
 (1,0):[plus(D0,x=358,y=498,b=-9,h=2,u=72,v=20,a=-26,c=-67,n=-51,m=-6,p=28,q=53,long=34),swingR,flyR,plus(R0,x=1004,y=574,s=1.73,b=21,h=2,u=8,v=30,a=-24,c=-29,n=62,m=16,p=-29,q=-64,long=107,short=83)],
 (0,2):[plus(pushL,x=1060,y=727,b=-27,u=40,h=-22),plus(takeL,x=826,y=508,n=-91,v=44),plus(flyL,x=740,y=421,s=1.17,b=-10,h=9,u=-6,v=-74,g=-72,a=71,c=96,z=89,n=-51,m=37,p=24,q=78,t=-27,long=39,short=54),plus(plant,x=1133,y=472,s=1.49,b=-38,u=-39,v=-28,g=-25,n=-87,m=20,p=60,q=85,long=-1,short=12)],
 (2,0):[dip,plus(takeL,x=1097,y=432,s=1.28,b=-37,u=-31,v=-43,a=103,c=70,h=3,n=-62,m=12,p=24,q=76,long=-33),plus(flyL,x=742,y=398,s=1.08,b=-13,h=6,n=-72,m=30,p=16,q=48,u=24,v=-24,a=-11,c=-72,t=-18,long=19),plus(R0,x=899,y=532,s=1.57,b=14,h=8,n=27,m=2,u=-54,v=-66,a=50,c=109,t=-15,long=67,short=79)],
 (1,2):[plus(D0,x=347,y=499,s=1.15,b=-16,h=-9,n=-77,m=23,p=46,q=67,u=68,v=51,a=-49,c=-68,long=23),plus(swingR,x=500,y=517,s=1.08,b=13,u=-41,v=-5,n=54,m=0,long=92),plus(flyR,x=823,y=403,s=.99,b=23,h=-13,t=-5,n=73,m=12,long=145,short=121),plus(plant,x=1190,y=464,s=1.45,b=-33,n=-65,m=23,u=-35,v=-28,a=89,c=88,long=22,short=34)],
 (2,1):[plus(dip,x=1363,y=537,t=9,a=102),plus(takeL,x=1177,y=474,s=1.42,b=-52,u=36,v=-12,g=4,n=-57,m=27,p=62,q=83,t=28,long=4),plus(flyL,x=871,y=392,s=1.06,h=1,u=78,v=40,n=-107,m=53,p=35,q=95,long=9),plus(D0,x=515,y=409,s=1.13,b=-35,u=99,v=88,n=-69,m=-20,p=75,q=83,long=4)]}
lengths={(1,3):.53,(3,1):.54,(0,1):.66,(1,0):.6,(0,2):.7,(2,0):.66,(1,2):.72,(2,1):.68}
def smooth(u):
 u=min(1,max(0,u));return u*u*(3-2*u)
def lerp(a,b,w):return tuple(x+(y-x)*w for x,y in zip(a,b))
@lru_cache(None)
def travel(i,j):return PchipInterpolator([0,.15,.30,.49,.70,.855,1],np.array([ends[i],*stories[i,j],peak(j,1 if j>0 or i==1 else -1),ends[j]]))
@lru_cache(None)
def base(i):return baseposes(i)
def sample(i,j,t):
 u=t/lengths.get((i,j),4)
 a=base(i); b=base(j); cycle=u*pi*2
 d=a.copy()
 if i==j:
  l=ends[i].copy()
  # feet and the extended palm stay planted
  sway=sin(cycle); drift=sin(2*cycle)
  if j==1:l[1]+=sway*6
  if j!=2:l[3]+=sway*1.35;l[6]+=sway*2;l[7]+=sway*3.4
  l[4]+=sway*2-drift*1.4;l[5]+=drift*6+sway*3
  l[9]+=sway*1.6;l[10]+=drift*2;l[18]+=sin(3*cycle)*4+drift*6;l[19]+=sway*9+drift*3
  d.update(buildpose(l))
  d['Express']=tuple(np.array(a['Express'])+[100*sway,-36.397*sway,0,0,0])
  d['Wind']=(32*sway,27+sin(cycle*2)*17,0,1,1)
 else:
  for k in ['LastSun','Viaduct','Skyline','Signal','Express','Switchback','Wind','Rush']:
   w=smooth((u-{'LastSun':.21,'Switchback':.12,'Signal':.25,'Rush':.3}.get(k,.17))/.59)
   v=list(lerp(a[k],b[k],w))
   if k in ('Rush','Switchback'):
    v[1]-=(340 if k=='Rush' else 151)*sin(pi*w)
    v[2]+=(15 if i==1 else -12)*sin(pi*w)
   if k=='Skyline':v[1]+=80*sin(pi*w)
   d[k]=tuple(v)
  d.update(buildpose(travel(i,j)(min(1.,u))))
 for page,n in enumerate(names[:3]):
  enter=(page==j and i!=j)
  leave=(page==i and i!=j)
  if enter:off=1-smooth((u-.37)/.4)
  elif leave:off=smooth((u-.07)/.31)
  else:off=0
  sgn=1 if page==1 else -1
  alpha=1 if page in (i,j) else 0
  if enter:alpha=smooth((u-.37)/.16)
  if leave:alpha=1-smooth((u-.18)/.2)
  if alpha==0 and not (enter or leave):off=1
  d[n]=(sgn*off*(440 if page!=0 else 600),-sgn*off*62,0,1,1,alpha)
  q=list(a['Big'+str(page)][:5])
  q[0]+=sgn*off*354;q[1]-=off*150
  d['Big'+str(page)]=(*q,alpha*[.60,.39,.23][page])
  items=[names[page]+'Headline']+[['StationTag','Resume'],['DistrictLines','Marker'],['Line0','Line1','Line2','Line3']][page]
  for k,id in enumerate(items):
   z=list(stageNodes[id].xy)
   s=off
   if enter:s=1-smooth((u-.34-k*.043)/.315)
   z[0]+=sgn*s*(167+k*43);z[1]+=s*(18+k*8)
   if k==0:z[2]+=s*16
   d[id]=tuple(z)
 if i==3 or j==3:
  fade=(1-smooth((u-.09)/.57)) if i==1 else (smooth((u-.12)/.57) if j==1 else 0)
  show=smooth((u-.23)/.63) if i==1 else (1-smooth((u-.04)/.48) if j==1 else 1)
 else:fade=1;show=0
 d['Scene']=(0,0,0,1,1,fade)
 if i==1 and j in (0,2):
  # The head turns through the nape on the rightward drive. Shoulder leads and the knot follows.
  turn=smooth((u-.15)/.15)*(1-smooth((u-.52)/.18))
  a,b,h,_,_=d['Glance']
  dx=turn*19
  w=1 if turn<.32 else (-1 if turn>.68 else 0)
  d['Glance']=(a+dx,b,h*(1-turn*2),w,1)
  d['Nape']=(a+dx,b,h*(1-turn*2),.72+.22*t,.93+.07*t)
  t=sin(pi*turn)
  d['Knot']=(a+dx+30-60*turn,b-23-11*t,d['Knot'][2]-10*t,1-2*turn,1)
  if .22<u<.62:
   d['Hood']=(6-37*turn,6,d['Hood'][2],1-.65*turn,1)
  if turn>0:
   # straps lift clear of the stride
   for key in ('Long','Short'):
    x,y,r,_,_=d[key]
    d[key]=(x-turn*65,y,r,1,1)
 d['Time']=(0,184*(1-show),0,1,1,show)
 return d
def clipname(i,j):return names[i]+('Idle' if i==j else 'To'+names[j])
def lineup():
 init()
 for i,j in stories:
  film=Image.new('RGB',(1200,450),I)
  for no,t in enumerate([0,.15,.30,.42,.55,.7,.855,1]):
   pic=render(compose(j,sample(i,j,t*lengths[i,j])),.1875)
   film.paste(pic,(no%4*300,no//4*170))
  film.crop((0,0,1200,340)).save(checks/(clipname(i,j)+'.png'))
if __name__=='__main__':lineup()

