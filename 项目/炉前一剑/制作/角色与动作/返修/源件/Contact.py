"""Defender's pose strips. Sample once at the current facing distance minus 1.32m."""
from TemperMotion import *
import csv
def receive(mv,gap,age):
 e=mv in ('Slash','Return')
 grip,r=blade(not e,mv,age);origin=ry(180)@grip+Z*gap
 inc=ry(180)@r[:,2]
 gp,mat=blade(e,'Guard',0)
 # Defender raises the strong part of the steel or rolls the front wrist out
 z=.781
 if mv=='Crush':gp+=A(.012,.248,.009);z=.724
 if mv=='PairTwo':gp+=A(-.016,.115,-.05);z=.735
 if mv=='Slash':gp+=A(.02,-.126,-.056);z=.739
 if mv=='Return':gp+=A(.027,-.179,-.112);z=.679
 if mv in ('PairOne','Pursuit'):gp+=A(-.036,.064,-.033);z=1.026
 L=(1.32 if e else 1.56)
 depth=np.clip((z-origin[2])/inc[2],.222,L-.037)
 pt=origin+inc*depth
 n=norm(pt-gp);length=np.linalg.norm(pt-gp)
 maxl=1.493 if e else 1.277
 if length>maxl:gp=pt-n*maxl
 if length<.251:gp=pt-n*.251
 return gp,axis(n,-Y)
def strips(out):
 data=list(csv.DictReader(open(Path(__file__).resolve().parent.parent/'验证'/'Axis.csv')))
 for e,nm in enumerate(('Shijian','Xuanzhen')):
  b=rig(e);file=out/(nm+'Moves.json');lib=json.load(open(file));lib['clips']=[x for x in lib['clips'] if not x['name'].startswith('Catch')]
  for mv in strikes:
   if (mv in ('Slash','Return'))!=bool(e):continue
   samples={}
   for r in data:
    if r['move']==mv:samples.setdefault(float(r['contactGap']),set()).add(float(r['ageMs']))
   samples={x:np.mean(list(y)) for x,y in samples.items()}
   ds=sorted(samples);ds=sorted(set(ds+[2.82]));prev={};stream=[];mx=0;stretch=0
   for d in ds:
    p,r=receive(mv,d if d<=max(samples) else max(samples),samples.get(d,samples[max(samples)]))
    bpose=pose(e,b,'Guard',0,2100,catch=(p,r,mv))
    for side in 'LR':
     stretch=max(stretch,np.linalg.norm(bpose['Fore'+side][0]-bpose['Hand'+side][0])/(1.18 if e else 1))
    for k,(parent,rest) in b.items():
     pos,R=bpose[k]
     if parent:
      op,pr=bpose[parent];pos=pr.T@(pos-op);R=pr.T@R
     q=Rotation.from_matrix(R).as_quat()
     if k in prev:
      if prev[k]@q<0:q=-q
      mx=max(mx,degrees(2*acos(min(1,prev[k]@q))))
     prev[k]=q;stream.extend([*pos,*q])
   print(nm,mv,len(ds),round(mx,2),round(stretch,3))
   lib['clips'].append(dict(name='Catch'+mv,duration=1.5,loop=False,times=np.round(np.array(ds)-1.32,5),values=np.round(stream,7)))
  put(file,lib)
if __name__=='__main__':strips(Path(sys.argv[1]))
