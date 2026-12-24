"""Original StationPause plates. 1600×900, screen y goes down."""
from layout import *
lengths={(1,3):.44,(3,1):.48,(0,1):.49,(1,0):.47,(0,2):.52,(2,0):.50,(1,2):.51,(2,1):.48}
stories=routes
def clipname(i,j):return names[i]+('Idle' if i==j else 'To'+names[j])
def ss(t):
 x=max(0,min(1,t));return x*x*(3-2*x)
def between(t,a,b):return ss((t-a)/(b-a))
def v(x=0,y=0,a=0,k=1,z=None,alpha=None):
 return (x,y,a,k,k if z==None else z)+(() if alpha==None else (alpha,))
sky0={'Skyline':(-194,22,-3,1,1),'Signal':(475,78,-4,1.25,1.13),'Express':(357,85,-3,.81,.84),'Viaduct':(-156,70,-3,1,1),'Switchback':(-180,93,-3,1,1),'Rush':(-194,112,-3,1,1),'Pavement':(-90,84,-3,1,1)}
# The direction of each cut follows a different street or line of sight.
currents={(0,1):(1,-13,249),(1,0):(-1,-13,249),(1,2):(-1,17,-212),(2,1):(1,17,-212),(0,2):(-1,-11,10),(2,0):(1,-11,10),(1,3):(-1,3,0),(3,1):(1,3,0)}
@lru_cache(None)
def waterline():
 return PchipInterpolator([0,.14,.25,.32,.41,.505,.65,.79,1],[1580,1360,1126,722,0,-748,-1330,-1550,-1640])
def sample(i,j,t):
 u=min(1,t/lengths.get((i,j),5.6)); still=i==j
 timing=3 in (i,j)
 c=u*2*pi if still else 0;drift=sin(c);wind=sin(c*2)
 p=between(u,.12,.76) if not still else 0
 d={}
 def mix(x):return x[i]*(1-p)+x[j]*p
 shift=mix([0,-157,120,-157])
 snap=sin(p*pi) if not still else 0
 sign,angle,speed=currents.get((i,j),(1,0,0))
 d['Scene']=v(alpha=1-(between(u,.20,.59) if j==3 and i!=3 else 1-between(u,.15,.55) if i==3 and j!=3 else 1 if j==3 else 0))
 show=1 if still and i==3 else between(u,.38,.85) if j==3 else 1-between(u,.05,.46) if i==3 else 0
 d['Time']=v(0,211*(1-show),alpha=show)
 d['Veil']=v(alpha=mix([.03,.17,.12,.17])+.25*snap)
 d['LastSun']=v(mix([890,342,1080,342]),103+6*drift+45*snap,0,1+.4*snap)
 for key,m in sky0.items():
  x,y,a,k,l=m
  x+=shift*(1.0 if key not in ('Switchback','Rush','Pavement') else .44)
  if key=='Express':x+=164*drift;y-=8.6*drift
  if key=='Switchback':x+=59*wind;y+=4*drift
  if key=='Rush':x-=122*drift;y+=9*wind
  if key=='Pavement':x+=62*drift;y-=6*wind
  if key in ('Signal','Skyline'):x+=17*drift
  if key=='Signal':a+=wind*6+sign*23*snap
  if key in ('Switchback','Rush','Pavement'):a+=sign*6*snap
  d[key]=v(x,y+shift*-.052+snap*(118+sign*48),a,k,l)
 d['Wind']=v(8*drift,-21+32*wind,0,1.08)
 for q in range(3):
  life=(u+q*.318)%1 if still else q*.318
  ae=ss(life/.13)*(1-ss((life-.86)/.14))
  d['Air'+str(q)]=v(mix([636,82,756,82])+[0,211,604][q]+sign*snap*189+33*wind,869-1513*life-286*snap,12*drift-10,.98+q*.22,alpha=ae*mix([.95,.35,.77,.35]))
 # One unwarped still per page. Entire composition follows the passing surface.
 # No animated body parts, interpolated anatomy or overlapping character cels.
 end=not still and u>=.398
 dest=j if end else i
 dep=between(u,.11,.4) if not end else 1-between(u,.41,.77)
 cam=0 if still else (-1 if not end else 1)*sign*204*dep
 if timing:cam=0
 d['CenYe']=v(800,450+cam)
 for page,id in enumerate(stills):
  x0,y0,w,h=layoutArt[page]
  d[id]=v(x0+w*.5-800,y0+h*.5-450,alpha=float(dest==page))
 if timing:
  close=1 if still else between(u,.08,.75) if j==3 else 1-between(u,.16,.82)
  # Reframe the district print to leave the live city in view.
  d['Vault']=v(416.5-303.5*close-800,445+356*close+46*sin(pi*close)-450,0,1-.713*close,alpha=1)
 d['Nape']=v([-258,-409,393,0][dest]+14*drift,322-1302*u if still else 203-979*u,11+wind*7,1.3,alpha=(0 if timing else (.6*between(u,.01,.22)*(1-between(u,.86,1)) if still else .88*snap)))
 glint=between(u,.56,.74)*(1-between(u,.76,.95)) if not still else between(u,.1,.14)*(1-between(u,.14,.19))
 d['Glance']=v([975,668,910,74][dest]-800,[551,407,824,754][dest]-450,47*glint,.1+.58*glint,alpha=glint if not timing else 0)
 # Two short streaks of reflected light skim the sleeve and trouser contours.
 # The large travelling tide separates exposures and never covers tab selection.
 a=angle+sign*12*(u-.40)
 rise=sign*float(waterline()(u))
 centre=(u-.41)*speed
 crest=between(u,.185,.295)*(1-between(u,.535,.68)) if not still else 0
 d['Wash']=v(centre,rise-cam,a,1.21,1.22,crest if not timing else 0)
 for m,id in enumerate(['Halo','Interchange','Keys']):
  expose=between(u,.225,.326)*(1-between(u,.49,.604)) if not still and not timing and j==m else 0
  d[id]=v((u-.391)*sign*[1050,3040,1930][m],rise*.61-cam,a-sign*(u-.4)*22,1.26,.7+snap*.72,expose)
 tangent=angle*(1.1+.82*sin(pi*between(u,.15,.67)))
 d['NearSleeve']=v(centre*2-163*sign*dep,rise-cam-sign*(382 if timing else 578),tangent+4*sign,1.21,.39+snap*1.05,crest*(.6 if timing else 1))
 d['NearCargo']=v(centre*1.5, rise-cam+sign*(292 if timing else 503),tangent-3*sign,1.2,.49+snap*.64,crest*(.69 if timing else 1))
 wave=(.6+.22*wind if i==2 else 0) if still else (.8*between(u,.57,.71)-.2*between(u,.76,.95) if j==2 else .6*(1-between(u,0,.28)) if i==2 else 0)
 d['Ripple']=v(879,820+drift*3,0,(.97+drift*.1) if still else (.34+between(u,.56,.94)*.63),.41,wave)
 line=0 if still else between(u,.22,.53)*(1-between(u,.56,.84))
 d['Wake']=v(85+148*min(2,j),91,0,.17+.48*line,.42,0 if timing else line)
 # Direction pulses travel on the same three polylines as the printed map.
 paths=[[(357,390),(357,162),(357,60)],[(357,60),(357,46),(98,46),(67,77),(67,358),(99,390),(357,390)],[(357,390),(480,390),(679,322),(679,231),(481,162),(357,162)]]
 for m,id in enumerate(['Transit','Return','Overpass']):
  xy=np.asarray(paths[m]);progress=np.r_[0,np.cumsum(np.linalg.norm(np.diff(xy,axis=0),axis=1))]
  q=(u*2-m*.33)%1 if still and i==1 else 0
  x,y=[np.interp(progress[-1]*q,progress,k) for k in xy.T]
  d[id]=v(768+x,253+y,0,.62,alpha=between(q,0,.13)*(1-between(q,.82,.997)))
 # Page text is revealed downstream from the waterline, staggered by row.
 for page,name in enumerate(names[:3]):
  to=(j==page and not still);src=(i==page and not still)
  way=1 if page==1 else -1
  off=1-between(u,.405,.794) if to else between(u,.07,.35) if src else int(j!=page)
  alpha=between(u,.385,.73) if to else 1-between(u,.095,.295) if src else float(page==j)
  d[name]=v(way*off*230,-way*off*61,alpha=alpha)
  # Titles are reparented by StationPauseView before these clips start.
  # Keep focus on Tabs immediately. Reveal the large lettering only after outgoing text clears.
  tx,ty,*_=stageNodes[name+'Headline'].xy
  enter=1-between(u,.36,.68) if to else 0
  tip=sin(pi*between(u,.58,.82)) if to else 0
  d['Title'+str(page)]=v(tx+way*(62*enter-8*tip),ty+31*enter-3*tip,alpha=(between(u,.34,.54) if to else float(page==j)))
  for m,id in enumerate([['StationTag','Resume'],['DistrictLines','Adjust'],['Line0','Line1','Line2','Line3']][page]):
   z=list(stageNodes[id].xy)
   f=1-between(u,.405+m*.045,.78+m*.055) if to else off
   z[0]+=way*(f*(152+32*m)-(15*sin(pi*between(u,.69+m*.02,.92+m*.02)) if to else 0))
   z[1]+=f*(17+m*8)
   d[id]=tuple(z)
 return d
def proof():
 init()
 for i,name in enumerate(names):
  s=compose(i,sample(i,i,0));(here/(name+'.svg')).write_text(s,encoding='utf8')
  render(s,.7).save(checks/(name+'.png'))
 (here/'Clock.svg').write_text(compose(0,{},True),encoding='utf8')
if __name__=='__main__':proof()
