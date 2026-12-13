from pathlib import Path
from hashlib import sha256
import re,json
root=Path(__file__).resolve().parent.parent
target=Path('D:/Learning/Unity/潮痕放映社/Assets')
folder=target/'Tide/Art/Enemies'
def digest(f):return sha256(f.read_bytes()).hexdigest()
def read(f):return f.read_text(encoding='utf-8-sig')
def guid(p):return re.search(r'^guid: ([a-f0-9]+)',read(p),re.M)[1]
cat=read(target/'Resources/TideStage.asset')
idx={guid(f):f.name for f in folder.glob('*.meta')}
cuts=json.loads(read(root/'源件/Cuts.json'))
meshes=[x.split() for x in read(root/'校验/UnityMesh.txt').splitlines()]
assert len(meshes)==sum(map(len,cuts.values()))==73
check={}
for i,(key,c) in enumerate(cuts.items()):
 f=folder/(key+'.prefab')
 g=guid(folder/(key+'.prefab.meta'))
 s=read(f);m=read(folder/(key+'.fbx.meta'))
 assert g in cat and 'm_Name: FX_Cast' in s and 'm_Name: FX_Hit' in s and 'Animation:' in s
 names=[row['name'] for row in c]
 assert set(names)==set(row[1] for row in meshes if row[0]==key)
 assert all(re.search('name: '+name+'$',m,re.M) for name in names)
 assert len(set(re.findall(r'fileID: (-?[0-9]+), guid: '+guid(folder/(key+'.fbx.meta')),s)))>=len(names)
 for row in meshes:
  if row[0]==key and not row[1].startswith('Exit'):assert float(row[2])>=0
 check[key]=dict(id=i+1,guid=g,clips=names,blend=digest(root/'源件'/(key+'.blend')))
for p in [*folder.glob('*.prefab'),*folder.glob('*.mat'),*folder.glob('*.fbx.meta')]:
 for g in re.findall('guid: ([a-f0-9]{32})',read(p)):assert g in idx,(p,g)
moves=json.loads(read(target/'Resources/TideData/tbmove.json'))
for m in moves:
 n=list(check)[m['EnemyId']-1]
 for i in range(max(m['Hits'],1)):assert 'M%d_%d'%(m['Id'],i+1) in check[n]['clips']
print('prefabs',len(check),'clips',len(meshes),'moves',len(moves),'sampled frames',sum(row['end']-row['start']+1 for c in cuts.values() for row in c),'all dependencies and catalog passed')
data=dict(actors=check,files={f.name:digest(f) for f in folder.iterdir() if f.is_file()},cameraSample=read(root/'校验/Lens.sha256').strip(),stageCatalogAtCheck=digest(target/'Resources/TideStage.asset'),movelist=digest(target/'Resources/TideData/tbmove.json'))
(root/'校验/Handoff.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
