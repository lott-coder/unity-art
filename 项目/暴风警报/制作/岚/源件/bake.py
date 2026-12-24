from motion import *
import studio as S
def effect():
 S.category='Wake'
 # Each rib is driven by the present or an earlier physical edge, in chronological order.
 ribs=11
 tracks=[bone('Trace%02d'%i,(0,0,-i*28)) for i in range(ribs)]
 for j, (u,w,d,th,col,alpha,start,end) in enumerate([
  (.22,1.,0,.0,'0CECEB',103,0,10),(.38,.982,-.006,0,'05829A',122,1,10),
  (.88,1.,.002,0,'A0FFFF',163,0,10),(.969,.994,.014,0,'FAFFF9',248,0,9),
  (.69,.73,.023,0,'8BFFF2',188,1,8),(.43,.61,-.049,0,'00BCDA',103,2,9),
  (.73,.88,-.028,0,'00F9FF',165,1,9),(.57,.98,.046,0,'7CFFF6',163,0,7),
  (.70,.97,.058,0,'FFFFFF',206,1,6),(.93,.952,-.062,0,'ACFFFF',224,1,8),
  (.33,.85,.008,0,'F6FFFF',186,0,4),(.38,.87,-.014,0,'3FEAF3',174,1,6)]):
  pts=[];fs=[];ws=[];cl=[]
  for i in range(start,end+1):
   t=(i-start)/(end-start);a=u+(w-u)*(t**1.3)*(.88 if j<5 else 1)
   y=d*(1+sin(t*3.14159));width=(.008 if j>4 else .001)
   if j>4:a=w-(w-u)*(1-t)**.71
   for k in (0,1):
    x=mix(a,w-.001,k) if j<=4 else a+(k-.5)*width*2.7*(1-t)
    pts.append((x*1000,(y+width*k+(.009 if j==0 else 0))*1000,-28*i+j*.15))
    ws.append({tracks[i]:1});cl.append(rgb(col)+[int(alpha*(1-t)**.6)])
   n=len(pts)
   if i!=start:fs.append([n-4,n-3,n-1,n-2])
  geo(tracks[0],pts,fs,'000000',1,ws);parts['Wake'][2][-len(cl):]=cl
 # lock: paired brackets, compass needle, light between guard and ferrule
 bone('Latch')
 for a in [0,90,180,270]:
  r=rz(a+27)
  plate('Latch',[r@v(4,0,0),r@v(31,5,0),r@v(75 if a%180==0 else 53,0,0),r@v(25,-4,0)],snow,5)
 for a in range(0,360,45):
  pts=[rz(a+x)@v(rad,0,0) for x,rad in [(0,35),(6,41),(32,41),(31,36)]]
  plate('Latch',pts,sun,5)
 for i in range(8):
  r=rz(i*45);plate('Latch',[r@v(0,0,0),r@v(14,0,0),r@v(11,11,0)],foam,5)
 # additional below/above-edge pressure strokes, keyed with the active end of a kick or strike
 bone('Rush')
 for i in range(11):
  y=(-1)**i*(15+7*i);l=178+i*11;offset=-(i%3)*17
  pts=[(offset,y*.41,2),(offset-l*.3,y*.94,2),(-l,y,2),(offset-l*.23,y*.7,2)]
  plate('Rush',pts,snow if i%3==0 else cyan if i%3==1 else sea,4.4 if i%2 else 3.8)
 # cross frame override for all clips, including interrupted poses
 for name,frames in clips.items():
  start,stop,kind=hits.get(name,(-60,-50,''))
  if kind=='push':start,stop=stop+6,stop+7
  for f,P in enumerate(frames):
   for tag in tracks+['Rush','Latch']:P[tag]=(v(0,0,0),I,v(0,0,0))
   if (name=='Full' and 0<=f<9) or (name=='Charge' and f>=35):
    sg,rs=P['Saya'];a=(f if name=='Full' else f-36)
    strength=(1-a/9)**.8*(1 if a>=0 else .35)
    P['Latch']=(sg+rs@v(-16,0,43),rz(a*5),np.full(3,strength))
   if not start-1<=f<=stop+2:continue
   iscut=kind in ('edge','full')
   def point(frame):
    p=frames[min(len(frames)-1,max(frame,0))]
    if iscut:
     g,r=p['Grip'];return g+r@v(55,0,0),g+r@v(1075,18,0)
    if kind=='foot':
     x,r=p['BootL'][:2];q=x+r@v(0,-26,96)
    elif kind=='push':q=p['Saya'][0]
    else:
     x,r=p['Grip'];q=x-r@X*152
    return q-X*186,q
   last=min(f,stop)
   if iscut and (f>=start or not name.startswith(('F','Q','Tap'))):
    length=3.0 if kind=='full' else 2.68
    # edge window always ends on the visible blade. Let only older marks thin out after stop.
    for i,tag in enumerate(tracks):
     u=i/(ribs-1);frame=max(start-(1 if name.startswith(('F','Q','Tap')) else 2),last-u*length)
     k=int(frame);a,b=point(k);c,d=point(k+1)
     pos=mix(a,c,frame-k);tip=mix(b,d,frame-k);axis=unit(tip-pos);tip=pos+axis*1020.16
     rr=orient(unit(np.cross(Z,axis)),Z) if abs(axis[2])<.999 else I
     zaxis=unit(np.cross(axis,rr[:,1]));rr=np.stack([axis,rr[:,1],zaxis],1)
     size=np.linalg.norm(tip-pos)/1000
     spread=(1 if kind=='full' else .44)*(1.0 if f<=stop else .42)
     # Blade-plane is nearly edge-on to the camera in iai, flare behind the steel
     if name.startswith(('F','Q','Tap','MP','B')):
      pos=pos+Y*(sin(u*pi)*(-114 if kind=='full' else -59)+18*u)
     if f>stop:
      k=(f-stop)/3;pos=mix(pos,tip,k);size*=1-k
     P[tag]=(pos-5*Z,rr,v(size,spread,1))
   if not iscut or (kind=='full' and f>=start):
    a,q=point(f);_,old=point(f-1)
    d=q-old
    theta=math.degrees(math.atan2(d[1],max(68,d[0]))) if f<=start and not iscut else (-34 if name.startswith('J') else 1)
    m=(1 if f<=start+1 else max(0,1-(f-start-1)/3))*(.82 if not iscut else 1.28)
    P['Rush']=(q+Z*5,rz(theta),v(m,m,1))
def export():
 data=packed()
 p,n,c,ids,w,fs,part=data;nn=list(rest);sc=v(1,1,-1)
 def array(name,a):np.ascontiguousarray(a).tofile(cache/name)
 array('p',p.astype('f'));array('n',n.astype('f'));array('tri',fs.astype('i'));array('c',c)
 array('b',ids.astype('i'));array('w',w.astype('f'));array('groups',np.array([list(parts).index(k) for k in part],np.int32))
 idx=part[fs[:,0]]=='Wake'
 print(len(p),len(fs),'vfx',idx.sum())
 # precision controls for Unity's native clip assets
 meta=dict(parts=list(parts),bones=nn,rest=[rest[k][0].tolist() for k in nn],body=len(fs)-int(idx.sum()),info=info,hits=hits,loops=list(loops))
 streams=[]
 for name,frames in clips.items():
  frames=[frames[0] if i==len(frames)-1 and name in loops else frame for i,frame in enumerate(frames)]
  out=[]
  for f,P in enumerate(frames):
   vals=[]
   for j,k in enumerate(nn):
    a,r,*scale=P[k];r=r@rest[k][1].T
    quat=Rot.from_matrix(r).as_quat()
    if f and np.dot(quat,out[-1][j][3:7])<0:quat=-quat
    vals.append(np.r_[a,quat,scale[0] if scale else v(1,1,1)])
   out.append(vals)
  streams.extend(out)
 array('keys',np.asarray(streams,'f'));array('rest',np.array(meta['rest'],'f'))
 (cache/'model.json').write_text(json.dumps(meta,ensure_ascii=False),encoding='utf8')
 (cache/'clips.txt').write_text('\n'.join(f'{k} {len(clips[k])} {int(k in loops)}' for k in clips))
 print(len(nn),'bones',len(streams),'frames')
if __name__=='__main__':
 poses();effect();export()

