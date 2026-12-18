"""Ink rig poses after the actual four-frame draw. Sampled only with the licensed studio."""
from score import *
from listen import run
import concurrent.futures
layers=v.layers
svg=v.svg
stance=((-47,-51),(-86,-19,6),(66,-61),(65,-15,0))
drawin=mod(v.lock,legs=stance,arc=-166,w=(-35,-100),off=(17,-109),el=(-73,-146),ef=(59,-138),flow=8)
drop=mod(drawin,hip=(-25,-83),a=16,h=7,w=(-41,-96),off=(-2,-106),el=(-68,-141),ef=(59,-113),flow=18,sheath=165)
low=mod(drop,hip=(-29,-69),a=28,h=13,w=(-42,-89),off=(-11,-104),el=(-74,-126),ef=(57,-101),flow=3,sheath=177)
loaded=mod(low,hip=(-32,-61),a=44,h=-1,w=(-31,-88),off=(-2,-99),el=(-52,-123),ef=(46,-91),flow=41,sheath=184)
gun=mod(v.both,legs=stance,w=(-8,-103),off=(76,-128),arc=20,far=-8,flow=4)
pull=mod(gun,hip=(-25,-84),a=-12,w=(29,-145),off=(22,-121),arc=-33,far=27,el=(-45,-110),ef=(48,-83),flow=-19,h=-8)
wind=mod(pull,hip=(-32,-81),a=-18,w=(36,-158),off=(33,-108),arc=32,far=-43,el=(-35,-149),ef=(21,-64),flow=-8,h=-4)
loadedgun=mod(wind,hip=(-24,-72),a=-8,w=(56,-165),off=(49,-94),arc=37,far=-48,el=(-15,-157),ef=(19,-58),flow=18,h=-7)
tracks={'RBladeCharge':[(0,drawin),(6,drop),(15,low),(24,mod(low,h=4,flow=-12)),(28,loaded),(34,mod(loaded,flow=18,h=1)),(40,loaded)],
 'RGunCharge':[(0,gun),(6,pull),(15,wind),(23,mod(wind,flow=-29,h=4)),(28,loadedgun),(34,mod(loadedgun,flow=32)),(40,loadedgun)]}

def build(dst,names,file):
 dst.mkdir(exist_ok=True,parents=True);ops=[];imgs=[]
 initial=layers(tracks[names[0]][0][1])
 for n,art,(x,y,a,sx,sy) in initial:
  im=dst/(n+'.png')
  raster(svg([(n,art,(0,0,0,1,1))],1,(-212,-212,424,424))).save(im)
  imgs+=['--image',im]
  ops.append(dict(op='bone.set',bone=n,properties=dict(x=x,y=-y,rotation=-a,scaleX=sx,scaleY=sy)))
 for k in names:
  ops.append(dict(op='animation.add',name=k,frames=40));state={}
  for t,po in tracks[k]:
   for (n,art,(x,y,a,u,v)),(old,_,(x0,y0,a0,u0,v0)) in zip(layers(po),initial):
    assert old==n
    angle=state.get(n,0);state[n]=angle+((a0-a-angle+180)%360-180)
    for channel,d in [('translate',dict(x=x-x0,y=y0-y)),('rotate',dict(value=state[n])),('scale',dict(x=u/u0,y=v/v0))]:
     key=dict(animation=k,bone=n,channel=channel,frame=t)
     ops.append(dict(op='key.set',**key,**d))
     if t<40:ops.append(dict(op='key.curve',**key,mode='bezier'))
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
  return list(pool.map(get,[(k,t) for k in names for t in (0,3,6,10,15,20,24,26,28,31,34,37,40)]))

def read():
 seq={'RBladeCharge':{0:v.idle,2:v.sheath},'RGunCharge':{0:v.gunidle,2:v.sight}}
 for k,t,data in json.loads((here/'Hold.json').read_text()):
  seq[k][t+4]=[(n,art,data[n]) for n,art,_ in layers(tracks[k][0][1])]
 for k,frames in seq.items():put(Rin,k,45,(),frames)
if __name__=='__main__':
 d=Path(sys.argv[1]);allframes=[]
 for k in tracks:allframes+=build(d/k,[k],k+'.spineproj')
 (here/'Hold.json').write_text(json.dumps(allframes,separators=(',',':')))
else:read()
