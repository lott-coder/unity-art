from pathlib import Path
import hashlib,sys,re,shutil,collections
w=Path(__file__).resolve().parent.parent
src=Path(sys.argv[1]); p=Path(sys.argv[2]); dest=(p/'Assets').resolve()
assert (p/'ProjectSettings/ProjectVersion.txt').read_text().startswith('m_EditorVersion: 2021.3.53f1')
assert p.name=='驮春记' and (src/'audit.txt').is_file()
def ident(f):return re.search(rb'guid: ([0-9a-f]{32})',f.read_bytes()).group(1)
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
allowed=['Assets/SpringFX','Assets/Resources/SpringFX']
allpaths=[m for d in allowed for m in (src/d).rglob('*') if m.is_file() and m.suffix!='.meta']
byid={ident(Path(str(x)+'.meta')):x for x in allpaths}
assert len(allpaths)==len(byid)
known={ident(x):x for x in (src/'Assets/SpringCast').glob('*.mat.meta')}
paths=set();external=set()
def add(x):
 if x in paths:return
 paths.add(x)
 if x.suffix=='.png':return
 for gu in re.findall(rb'guid: ([0-9a-f]{32})',x.read_bytes()):
  if gu.startswith(b'0000000000'):continue
  if gu in byid:add(byid[gu])
  else:
   assert gu in known,(x,gu)
   ref=known[gu].relative_to(src)
   for g in (ref,ref.with_suffix('')):
    assert sha(src/g)==sha(p/g)
    external.add(g)
for f in allpaths:
 if f.suffix=='.prefab':add(f)
for k in ('MountainDyes.png','MountainDyes.png.meta'):
 g=Path('Assets/SpringCast')/k;assert sha(src/g)==sha(p/g);external.add(g)
print('Unused',sorted(f.name for f in set(allpaths)-paths))
print('Published',collections.Counter(x.suffix for x in paths))
files=set()
for x in paths:
 files.add(x);files.add(Path(str(x)+'.meta'))
 for parent in x.parents:
  if parent.name=='SpringFX':
   files.add(Path(str(parent)+'.meta'));break
  files.add(Path(str(parent)+'.meta'))
prefixes=tuple(d+'/' for d in allowed)
for f in files:
 k=f.relative_to(src); b=p/k
 assert k.as_posix().startswith(prefixes) or k.as_posix() in {q+'.meta' for q in allowed}
 assert b.resolve().is_relative_to(dest)
 if b.exists():assert sha(b)==sha(f),str(b)
ids={ident(m) for m in files if m.suffix=='.meta'}
for m in dest.rglob('*.meta'):
 if 'SpringFX' in str(m):continue
 assert ident(m) not in ids,str(m)
manifest=[]
for f in sorted(files,key=lambda x:('Resources' in str(x),str(x))):
 k=f.relative_to(src);target=p/k
 if not target.exists():
  target.parent.mkdir(parents=True,exist_ok=True)
  shutil.copy2(f,target)
 assert sha(f)==sha(target)
 manifest.append(sha(target)+'  '+k.as_posix())
(w/'预览'/'交付.sha256').write_text('\n'.join(manifest)+'\n',encoding='utf-8')
(w/'预览'/'依赖.sha256').write_text('\n'.join(sha(p/g)+'  '+g.as_posix()for g in sorted(external))+'\n',encoding='utf-8')
print(len(files),'files',sum(f.stat().st_size for f in files),'bytes',len(external),'external')

