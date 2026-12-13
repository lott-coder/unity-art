"""Offline orthographic silhouette checks from the same exported vertices used by Unity."""
import sys,json,numpy as np,cv2
from layout import R,names
from pathlib import Path
root=Path(sys.argv[1])/'data'
def read(name,group):
 d=json.loads((root/(name+'.json')).read_text());triangles=[];colors=[]
 with (root/(name+'.bin')).open('rb') as f:
  for m in d['meshes']:
   n=m['nv'];v=np.fromfile(f,'<f4',n*9).reshape(-1,9);t=np.fromfile(f,'<i4',m['nt']).reshape(-1,3);f.seek(n*12*len(m['shapes']),1)
   if not m['name'].startswith(group) or m['mat']!='Ink':continue
   triangles.append((v[:,:3]+m['pivot'])[t]);colors.append(v[t,3:6].mean(1))
 return np.concatenate(triangles),np.concatenate(colors)
rows=[]
for i,(group,yaw,span) in enumerate([('Lantern/',37,2.34),('Office/',-41,5),('Gallery/Oculus',-24,14),('Theatre/',0,21)]):
 t,colors=read(names[i],group);row=[]
 a=np.deg2rad(yaw);c,s=np.cos(a),np.sin(a)
 t=t@np.array([[c,0,s],[0,1,0],[-s,0,c]])
 t-=(np.max(t,(0,1))+np.min(t,(0,1)))/2
 for k,(u,v,depth,direction,head) in enumerate([(0,1,2,-1,'FRONT'),(2,1,0,1,'SIDE'),(0,1,2,1,'BACK'),(0,2,1,1,'PLAN')]):
  paper=np.full((600,600,3),[235,242,245],np.uint8)
  xy=np.rint(t[:,:,[u,v]]*[(1 if k!=2 else -1)*534/span,-534/span]+[300,311]).astype('int32')
  # outlined volumes, fixed scale across elevations
  for j in np.argsort(direction*t[:,:,depth].mean(1)):
   cv2.fillConvexPoly(paper,xy[j],tuple(colors[j,::-1].astype(float)))
  cv2.putText(paper,group.strip('/')+'   /   '+head,(21,38),0,.82,(62,54,42),2,cv2.LINE_AA)
  row.append(cv2.resize(paper,(336,336),interpolation=cv2.INTER_AREA))
 rows.append(np.hstack(row))
(R/'Design/Built.png').write_bytes(cv2.imencode('.png',np.vstack(rows))[1].tobytes())


