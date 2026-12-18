"""Compare the isolated edition, validate topology, then sync only owned UI assets."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import json,re,shutil,sys
project,isolated,src = map(Path,sys.argv[1:4]); project=project.resolve();isolated=isolated.resolve();src=src.resolve()
rel=Path('Assets/Resources/Backbeat/UI'); before=project/rel; after=isolated/rel
cfg=project/'Assets/Resources/Backbeat/Config';

def digest(p): return sha256(p.read_bytes()).hexdigest()
def files(p): return {f.relative_to(p).as_posix():digest(f) for f in sorted(p.rglob('*')) if f.is_file()}
old=json.loads((src.parent/'V3/成品指纹.json').read_text(encoding='utf-8-sig')); expected=files(after); actual=files(before)
if not all(k in expected for k in old):raise ValueError('Missing baseline asset in edition')
changed=[k for k in old if old[k]!=expected[k]]
if changed!=['BackbeatUI.prefab']:raise ValueError(('Unexpected baseline change',changed))
if set(actual)-set(expected):raise ValueError(('Unexpected parallel UI files',set(actual)-set(expected)))
for k,v in actual.items():
    if v not in (old.get(k),expected.get(k)): raise ValueError(('Concurrent content changed',k))
for k in old:
    if k not in actual:raise ValueError(('Live asset removed',k))
slots=sorted(json.loads((cfg/'tbtour.json').read_text(encoding='utf-8-sig')),key=lambda x:x['id'])
ids=[(0,'Street'),(1,'Alley'),(2,'Station'),(3,'Roof'),(4,'Drop'),(5,'Pier'),(8,'Viaduct'),(6,'ColdCourt'),(7,'DockRing'),(9,'MirrorStudio'),(10,'AerialTheater'),(11,'Confluence'),(12,'Zero')]
parsed=re.search(r'\[\] Links=\{([^;]*)\}', (src/'Tour.cs').read_text(encoding='utf-8')).group(1)
ui_links=[tuple(int(i) for i in m) for m in re.findall(r'\((\d+),(\d+)\)',parsed)]
links={(r['id'], r[key]) for r in slots for key in ('nextA','nextB') if r[key]>=0}
assert {(ids[a][0],ids[b][0]) for a,b in ui_links}==links
exits={a:sorted(b for c,b in links if a==c) for a,_ in ids}
def routes(p):
    if not exits[p[-1]]: yield p
    else:
        for n in exits[p[-1]]:yield from routes(p+[n])
route=list(routes([0]));assert len(route)==8 and all(len(x)==8 for x in route)
discs=json.loads((cfg/'tbdisc.json').read_text(encoding='utf-8-sig'))
assert len(discs)==12 and all(f'Art/Disc{k:02}.png' in expected for k in range(1,22))
for k in set(expected)-set(old):
    if k.endswith('.meta'):continue
    assert k+'.meta' in expected
    if not (k.startswith(('Art/Tour','Art/Disc','Motion/Tour')) and k.endswith(('.png','.anim','.controller'))):raise ValueError(k)
seen={}
for k in expected:
    if k.endswith('.meta'):
        g=re.search(r'^guid: (\w+)',(after/k).read_text(encoding='utf-8-sig'),re.M)
        if g:
            g=g[1]
            if g in seen:raise ValueError((g,k,seen[g]))
            seen[g]=k
mapping={slot:{'id':id,'name':slots[id]['name']} for id,slot in ids}
records={f'Disc{i:02}':{k:row[k] for k in ('id','name','input','rare','hero')} for i,row in enumerate(discs,10)}
meta={'locations':mapping,'edges':sorted(links),'routes':route,'newDiscs':records,'configSHA256':{k:digest(cfg/k) for k in ('tbtour.json','tbdisc.json','tbartist.json')}}
if '--sync' in sys.argv:
    targets=[k for k,v in expected.items() if actual.get(k)!=v]; targets.sort(key=lambda x:x=='BackbeatUI.prefab')
    for k in targets:
        dest=before/k; current=digest(dest) if dest.exists() else None
        if current!=actual.get(k):raise ValueError(('Concurrent write',k))
        shutil.copy2(after/k,dest)
    final=files(before)
    if final!=expected:raise ValueError(('Post-copy discrepancy',[k for k in expected if final.get(k)!=expected[k]]))
    (src/'成品指纹.json').write_text(json.dumps(final,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    (src/'公测表映射.json').write_text(json.dumps(meta,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print('Synced',len(targets),'files, verified',len(final));print('Location topology',len(ids),len(links),len(route),'routes')
else:print('Ready:',Counter(p.suffix for p in map(Path,expected)),len(expected),'files,',len(links),'edges')
