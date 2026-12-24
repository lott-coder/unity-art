# Scope limited to the fighter folder, reference integrity and readback.
import re,sys,hashlib
from pathlib import Path
art=Path(sys.argv[1]);dest=Path(sys.argv[2]);package=art/'ForgeFighters'
def index(home):
 files=[home.with_suffix('.meta')]+sorted(home.rglob('*'))
 return {x.relative_to(home.parent).as_posix():hashlib.sha256(x.read_bytes()).hexdigest() for x in files if x.is_file()}
def guids(home):
 result=set()
 for x in [home.with_suffix('.meta')]+list(home.rglob('*.meta')):
  h=re.search(r'^guid: (\w{32})',x.read_text(),re.M)[1]
  assert h not in result,h
  result.add(h)
 return result
assert sorted(x.name for x in package.glob('*.prefab'))==['Shijian.prefab','Xuanzhen.prefab']
assert len(list(package.rglob('*.anim')))==54
assert {x.suffix for x in package.rglob('*') if x.is_file()}=={'.anim','.mat','.asset','.prefab','.png','.meta'}
ids=guids(package);xrefs=set()
for x in list(package.glob('*.prefab'))+list(package.glob('*.mat')):
 text=x.read_text()
 for guid in re.findall(r'guid: (\w{32})',text):
  if not guid.startswith('0000000000000000'):assert guid in ids,(x,guid)
  xrefs.add(guid)
 assert 'm_Script:' not in text
for x in (dest.parent.parent).rglob('*.meta'):
 if (dest/package.name) in x.parents or x==(dest/'ForgeFighters.meta'):continue
 with x.open('r',encoding='utf8',errors='replace') as f:
  if m:=re.search(r'^guid: (\w{32})',f.read(192),re.M):assert m[1] not in ids,x
print(len(ids),'unique GUIDs',len(xrefs),'references including engine')
expected=index(package)
if (dest/package.name).exists():
 assert index(dest/package.name)==expected
 print('hash match',len(expected))
 Path('验证/工程文件.sha256').write_text(''.join(h+'  '+k+'\n' for k,h in expected.items()),encoding='utf8')

