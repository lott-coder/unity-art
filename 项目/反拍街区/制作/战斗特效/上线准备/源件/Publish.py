"""Audit and selectively install authored art. No automatic removal. Keep the prior originals outside the game."""
import sys,hashlib,json,zipfile,shutil,re
from pathlib import Path
root=Path(__file__).resolve().parents[1];out=root/'预览';tmp=Path(sys.argv[1]);dst=Path(sys.argv[2]);src=tmp/'Studio/Assets/Backbeat/Resources/Backbeat/VFX'
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest().upper()
def rows(path):
    if not path.exists():return {}
    return {p:h for h,p in (ln.split('  ',1) for ln in path.read_text(encoding='utf-8-sig').splitlines())}
def write(entry,path):
    path.write_text(''.join(h+'  '+p+'\n' for p,h in sorted(entry.items())),encoding='utf8')
def gid(path):return re.search('^guid: (.*)$',path.read_text(),re.M)[1]
def inventory(folder):return {x.relative_to(folder).as_posix():sha(x) for x in folder.rglob('*') if x.is_file()}
def run():
    assert (tmp/'owner-BBFX-S9-01a27ce3').read_text(encoding='utf-8-sig').strip()==str(tmp/'Studio')
    assert 'S9-OK' in (tmp/'Press.log').read_text(errors='ignore')
    base=rows(root.parent/'地面承力/预览/VFX.sha256');assert len(base)==1106
    catalog=out/'Delivered.sha256';prior=rows(catalog);current=inventory(dst);preserve=base|prior
    assert current==preserve,[(k,v) for k,v in current.items() if preserve.get(k)!=v][:10]
    files={};changed={};old=[]
    plan=json.loads((root/'源件/Cels.json').read_text(encoding='utf-8-sig'))['items']
    for row in plan:
        k=row['key']
        assert re.match(r'^[A-Za-z0-9]+$',k)
        if k+'.prefab' in base:
            assert k.startswith('Fire') or k in ('HookHead','HookLine','CutBeam','TwinBeam','MuteBeam','PrismBeam','SurgeSpout','ZeroCurtain','BeatPrep','BeatOpen'),k
            old.append(k)
        for p in [k+'.prefab','Motion/'+k+'.anim','Art/'+k+'.png']:
            for rel in (p,p+'.meta'):
                assert rel not in files
                f=dst/rel
                files[rel]=sha(src/rel)
                if current.get(rel)==files[rel]:continue
                if f.exists() and f.suffix=='.meta':assert gid(src/rel)==gid(f)
                if f.exists() and rel.endswith('.prefab'):
                    for key in ('m_Sprite','m_Animation','m_GameObject'):
                        a=re.search(key+': ({.*})',f.read_text());b=re.search(key+': ({.*})',(src/rel).read_text())
                        assert a and b and a[1]==b[1],(k,key)
                changed[rel]=files[rel]
    assert prior.keys()<=files.keys()
    archive=root/'源件/原件备份.zip'
    with zipfile.ZipFile(archive,'a',compression=zipfile.ZIP_DEFLATED,compresslevel=4) as zip:
        for rel in files.keys()&base.keys():
            if rel not in zip.namelist():
                assert sha(dst/rel)==base[rel]
                zip.write(dst/rel,rel)
    with zipfile.ZipFile(archive) as zip:
        for rel in files.keys()&base.keys():
            assert hashlib.sha256(zip.read(rel)).hexdigest().upper()==base[rel]
    if 'apply' in sys.argv:
        for rel in sorted(changed,key=lambda x:(0 if x.endswith('meta') else 2 if x.endswith('.prefab') else 1,x)):
            f=dst/rel
            assert (sha(f) if f.exists() else None)==current.get(rel)
            shutil.copyfile(src/rel,f)
        assert inventory(dst)==base|files
        write(files,catalog);write(base|files,out/'VFX.sha256')
        for name in ('Clock.tsv','Unity.tsv'):shutil.copyfile(tmp/'Review'/name,out/name)
    print('planned',len(plan),'existing',len(old),'new',len(plan)-len(old),'changed files',len(changed),'total files',len(base|files))
if __name__=='__main__':run()
