# Scope limited to the fighter folder, reference integrity and readback.
import re,sys,hashlib
from pathlib import Path
art=Path(sys.argv[1]);dest=Path(sys.argv[2]);package=art/'ForgeFightersR2'; export=Path('交接/Assets/Game/Art/ForgeFightersR2')
def index(home):
 files=[home.with_suffix('.meta')]+sorted(home.rglob('*'))
 return {x.relative_to(home.parent).as_posix().replace(home.name,"ForgeFightersR2",1):hashlib.sha256(x.read_bytes()).hexdigest() for x in files if x.is_file()}
def guids(home):
 result=set()
 for x in [home.with_suffix('.meta')]+list(home.rglob('*.meta')):
  h=re.search(r'^guid: (\w{32})',x.read_text(),re.M)[1]
  assert h not in result,h
  result.add(h)
 return result
assert sorted(x.name for x in package.glob('*.prefab'))==['Shijian.prefab','Xuanzhen.prefab']
assert len(list(package.rglob('*.anim')))==54
assert {x.suffix for x in package.rglob('*') if x.is_file()}=={'.shader','.anim','.mat','.asset','.prefab','.png','.meta'}
ids=guids(package);xrefs=set()
for x in list(package.glob('*.prefab'))+list(package.glob('*.mat')):
 text=x.read_text()
 for guid in re.findall(r'guid: (\w{32})',text):
  if not guid.startswith('0000000000000000'):assert guid in ids,(x,guid)
  xrefs.add(guid)
 assert 'm_Script:' not in text
for x in (dest.parent.parent).rglob('*.meta'):

 with x.open('r',encoding='utf8',errors='replace') as f:
  if m:=re.search(r'^guid: (\w{32})',f.read(192),re.M):assert m[1] not in ids,x
print(len(ids),'unique GUIDs',len(xrefs),'references including engine')
expected=index(package)
if export.exists():
 assert index(export)==expected
 print('hash match',len(expected))
 Path('验证/工程文件.sha256').write_text(''.join(h+'  '+k+'\n' for k,h in expected.items()),encoding='utf8')
import tarfile
bundle=Path('交接/ForgeFightersR2.unitypackage')
if bundle.exists():
 with tarfile.open(bundle,'r:gz') as archive:
  paths={};payload={}
  for member in archive:
   if member.isfile():
    key,kind=member.name.removeprefix('./').split('/',1)
    if kind=='pathname':paths[key]=archive.extractfile(member).read().decode('utf-8').rstrip('\0\r\n')
    if kind=='asset' or kind=='asset.meta':payload[key,kind]=hashlib.sha256(archive.extractfile(member).read()).hexdigest()
  assert all(p.startswith('Assets/Game/Art/ForgeFightersR2/') or p=='Assets/Game/Art/ForgeFightersR2' for p in paths.values()),paths
  assert ids==set(paths),(ids-set(paths),set(paths)-ids)
  files={paths[id].removeprefix('Assets/Game/Art/')+('.meta' if kind=='asset.meta' else ''):h for (id,kind),h in payload.items()}
  assert files==expected,[key for key in expected if expected[key]!=files.get(key)]
  print('verified archived metadata & assets',len(files))
old=(Path('../验证/工程文件.sha256')).read_text(encoding='utf-8-sig')
changed=[]
for s in old.splitlines():
 h,n=s.split('  ',1)
 if hashlib.sha256((dest/n).read_bytes()).hexdigest()!=h.lower():changed.append(n)
print('baseline checked',len(old.splitlines()),'changed',changed)
