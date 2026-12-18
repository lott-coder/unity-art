"""Install only new native assets within the assigned folder. Never replace any RC3 file."""
from pathlib import Path
import sys,json,hashlib,re,shutil
root=Path(__file__).resolve().parents[1]
out=root/'预览'
def sha(f):
    with f.open('rb') as b:return hashlib.file_digest(b,'sha256').hexdigest().upper()
def read(f):
    if not f.is_file():return {}
    return {p:h for h,p in (r.split('  ',1) for r in f.read_text(encoding='utf-8-sig').splitlines())}
def write(f,a):
    f.write_text(''.join(h+'  '+p+'\n' for p,h in sorted(a.items())),encoding='utf8')
def inventory(a):return {p.relative_to(a).as_posix():sha(p) for p in a.rglob('*') if p.is_file()}
def publish():
    tmp=Path(sys.argv[1]);dst=Path(sys.argv[2]);src=tmp/'Studio/Assets/Backbeat/Resources/Backbeat/VFX'
    assert (tmp/'owner-BBFX-M10-01a27ce3').read_text(encoding='utf-8-sig').strip()==str(tmp/'Studio')
    assert 'M10-OK' in (tmp/'Press.log').read_text(errors='ignore')
    base=read(root.parent/'上线准备/预览/VFX.sha256');prior=read(out/'Delivered.sha256')
    present=inventory(dst);assert present==base|prior and len(base)==1730
    rows=json.loads((root/'源件/Cels.json').read_text(encoding='utf-8-sig'))['items'];files={}
    verify=(tmp/'Review/Unity.tsv').read_text()
    for obj in rows:
        k=obj['key'];assert re.fullmatch('[A-Za-z0-9]+',k) and '\n'+k+'\t' in verify
        for name in [k+'.prefab','Art/'+k+'.png','Motion/'+k+'.anim']:
            for p in (name,name+'.meta'):
                assert p not in files and p not in base
                files[p]=sha(src/p)
                if p in prior and p.endswith('.meta'):
                    uid=lambda v:re.search(rb'^guid: (\w+)',v.read_bytes(),re.M)[1]
                    assert uid(src/p)==uid(dst/p)
    assert prior.keys()<=files.keys()
    changes=[p for p,h in files.items() if present.get(p)!=h]
    for p in sorted(changes,key=lambda s:(0 if s.endswith('meta') else 2 if s.endswith('prefab') else 1,s)):
        x=dst/p
        assert (sha(x) if x.is_file() else None)==prior.get(p)
        shutil.copyfile(src/p,x)
    combined=inventory(dst)
    assert combined==base|files
    write(out/'VFX.sha256',combined);write(out/'Delivered.sha256',files)
    for k in ('Unity','Clock'):shutil.copyfile(tmp/'Review'/(k+'.tsv'),out/(k+'.tsv'))
    print('Applied',len(rows),'sets',len(changes),'delta files',len(combined),'total, RC3 unchanged')
if __name__=='__main__':publish()
