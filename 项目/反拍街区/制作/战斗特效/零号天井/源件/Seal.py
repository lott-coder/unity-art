"""Read-only integration checks. Writes manifests only in the art workspace."""
import sys,hashlib,shutil,json
from pathlib import Path
from PIL import Image
from collections import Counter
root=Path(__file__).resolve().parents[1]
out=root/'预览'
tmp=Path(sys.argv[1])
box=tmp/'Studio/Assets'
assets=Path(sys.argv[2])/'Assets'
fx=Path('Backbeat/Resources/Backbeat/VFX')
def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest().upper()
def table(base,files,name):
    pairs={p.relative_to(base).as_posix():digest(p) for p in sorted(files) if p.is_file()}
    (out/name).write_text(''.join(h+'  '+k+'\n' for k,h in pairs.items()),encoding='utf8')
    return pairs
def manifest(p):
    pairs={}
    for row in p.read_text(encoding='utf-8-sig').splitlines():
        h,k=row.split('  ',1);pairs[k.replace('\\','/')]=h
    return pairs
def seal():
    v=assets/fx
    files=table(v,v.rglob('*'),'VFX.sha256')
    base=manifest(root.parent/'第五关双首领/预览/VFX.sha256')
    updates=manifest(out/'Delivered.sha256')
    assert (base.keys()&updates.keys())==set()
    assert len(files)==1094 and files==base|updates,[(n,h) for n,h in files.items() if (base|updates).get(n)!=h]
    assert len(list(v.glob('*.prefab')))==181
    keys=[r['key'] for r in json.loads((root/'源件/Cels.json').read_text())['items']]
    assert len(set(keys))==14 and all((v/(k+'.prefab')).is_file() for k in keys)
    memory=sum(Image.open(v/'Art'/(k+'.png')).width*Image.open(v/'Art'/(k+'.png')).height*4 for k in keys)
    print('Verified baseline',len(base),'and',len(updates),'new files. MiB',memory/1048576)
    project=table(box, (p for p in box.rglob('*') if p.is_file() and p.relative_to(box).parts[0] in ('Backbeat','Resources') and (p.suffix!='.meta' or p.with_suffix('').suffix not in ('','.cs'))),'Snapshot.sha256')
    diffs=[k for k,h in project.items() if not (assets/k).exists() or digest(assets/k)!=h]
    print('Snapshot',len(project),'changed relative to project',len(diffs),diffs[:16])
    assert not [x for x in diffs if x.startswith(fx.as_posix()+'/')]
    assert all(project[(fx/k).as_posix()]==h for k,h in files.items() if not k.endswith(('Art.meta','Motion.meta')))
    for fname in ('Events','OnCamera','Cels','Unity','Clock'):
        shutil.copyfile(tmp/'Review'/(fname+'.tsv'),out/(fname+'.tsv'))
    print('Evidence saved.')
if __name__=='__main__':seal()


