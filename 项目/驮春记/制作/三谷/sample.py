from survey import *
from preview import temp
import json
for i,name in enumerate(names):
 r=Route(i);tracks={};shot=[]
 tracks['Hike']=[r.pos(z) for z in np.arange(0,144,.125)]
 tracks['Back']=list(reversed(tracks['Hike']))
 tracks['Loop']=[r.pos(58,x*r.s) for x in np.arange(0,abs(r.token-r.f),.125)]+[r.side(z) for z in np.arange(58,85,.125)]
 for j,z in enumerate([34,89,143]):
  R=10.5 if j==2 else 8.5
  x,y,z=r.pos(z)
  tracks['Field'+str(j+1)]=[[x+q*cos(a),y,z+q*sin(a)] for q in np.linspace(0,R,22) for a in np.linspace(0,tau,96,endpoint=False)]
 for tag,path in tracks.items():
  if tag=='Loop':
   for a in path:
    f=max(0,(a[2]-79)/6);a[0]-=f*r.s*3.1
   target=r.pos(89);pt=np.array(path[-1])
   for t in np.arange(.03,1.01,.03):
    v=(1-t)*pt+t*np.array(target);v[1]=target[1] if v[2]>=85 else v[1];path.append(list(v))
 (temp/(name+'-points.json')).write_text(json.dumps(tracks),'utf8')

