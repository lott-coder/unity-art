"""Read only GUID and dependency audit, native art assets only."""
from pathlib import Path
import re,sys,hashlib,json
def inspect(root):
 metas=list(root.rglob('*.meta'))
 ids={re.search(r'^guid: ([0-9a-f]{32})',m.read_text(),re.M)[1]:m.with_suffix('') for m in metas}
 assert len(metas)==len(ids)
 files=set()
 def read(f):
  if f in files:return
  assert f and f.is_file(),f
  assert f.suffix in ('.prefab','.mat','.anim','.asset','.png','.shader'),f
  files.add(f)
  if f.suffix=='.png':return
  s=f.read_text(encoding='utf8')
  assert 'MonoBehaviour:' not in s and 'Camera:' not in s and 'Missing' not in s,f
  if f.suffix=='.prefab':
   assert 'm_PlayAutomatically: 1' in s and 'Animation:' in s and 'Light:' in s
   print(f.name,'renderers',s.count('MeshRenderer:'),'lights',s.count('Light:\n'))
  for guid in set(re.findall('guid: ([0-9a-f]{32})',s)):
   if guid not in ('0000000000000000f000000000000000','0000000000000000e000000000000000'):
    assert guid in ids,(guid,f)
    read(ids[guid])
 prefabs=sorted(root.glob('Prefabs/*.prefab'));assert len(prefabs)==4
 for f in prefabs:read(f)
 folders=set()
 for f in files:
  d=f.parent
  while d!=root.parent:folders.add(d);d=d.parent
 files.update(Path(str(f)+'.meta') for f in files.union(folders))
 result={f.relative_to(root.parent).as_posix():hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(files)}
 print('verified',len(result),'files',sum(f.stat().st_size for f in files),'bytes')
 return result
if __name__=='__main__':
 result=inspect(Path(sys.argv[1]))
 if len(sys.argv)>2:Path(sys.argv[2]).write_text(json.dumps(result,indent=1))

