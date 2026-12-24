# Written in design pixels, top left origin, positive y down.
from layout import *
lengths={(1,3):.59,(3,1):.62,(0,1):.74,(1,0):.72,(0,2):.68,(2,0):.71,(1,2):.73,(2,1):.75}
stories=routes
def clipname(i,j):return names[i]+('Idle' if i==j else 'To'+names[j])
def ss(t):
 x=max(0,min(1,t));return x*x*(3-2*x)
def between(t,a,b):return ss((t-a)/(b-a))
def v(x=0,y=0,a=0,k=1,z=None,alpha=None):
 return (x,y,a,k,k if z==None else z)+(() if alpha==None else (alpha,))
sky0={'Skyline':(-194,22,-3,1,1),'Signal':(475,78,-4,1.25,1.13),'Express':(357,85,-3,.81,.84),'Viaduct':(-156,70,-3,1,1),'Switchback':(-180,93,-3,1,1),'Rush':(-194,112,-3,1,1),'Pavement':(-90,84,-3,1,1)}
# The camera holds its focus on the waterline when the sky turns.
def sample(i,j,t):
 u=max(0,min(1,t/lengths.get((i,j),8.4))); still=i==j
 timing=3 in (i,j)
 c=u*2*pi if still else 0;drift=sin(c);wind=sin(c*2)
 p=between(u,.072,.943) if not still else 0
 d={}
 def mix(x):return x[i]*(1-p)+x[j]*p
 snap=sin(p*pi) if not still else 0
 sign=1 if i==1 or (i==2 and j==0) else -1
 # Horizon rotates around the reader, with a lateral correction so the railway crosses the centre.
 a=mix([0,182,8,182])
 if {i,j}=={0,2}:a+=sign*34*snap
 dy=mix([0,-202,4,-202])
 if {i,j}=={0,2}:dy+= (56-208*sign)*snap
 d['Orbit']=v(800-332*sin(radians(a))*snap,450+dy+sign*119*snap,a,1+.07*snap)
 show=1 if still and i==3 else between(u,.22,.82) if j==3 else 1-between(u,.05,.55) if i==3 else 0
 d['Scene']=v(alpha=1-(between(u,.10,.69) if j==3 and i!=3 else 1-between(u,.11,.63) if i==3 and j!=3 else 1 if j==3 else 0))
 d['Time']=v(0,142*(1-show),alpha=show)
 d['Veil']=v(alpha=mix([.02,.15,.075,.15])+.11*snap)
 d['BlueHour']=v(alpha=mix([0,1,0,1])*(1-snap*.84))
 d['LastSun']=v(mix([890,1048,1208,1048]),111+7*drift+12*snap,0,mix([1.0,1.4,1.16,1.4])+.13*snap)
 shift=mix([0,-52,72,-52])
 for key,m in sky0.items():
  x,y,ang,k,l=m
  x+=shift*(1 if key not in ('Switchback','Rush','Pavement') else .45)
  if key=='Express':x+=138*drift;y-=7.23*drift
  if key=='Switchback':x+=40*wind;y+=4*drift
  if key=='Rush':x-=92*drift;y+=5*wind
  if key=='Pavement':x+=50*drift;y-=6*wind
  if key in ('Signal','Skyline'):x+=16*drift
  if key=='Signal':ang+=wind*4+sign*9*snap
  if key in ('Switchback','Rush','Pavement'):ang+=sign*3*snap
  d[key]=v(x,y+shift*-.052,ang,k,l)
 d['Wind']=v(15*drift,-21+28*wind,0,1.03)
 for q in range(3):
  life=(u+q*.318)%1 if still else q*.318+.24*p
  ae=ss(life/.15)*(1-ss((life-.83)/.17))
  d['Air'+str(q)]=v(mix([611,70,663,70])+[0,190,621][q]+sign*snap*157+37*wind,828-1390*life-175*snap,11*drift-10,.86+q*.14,alpha=ae*mix([.86,.37,.71,.37]))
 # With no foreground wipe, exchange drawings just beyond the frame.
 # Each exit continues the counter-motion of the next plate.
 dest=j if u>=.37 else i
 cam=0 if still or timing else sign*225*sin(pi*between(u,.04,.93))
 d['CenYe']=v(800,450+cam)
 for m,id in enumerate(stills):
  x0,y0,w,h=layoutArt[m]
  active=m==dest
  dx=dy=0
  if not timing and not still:
   if m==i:
    s=between(u,.005,.36)
    dy=sign*(1105*s-cam*sign*s)
    dx=sign*[48,62,-66][m]*s
   elif m==j:
    s=(1-max(0,min(1,(u-.353)/.647)))**3
    dy=-sign*1174*s-cam*(1-.076*sin(pi*s))
    dx=sign*[-57,-85,79][m]*s
  dy+=(-8*wind if m==0 else 12*drift if m==2 else 0)
  d[id]=v(x0+w*.5-800+dx,y0+h*.5-450+dy,alpha=float(active))
 if timing:
  close=1 if still else between(u,.045,.806) if j==3 else 1-between(u,.13,.87)
  d['Stroll']=v(381-267*close-800,447+276*close-450,0,1-.56*close,alpha=1)
 # Local reflections, never solid supers over the face.
 d['Nape']=v(mix([-186,-602,407,-602])+24*drift,286-1132*u if still else 143-783*u,11+wind*7,1.08,alpha=(0 if timing else (.57*between(u,.04,.24)*(1-between(u,.82,1)) if still else .69*snap)))
 glint=between(u,.55,.77)*(1-between(u,.77,.97)) if not still else between(u,.13,.18)*(1-between(u,.18,.26))
 d['Glance']=v(mix([727,548,1151,548])-800,mix([651,425,767,425])-450,29*glint,.03+.24*glint,alpha=.8*glint if not timing else 0)
 for idx,name in enumerate(('NearSleeve','NearCargo')):
  b=1 if idx else -1
  air=(u+.43*idx)%1 if still else .16+.67*p
  amp=.57*between(air,0,.17)*(1-between(air,.78,.99)) if still else .36*snap
  d[name]=v(mix([-46,-453,137,-453])+b*298+27*wind+126*sign*snap,389-943*air-cam,16*drift+b*52*snap, (.38 if idx else .21)+.13*snap,alpha=amp if not timing else 0)
 strength=mix([0,.78,.39,.0])
 d['Ripple']=v(mix([1030,470,1159,470]),mix([794,776,798,776])+drift*4,0,mix([.85,.55,.93,.55])+.057*drift,.39+.035*wind,strength*(.92+wind*.08)*(1-snap))
 line=0 if still else between(u,.03,.34)*(1-between(u,.45,.81))
 d['Wake']=v(89+148*min(2,j),89,0,.18+.31*line,.29,0 if timing else .81*line)

 # Direction pulses travel on the same three polylines as the printed map.
 paths=[[(357,390),(357,162),(357,60)],[(357,60),(357,46),(98,46),(67,77),(67,358),(99,390),(357,390)],[(357,390),(480,390),(679,322),(679,231),(481,162),(357,162)]]
 for m,id in enumerate(['Transit','Return','Overpass']):
  xy=np.asarray(paths[m]);progress=np.r_[0,np.cumsum(np.linalg.norm(np.diff(xy,axis=0),axis=1))]
  q=(u-m*.33)%1 if still and i==1 else 0
  x,y=[np.interp(progress[-1]*q,progress,k) for k in xy.T]
  d[id]=v(768+x,253+y,0,.62,alpha=between(q,0,.13)*(1-between(q,.82,.997)))
 # Page text is revealed downstream from the waterline, staggered by row.
 for page,name in enumerate(names[:3]):
  to=(j==page and not still);src=(i==page and not still)
  way=1 if page==1 else -1
  off=1-between(u,.36,.808) if to else between(u,.07,.35) if src else int(j!=page)
  alpha=between(u,.318,.734) if to else 1-between(u,.095,.295) if src else float(page==j)
  d[name]=v(way*off*74,-way*off*48,alpha=alpha)
  # Titles are reparented by StationPauseView before these clips start.
  # Keep focus on Tabs immediately. Reveal the large lettering only after outgoing text clears.
  tx,ty,*_=stageNodes[name+'Headline'].xy
  enter=1-between(u,.37,.8) if to else 0
  tip=sin(pi*between(u,.58,.82)) if to else 0
  d['Title'+str(page)]=v(tx+way*(40*enter-2*tip),ty+31*enter-3*tip,alpha=(between(u,.31,.57) if to else float(page==j)))
  for m,id in enumerate([['StationTag','Resume'],['DistrictLines','Adjust'],['Line0','Line1','Line2','Line3']][page]):
   z=list(stageNodes[id].xy)
   f=1-between(u,.405+m*.045,.78+m*.055) if to else off
   z[0]+=way*(f*(59+18*m)-(4*sin(pi*between(u,.69+m*.02,.92+m*.02)) if to else 0))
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
