from motion import *
for i,key in enumerate(ids):
 data=dict(np.load(base/'校验'/(key+'.npz')))
 print(key)
 for c in json.loads((base/'源件/Cuts.json').read_text())[key]:
  if 'P2' in c['name']:continue
  worst=(0,None)
  for b,z in data.items():
   r=Rotation.from_euler('xyz',z[c['start']:c['end']+1,3:6],degrees=True);da=(r[:-1].inv()*r[1:]).magnitude()*180/pi
   worst=max(worst,(round(float(max(da)),2),b,int(np.argmax(da)))) if max(da)>0.0001 else worst
  if worst[0]>55:print(c['name'],worst)
