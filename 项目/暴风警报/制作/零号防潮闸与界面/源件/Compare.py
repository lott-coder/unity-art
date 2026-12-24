"""Check hashes and address collisions without loading a game or generating content."""
from pathlib import Path
import hashlib, re, sys, collections
author,project=map(Path,sys.argv[1:3])
base=Path("Assets/Game/Content")
def files(root,sub):
 return sorted([root/base/(sub+'.meta')]+[a for a in (root/base/sub).rglob('*') if a.is_file()])
def digest(p):
 return hashlib.sha256(p.read_bytes()).hexdigest().upper()
def manifest(root,sub):
 return {str(p.relative_to(root)).replace('\\','/'):digest(p) for p in files(root,sub)}
def verify():
 own=files(author,'StormGate')
 addr=collections.Counter(p.stem.lower() for p in (project/base).rglob('*') if p.is_file() and p.suffix!='.meta' and 'StormGate' not in p.parts)
 local=[p for p in own if p.suffix!='.meta']
 addr.update(p.stem.lower() for p in local)
 dup=[p.stem for p in local if addr[p.stem.lower()]>1]
 assert not dup,dup
 assert all(p.suffix in ['.anim','.prefab','.png','.txt','.ttf','.controller'] for p in local)
 guids={}
 for p in own:
  if p.suffix!='.meta':
   assert Path(str(p)+'.meta').exists()
   continue
  key=re.search(r'^guid: (\w+)',p.read_text('utf8'),re.M)[1]
  assert not key in guids,key
  guids[key]=p.name
 external=set()
 for f in local:
  if f.suffix not in ('.anim','.prefab','.controller'):continue
  for guid in set(re.findall(r'guid: ([a-f0-9]{32})',f.read_text('utf8')))-guids.keys():
   if not guid.startswith("0000000000000000"):external.add(guid)
 allowed=set()
 for p in (project/'Library/PackageCache').glob('com.unity.ugui*'):
  for meta in p.rglob('*.cs.meta'):
   gid=re.search(r'^guid: (\w+)',meta.read_text('utf8'),re.M)
   if gid and gid[1] in external:
    allowed.add(gid[1]);print('package',meta.name,gid[1])
 assert not external-allowed,external-allowed
 print('addresses',len(local),'meta',len(guids),'unique, references OK')
 if (project/base/'StormGate').is_dir():
  src=manifest(author,'StormGate');out=manifest(project,'StormGate')
  assert src==out,[k for k in src if src[k]!=out.get(k)]
  proof=Path(__file__).parent.parent/'预览'
  (proof/'StormGate.sha256').write_text(''.join(v+'  '+k+'\n' for k,v in src.items()),encoding='utf8')
  print('handover ok',len(src))
 for sub in ['StormRan','StormYue','StormImpact']:
  temp=[f for f in files(author,sub) if f.is_file() and f.suffix!='.meta']
  changed=[f.name for f in temp if not (project/f.relative_to(author)).is_file() or digest(f)!=digest(project/f.relative_to(author))]
  print('sample dependencies',sub,len(temp),'changed',changed[:8])
  if (project/base/'StormGate').is_dir():
   (proof/(sub+'.sha256')).write_text(''.join(digest(k)+'  '+k.relative_to(author).as_posix()+'\n' for k in temp),encoding='utf8')
verify()
