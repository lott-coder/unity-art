from pathlib import Path
import numpy as np,json,re,hashlib
from PIL import Image
work=Path(__file__).resolve().parent.parent
import sys
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path('D:/やりたい放題/类魂游戏')
assets=p/'Assets/Procession'
def digest(f):return hashlib.sha256(f.read_bytes()).hexdigest()
owned=[f for d in (assets/'Resources/Procession/Environment',assets/'Art/Environment') for f in d.rglob('*') if f.is_file() and f.suffix!='.meta']
byid={};ref=set();mips=0
for f in owned:
 guid=re.search('guid: ([a-f0-9]{32})',Path(str(f)+'.meta').read_text())[1]
 assert guid not in byid
 byid[guid]=str(f.relative_to(p)).replace(chr(92),'/')
 if f.suffix in ('.mat','.prefab','.anim'):
  ref.update(a for a in re.findall(r'guid: ([a-f0-9]{32})',f.read_text()) if not a.startswith('000000000'))
 if f.suffix=='.png':
  w,h=Image.open(f).size;mips+=w*h*4/3*(.5 if f.stem=='Eclipse' else 1)
assert not ref-set(byid),ref-set(byid)
info=json.loads((work/'Source/River.json').read_text())
count=tris=verts=flat=degen=slots=0
with (work/'Source/River.meshdata').open('rb') as fp:
 for o in info['parts']:
  if not o['slots']:continue
  count+=1;name=o['path'].replace('/','_')+'.asset'
  text=(assets/'Art/Environment/GraveRiver/Meshes'/name).read_text()
  counts=[int(i) for i in re.findall(r'indexCount: (\d+)',text)]
  assert counts==[s['tris']*3 for s in o['slots']],(o['path'],counts)
  for s in o['slots']:
   slots+=1;tris+=s['tris'];verts+=s['verts']
   v=np.fromfile(fp,dtype='<f4',count=s['verts']*8).reshape(-1,8)
   f=np.fromfile(fp,dtype='<i4',count=s['tris']*3).reshape(-1,3)
   assert f.min()>=0 and f.max()<len(v) and np.isfinite(v).all()
   flat+=int((np.linalg.norm(v[:,3:6],axis=1)<.01).sum())
   a,b,c=v[f,:3].transpose(1,0,2)
   degen+=int((np.linalg.norm(np.cross(b-a,c-a),axis=1)<1e-11).sum())
 assert not fp.read()
print(count,slots,tris,verts,flat,degen)
print('unreferenced in prefab and materials:',[byid[g] for g in set(byid)-ref])
assert flat==degen==0
new=[f for f in owned if 'GraveRiver' in f.parts or f.stem=='GraveRiver']
assert all(next(g for g,t in byid.items() if t==f.relative_to(p).as_posix()) in ref for f in new if f.suffix!='.prefab')
assert len(new)==36
prefab=assets/'Resources/Procession/Environment/GraveRiver.prefab'
a=prefab.read_text()
for part in info['parts']:assert '  m_Name: '+part['path']+'\n' in a
assert 'MonoBehaviour:' not in a
assert a.count('\nBoxCollider:')==44 and a.count('\nLight:')==len(info['lights'])
assert len(info['parts'])==28 and not [i for i in info['parts'] if i['active']==(i['path'] in ['Wake','City','Sea'])]
print('verified',len(new),'new',len(owned),'total',len(info['lights']),'lights')
fns=[*owned,*(assets/'Runtime'/name for name in ['Parish.cs','District.cs','ParishGame.cs','Campaign.cs','Giant.cs','Knight.cs']),assets/'Tests/ParishPlay.cs',Path('D:/DevelopTools/Unity资深策划/spec/王都送葬/行军与归葬.md')]
fns+=[assets/'Resources/Characters/Knight.prefab',assets/'Art/Processionals/Knight.fbx',work/'墓河与日棺.html',*(work.parent/'悬钟教区/Source'/n for n in ['mesh.py','masonry.py','build.py','capital.py'])]
fns=[f for f in fns if f.is_file()]
data=dict(newAssets=len(new),newBytes=sum(f.stat().st_size for f in new),lightCount=len(info['lights']),header='GUID and dependencies include both chapters. Geometry counts cover only GraveRiver.',meshes=count,vertices=verts,triangles=tris,slots=slots,zeroNormals=flat,degenerateTriangles=degen,guids=len(byid),missingReferences=len(ref-set(byid)),approxTextureMiB=mips/2**20,bytes=sum(f.stat().st_size for f in owned),sha256={str(f):digest(f) for f in fns})
for f in [*work.glob('*.blend'),*work.glob('*.md'),*work.glob('Source/*.*'),*work.glob('Review/*.jpg'),*work.glob('Review/*.png'),*work.glob('Review/*.mp4'),*work.glob('Review/First/*.*'),*work.glob('Review/Bench.txt')]:
 if f.is_file():data['sha256'][str(f.relative_to(work))]=digest(f)
if len(sys.argv)==1:(work/'Review/Audit.json').write_text(json.dumps(data,indent=1,ensure_ascii=False),encoding='utf-8')
