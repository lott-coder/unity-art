"""Copy only same-game art for optical checks in owned private lab."""
from pathlib import Path
from hashlib import sha256
import sys,shutil
p,lab=map(Path,sys.argv[1:3])
assert (lab/'Owner.txt').read_text('utf-8-sig').strip()=='01a279b0-ProcessionFX-private'
a=Path('Assets/Procession')
assert (p/a).resolve()!=(lab/a).resolve()
rows=[]
for topic in ('Art/Environment','Resources/Procession/Environment','Art/Processionals','Resources/Characters'):
    q=p/a/topic
    if not q.exists():continue
    for file in sorted(q.rglob('*')):
        if file.is_file():
            assert file.suffix.lower() in ('.meta','.prefab','.anim','.png','.mat','.fbx','.asset')
            t=lab/file.relative_to(p)
            t.parent.mkdir(parents=True,exist_ok=True)
            data=file.read_bytes()
            if not t.exists() or t.read_bytes()!=data:t.write_bytes(data)
            rows.append(f'{t.relative_to(lab).as_posix()},{sha256(data).hexdigest()}')
(lab/'Evidence/StageSources.csv').write_text('Path,SHA256\n'+'\n'.join(rows),encoding='utf-8')
print(len(rows),'reference files')
