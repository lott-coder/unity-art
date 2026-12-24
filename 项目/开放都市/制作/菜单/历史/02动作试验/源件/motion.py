from layout import *
lengths={(1,3):.52,(3,1):.56,(0,1):.57,(1,0):.55,(0,2):.59,(2,0):.63,(1,2):.61,(2,1):.53}
stories=routes
def clipname(i,j):return names[i]+('Idle' if i==j else 'To'+names[j])
def ss(t):
 x=max(0,min(1,t));return x*x*(3-2*x)
def between(t,a,b):return ss((t-a)/(b-a))
def v(x=0,y=0,a=0,k=1,z=None,alpha=None):
 return (x,y,a,k,k if z==None else z)+(() if alpha==None else (alpha,))
sky0={'Skyline':(-194,22,-3,1,1),'Signal':(475,78,-4,1.25,1.13),'Express':(357,85,-3,.81,.84),'Viaduct':(-156,70,-3,1,1),'Switchback':(-180,93,-3,1,1),'Rush':(-194,112,-3,1,1),'Pavement':(-90,84,-3,1,1)}
# maintain true perspective; camera framing scales are design pixels per cm.
travel={
 (0,1):[(1342,221,7.6),(929,420,4.5),(533,505,4.9)],
 (1,0):[(390,519,5.8),(704,368,4.6),(1069,246,7.4)],
 (1,2):[(416,397,5.1),(764,292,4.05),(1100,476,5.4)],
 (2,1):[(1144,514,6.8),(878,379,4.55),(495,443,5.4)],
 (0,2):[(1215,263,7.65),(754,349,4.46),(973,504,5.6)],
 (2,0):[(1006,558,6.65),(742,408,4.53),(1105,267,7.6)],
 (1,3):[(294,497,4.2),(183,578,3.58),(131,684,2.07)],
 (3,1):[(116,668,2.3),(161,489,3.15),(290,442,4.7)]}
mag=[10.5,4.79,7.46,1.5]
@lru_cache(None)
def rootmove(i,j):
 a=marks[i];b=marks[j];sign=1 if i==1 or i==3 else -1
 return PchipInterpolator([0,.105,.234,.45,.63,.80,.88,1.0],np.array([[*a,mag[i]],[a[0]-sign*26,a[1]+21,mag[i]*1.035],*travel[i,j],[*b,mag[j]],[b[0]+sign*12,b[1]+7,mag[j]*1.017],[*b,mag[j]]]))
def pressure(f,bone):
 d=keyframes[f]['bones']; key=d[bone[0]];end=d[bone[1]]
 return degrees(atan2(end[1]-key[1],end[0]-key[0]))
def sample(i,j,t):
 u=min(1,t/lengths.get((i,j),5.6)); still=i==j
 c=u*2*pi if still else 0;drift=sin(c);wind=sin(c*2)
 p=between(u,.09,.78) if not still else 0
 d={}
 def mix(x):return x[i]*(1-p)+x[j]*p
 shift=mix([0,-157,120,-157])
 # At rest the reflected streets drift, then tilt away in the whip
 snap=sin(p*pi) if not still else 0
 dir=-1 if i in (0,2) else 1
 d['Scene']=v(alpha=1-(between(u,.095,.58) if j==3 and i!=3 else 1-between(u,.10,.58) if i==3 and j!=3 else 1 if j==3 else 0))
 d['Time']=v(0,166,alpha=0)
 show=1 if still and i==3 else between(u,.31,.8) if j==3 else 1-between(u,.02,.48) if i==3 else 0
 d['Time']=v(0,166*(1-show),alpha=show)
 d['Veil']=v(alpha=mix([.00,.19,.10,.19])+.34*snap)
 d['LastSun']=v(mix([874,302,1024,302]),101+7*drift+44*snap,0,1+.4*snap)
 for key,m in sky0.items():
  x,y,a,k,l=m
  x+=shift*(1.0 if key not in ('Switchback','Rush','Pavement') else .44)
  if key=='Express':x+=140*drift;y-=7.35*drift
  if key=='Switchback':x+=39*wind;y+=4*drift
  if key=='Rush':x-=98*drift;y+=9*wind
  if key=='Pavement':x+=28*drift;y-=4*wind
  if key in ('Signal','Skyline'):x+=10*drift
  if key=='Signal':a+=wind*4+dir*22*snap
  if key in ('Switchback','Rush','Pavement'):a+=dir*5*snap
  d[key]=v(x,y+shift*-.052+snap*73,a,k,l)
 d['Wind']=v(8*drift,-21+37*wind,0,1.08)
 for q in range(3):
  life=(u+q*.318)%1 if still else q*.318
  ae=ss(life/.13)*(1-ss((life-.86)/.14))
  d['Air'+str(q)]=v(mix([665,139,822,139])+[66,204,582][q]+dir*snap*255+24*wind,799-1260*life-260*snap,15*drift-10,.91+q*.15,alpha=(.22+.5*ae) if q!=0 else ae*.84)
 if still:x,y=marks[j];k=mag[j]
 else:x,y,k=rootmove(i,j)(u)
 if still and i!=2:x+=drift*5;y+=wind*5
 d['CenYe']=v(x,y)
 r=max(0,min(1,(u-.105)/.675))
 frame='DT14' if i==j==3 else 'RD00' if still else codes[i]+codes[j]+f'{round(14*r):02d}'
 d['_frame']=frame
 meta=keyframes[frame];rad=meta['r']
 active=(i==3 if still else ((u>=.125 or i==3) and (u<.776 or j==3)))
 weight=sin(pi*r)
 def point(key):
  q=meta['bones'][key];return (q[0]*k,q[1]*k)
 # true 3D baked cel and projected drawing accents
 d['Nape']=v(meta['center'][0]*k,meta['center'][1]*k,0,rad*k/304,alpha=float(active))
 d['NearSleeve']=v(*point('Hand.L'),pressure(frame,('Upper.L','Hand.L'))+22,.78*weight+.1,alpha=.76*weight)
 d['NearCargo']=v(*point('Shin.R'),pressure(frame,('Thigh.R','Shin.R'))-11,.6*weight+.1,alpha=.79*weight)
 d['Glance']=v(*point('Head'),pressure(frame,('Chest','Head')),.37+.42*weight,alpha=.68*weight)
 d['Spray']=v(-182+drift*20,-344-242*weight,11+.6*wind,1.16,alpha=.44*weight)
 for page,id in enumerate(stills):
  aa=float((i==j==page) or (i!=j and ((i==page and u<.125) or (j==page and u>=.776))))
  x0,y0,w,h,*_=layoutArt[page];px,py=marks[page]
  # Pose-to-pose contact: the close shot sits on the matching 3D trajectory.
  tilt=0 if still else (-7*between(u,0,.139) if page==i else 5*(1-between(u,.76,.91)))
  d[id]=v(x0+w/2*1-px,y0+h/2-py,tilt+drift*[1.05,1.6,0][page],1 if still else (1+.06*between(u,0,.12) if page==i else 1+.035*(1-between(u,.78,.95))),alpha=aa)
 hit=0 if still else between(u,.62,.773)*(1-between(u,.778,.951))
 d['Flare']=v(800+dir*(u-.74)*3020,418+snap*100,dir*-21,1.8,.42+hit*.87,hit*.87)
 d['Ripple']=v(mix([1042,348,890,348]),mix([824,761,867,761])-18+drift*3,0,(.91+drift*.09) if still else (.37+between(u,.71,.98)*.66),.55, (.64+.19*wind if i==2 else 0) if still else (.5*between(u,.69,.91) if j==2 else 0))
 for page,name in enumerate(names[:3]):
  dest=(j==page and not still);src=(i==page and not still)
  sign=1 if page==1 else -1
  off=1-between(u,.37,.8) if dest else between(u,.065,.32) if src else int(j!=page)
  alpha=between(u,.37,.60) if dest else 1-between(u,.135,.293) if src else float(page==j)
  d[name]=v(sign*off*403,-sign*off*76,alpha=alpha)
  for m,id in enumerate([name+'Headline']+[['StationTag','Resume'],['DistrictLines','Marker'],['Line0','Line1','Line2','Line3']][page]):
   z=list(stageNodes[id].xy)
   f=1-between(u,.41+m*.041,.735+m*.041) if dest else off
   z[0]+=sign*f*(176+36*m);z[1]+=f*(16+m*8)
   d[id]=tuple(z)
 return d
def proof():
 init()
 for i,name in enumerate(names):
  s=compose(i,sample(i,i,0));(here/(name+'.svg')).write_text(s,encoding='utf8')
  render(s,.7).save(checks/(name+'.png'))
if __name__=='__main__':proof()

