import os,hashlib,re,struct,json
from pathlib import Path
import numpy as np
from PIL import Image
tmp=Path(os.environ['JD_TEMP'])
s=Path.cwd().parent
p=Path(os.environ['JD_TARGET'])
env=p/'Assets/Resources/RiverEnvironment'
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
meta={re.search(r'^guid: (\w+)',a.read_text(),re.M)[1] for a in env.rglob('*.meta')}
refs={g for a in env.rglob('*') if a.suffix in ['.prefab','.mat','.asset'] for g in re.findall(r'guid: (\w+)',a.read_text()) if not g.startswith('000000')}
assert not refs-meta,refs-meta
res={}
for path in sorted((tmp/'Mesh').glob('*.meshdata')):
 with path.open('rb') as f:
  nv,ni,x,y,z=struct.unpack('<ii3f',f.read(20));v=np.fromfile(f,'<f4',count=nv*11).reshape(-1,11);indices=np.fromfile(f,'<i4')
  assert np.isfinite(v).all() and ni==len(indices) and ni%3==0 and indices.min()>=0 and indices.max()<nv
  res[path.stem]=[nv,ni//3]
a=tmp/'Shots'
im=lambda name:np.float32(Image.open(a/(name+'.png')))
diff=lambda x,y:round(float(np.abs(im(x)-im(y)).mean()),5)
loop=[diff('T%03d'%i,'T%03d'%((i+1)%192)) for i in range(192)]
root=tmp/'IsolatedRiver/Assets/Resources/RiverEnvironment'
assert all(sha(f)==sha(root/f.relative_to(env)) for f in env.rglob('*') if f.is_file())
orig=[tmp/x for x in ('acropolis_bay_2p.xml','MapReader.cpp','SceneRenderer.cpp','TerrainRenderer.cpp','water_high.fs')]
obs=dict(assets=len(meta)-2,linkedGuids=len(refs),missingGuids=list(refs-meta),mesh_VertexTriangle=res,trisAllStates=sum(v[1] for v in res.values()),trisDefault=sum(v[1] for k,v in res.items() if k not in ['Ferry','KeptSkiffs','Reunion','DayMarket','Guide1Jade','Guide2Gold','Guide3Gold','Guide2Halo','Guide3Halo','Hull','BrokenMast','BurntCabin','DeckHalo','Shoals']),referenceSHA256={a.name:sha(a) for a in orig},envSHA256={a.relative_to(env).as_posix():sha(a) for a in env.rglob('*') if a.is_file()},entrySHA256={a.name:sha(a) for a in [p/'Assets/River/Journey.cs',p/'Assets/River/Stage.cs',p/'Assets/River/Chapter.cs',tmp/'check.log',s/'源件/RiverEnvironment.blend']},log_excerpts=[l for l in (tmp/'check.log').read_text(encoding='utf8',errors='ignore').splitlines() if 'ART VERIFIED' in l or 'ART CAPTURE DONE' in l],first_loop=[sha(a/'First.png'),sha(a/'Loop.png')],phaseDifference=diff('First','Mid'),mirrorDifference=diff('Landing','WithoutReflection'),loopDeltaRGBMinMedianMaxSeam=[min(loop),np.median(loop),max(loop),loop[-1]])
(s/'复核.json').write_text(json.dumps(obs,indent=2,ensure_ascii=False),encoding='utf8')
print({k:v for k,v in obs.items() if not isinstance(v,dict)})
