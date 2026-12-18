"""Studio edit source. Bake the evaluated local channels at 60 Hz exposure marks."""
from body import *
import subprocess,json,os,tempfile,concurrent.futures
cli=Path(os.environ['LOCALAPPDATA'])/'Programs'/'SpineStudio-Art'/'SpineCLI.exe'
def run(*args):
 v=subprocess.run([cli,*map(str,args)],stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 if v.returncode:raise ValueError(v.stdout.decode()[:350],v.stderr.decode()[:350])
 return json.loads(v.stdout.decode('utf8'))
def samplebase():
 rest=mod(idle,hip=(-4,-117),w=(25,-147),tail=-24,h=-2,arc=-119,flow=9,free=(62,-145),ef=(51,-111))
 bob=mod(idle,hip=(-7,-104),w=(22,-138),tail=-10,a=12,h=8,arc=-131,flow=32,free=(64,-125),ef=(40,-96))
 pick=mod(idle,hip=(-12,-111),w=(-6,-139),tail=-16,a=2,h=-3,arc=-125,free=(62,-165),ef=(49,-116),cue=-47,flow=12)
 count=mod(listen,hip=(-6,-111),w=(-47,-138),tail=-13,a=-2,h=5,arc=-136,flow=25,free=(36,-194),cue=-19)
 down=mod(listen,hip=(-8,-104),w=(-53,-131),tail=-4,a=2,h=15,arc=-154,free=(48,-175),cue=2)
 boast=mod(listen,hip=(2,-119),a=-7,h=-13,w=(-42,-147),arc=-102,tail=-25,free=(71,-222),cue=-43,ef=(64,-182),flow=4)
 return {'Idle':[(0,idle),(8,bob),(18,rest),(24,idle),(32,mod(bob,arc=-136,tail=-18)),(43,rest),(48,idle),(55,bob),(67,rest),(72,idle),(80,bob),(91,rest),(96,idle)],
 'Select':[(0,listen),(8,count),(17,listen),(25,count),(32,down),(40,mod(boast,arc=-112,tail=-3)),(47,boast),(57,mod(boast,arc=-109,h=-6,tail=-15)),(65,mod(boast,h=-15,tail=-23)),(76,count),(83,down),(91,mod(listen,tail=-20)),(96,listen)]}
def build(dst):
 dst.mkdir(exist_ok=True,parents=True)
 opts=[];imgs=[];ops=[]
 tracks=samplebase()
 for n,art,t in layers(idle):
  f=dst/(n+'.png')
  raster(svg([(n,art,(0,0,0,1,1))],1,(-152,-152,304,304))).save(f)
  imgs+=['--image',f]
  x,y,a,u,v=t
  opts.append(dict(op='bone.set',bone=n,properties=dict(x=x,y=-y,rotation=-a,scaleX=u,scaleY=v)))
 for k,poses in tracks.items():
  ops.append(dict(op='animation.add',name=k,frames=96))
  state={}
  for t,po in poses:
   for (n,_,(x,y,a,u,v)),(_,_,(x0,y0,a0,u0,v0)) in zip(layers(po),layers(idle)):
    angle=state.get(n,0)
    state[n]=angle+((a0-a-angle+180)%360-180)
    for chan,data in [('translate',dict(x=x-x0,y=y0-y)),('rotate',dict(value=state[n])),('scale',dict(x=u/u0,y=v/v0))]:
     key=dict(animation=k,bone=n,channel=chan,frame=t)
     ops.append(dict(op='key.set',**key,**data))
     if t<96:ops.append(dict(op='key.curve',**key,mode='bezier'))
 j=dst/'ops.json';j.write_text(json.dumps(opts+sorted(ops,key=lambda q:q["op"]=="key.curve")))
 file=dst/'Mio.spineproj'
 print(run('new','--out',file,'--fps',60,*imgs,'--ops',j)['validation'])
 print(run('validate',file))
 return file
def export(file):
 steps={'Idle':range(0,96,4),'Select':range(0,96,3)}
 def get(q):
  k,t=q
  data=run('sample',file,'--animation',k,'--frame',t)
  result={}
  for b in data['bones'][1:]:
   d=b['local']
   result[b['name']]=[round(v,4) for v in [d['x'],-d['y'],-d['rotation'],d['scaleX'],d['scaleY']]]
  return [k,t,result]
 with concurrent.futures.ThreadPoolExecutor(4) as pool:frames=list(pool.map(get,[(k,t) for k in steps for t in steps[k]]))
 (here/'Spine.json').write_text(json.dumps(frames,separators=(',',':')))
def exposure(k,t,data):
 q=mod(listen if k=='Select' else idle,blink=t in ([27,30,81] if k=='Select' else [52,56]))
 return [(n,art,data[n]) for n,art,_ in layers(q)]
if __name__=='__main__':
 f=build(Path(sys.argv[1]))
 export(f)
 (here/f.name).write_bytes(f.read_bytes())
