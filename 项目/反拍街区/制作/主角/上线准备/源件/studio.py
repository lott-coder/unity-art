"""New editable projects built and sampled with the licensed local studio."""
from rin import *
from listen import run
import concurrent.futures
dip=mod(idle,hip=(-6,-106),a=13,h=5,arc=-175,w=(-55,-108),off=(73,-136),flow=-16)
lift=mod(idle,hip=(-1,-122),a=5,h=-6,arc=-156,w=(-52,-128),off=(84,-154),flow=1,el=(-62,-154))
gunlow=mod(gunidle,hip=(-10,-105),a=11,h=5,arc=19,w=(-28,-103),off=(79,-128),far=-4,flow=-9)
gunup=mod(gunidle,hip=(-4,-121),a=7,h=-5,arc=14,w=(-31,-111),off=(92,-150),far=-12,flow=7)
hook=mod(show,hip=(-12,-107),a=2,h=11,w=(-62,-129),arc=-165,off=(53,-141),ef=(47,-108),flow=-19)
wink=mod(show,hip=(4,-113),a=9,h=3,arc=-111,w=(-52,-143),off=(47,-213),ef=(81,-162),flow=14,el=(-77,-112))
poseup=mod(show,hip=(0,-119),a=-7,h=-10,arc=-106,w=(-57,-168),off=(92,-203),ef=(65,-154),flow=24,el=(-87,-127))
def track(z,a,b):
 return [(0,z),(6,a),(16,b),(23,z),(31,mod(a,h=8,flow=-24)),(41,b),(48,z),(54,a),(64,b),(71,z),(79,mod(a,h=8,flow=-24)),(89,b),(96,z)]
tracks={'Idle':track(idle,dip,lift),'GunIdle':track(gunidle,gunlow,gunup),
 'Select':[(0,show),(8,hook),(16,mod(show,flow=-16)),(23,wink),(30,hook),(36,poseup),(44,mod(poseup,h=-6,flow=-13)),(54,wink),(64,mod(wink,h=-7,flow=5)),(72,hook),(82,mod(show,flow=19)),(90,mod(show,h=-8)),(96,show)]}
def build(dst,names,file):
 dst.mkdir(exist_ok=True,parents=True);ops=[];imgs=[]
 initial=layers(tracks[names[0]][0][1])
 for n,art,(x,y,a,sx,sy) in initial:
  im=dst/(n+'.png')
  raster(svg([(n,art,(0,0,0,1,1))],1,(-212,-212,424,424))).save(im)
  imgs+=['--image',im]
  ops.append(dict(op='bone.set',bone=n,properties=dict(x=x,y=-y,rotation=-a,scaleX=sx,scaleY=sy)))
 for k in names:
  ops.append(dict(op='animation.add',name=k,frames=96));state={}
  for t,po in tracks[k]:
   for (n,art,(x,y,a,u,v)),(old,_,(x0,y0,a0,u0,v0)) in zip(layers(po),initial):
    assert old==n
    angle=state.get(n,0);state[n]=angle+((a0-a-angle+180)%360-180)
    for channel,d in [('translate',dict(x=x-x0,y=y0-y)),('rotate',dict(value=state[n])),('scale',dict(x=u/u0,y=v/v0))]:
     key=dict(animation=k,bone=n,channel=channel,frame=t)
     ops.append(dict(op='key.set',**key,**d))
     if t<96:ops.append(dict(op='key.curve',**key,mode='bezier'))
 j=dst/'ops.json';j.write_text(json.dumps(sorted(ops,key=lambda q:q["op"]=="key.curve")))
 path=dst/file
 print(run('new','--out',path,'--fps',60,*imgs,'--ops',j)['validation'])
 print(run('validate',path))
 (here/file).write_bytes(path.read_bytes())
 def get(kt):
  k,t=kt;data=run('sample',path,'--animation',k,'--frame',t)
  row={}
  for b in data['bones'][1:]:
   d=b['local'];row[b['name']]=[round(r,4) for r in [d['x'],-d['y'],-d['rotation'],d['scaleX'],d['scaleY']]]
  return k,t,row
 with concurrent.futures.ThreadPoolExecutor(3) as pool:
  return list(pool.map(get,[(k,t) for k in names for t in range(0,96,4 if k=='Select' else 6)]))
def read():
 for k,t,data in json.loads((here/'Spine.json').read_text()):
  po=mod(tracks[k][0][1],blink=t in ([28,72] if k=='Select' else [78]))
  yield k,t,[(n,art,data[n]) for n,art,_ in layers(po)]
if __name__=='__main__':
 d=Path(sys.argv[1])
 frames=build(d/'Blade',['Idle','Select'],'Rin.spineproj')+build(d/'Gun',['GunIdle'],'RinGun.spineproj')
 (here/'Spine.json').write_text(json.dumps(frames,separators=(',',':')))

