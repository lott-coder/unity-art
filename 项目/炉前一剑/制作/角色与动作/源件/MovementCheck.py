"""Sample the authored hand and forearm independently, and edge velocity before the landing clamp."""
import sys,json
from pathlib import Path
import numpy as np
from scipy.spatial.transform import Rotation as R
from Smith import rig,rz
from Chisel import weapon
from TemperMotion import strikes
out=Path(sys.argv[1])
with open('验证/刃向与腕距.txt','w',encoding='utf8') as f:
 for i,name in enumerate(('Shijian','Xuanzhen')):
  b=rig(i);s=1.18 if i else 1
  mesh=np.array(weapon(i).v);edge=[]
  for z in ([.38,.89,1.27] if i else [.53,.83,1.07]):
   cross=mesh[np.abs(mesh[:,2]-z)<.00001]
   edge.append(cross[np.argmin(cross[:,1])])
  for clip in json.load(open(out/(name+'Moves.json')))['clips']:
   times=np.array(clip['times'])
   values=np.array(clip['values']).reshape((len(times),len(b),7))
   p={};q={}
   mul=lambda rot,v:np.einsum('nij,nj->ni',rot,v)
   for a,(key,(parent,base)) in enumerate(b.items()):
    m=R.from_quat(values[:,a,3:]).as_matrix();v=values[:,a,:3]
    if parent:v=p[parent]+mul(q[parent],v);m=q[parent]@m
    p[key]=v;q[key]=m
   mv=clip['name'];ranges=[]
   for side,d in [('R',1),('L',-1)]:
    wrist=p['Fore'+side]+q['Fore'+side]@rz(d*15.87)@np.array([0,-.32*s,0])
    delta=np.linalg.norm(wrist-p['Hand'+side],axis=1)
    ranges.append(round(float(max(delta)*1000),2))
   print(name,mv,'max forearm tip to grip centre mm R/L',*ranges,file=f)
   if mv not in strikes:continue
   w,t,_,_,_,_=strikes[mv];ts=times*1000
   span=(ts>w+6)&(ts<w+t-6)&((ts<1270) if mv=='Crush' else True)
   for e in edge:
    x=p['Grip']+q['Grip']@e;dir=q['Grip'][:,:,2]
    v=np.gradient(x,times,axis=0);v-=dir*np.sum(v*dir,axis=1)[:,None]
    aim=-q['Grip'][:,:,1]
    angles=np.degrees(np.arccos(np.clip(np.sum(v*aim,axis=1)/np.maximum(1e-9,np.linalg.norm(v,axis=1)),-1,1)))
    print('  edge at',e[2],'max degrees',round(max(angles[span]),3),file=f)
