"""Run with Weight cache, evidence folder, game path. Last argument --copy authorizes native output."""
from pathlib import Path
import hashlib,sys,json,zipfile,shutil
t,o,g=map(Path,sys.argv[1:4])
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest().upper()
def snapshot(d):
    return {p.relative_to(d).as_posix():sha(p) for p in sorted(d.rglob('*')) if p.is_file()}
def ledger(f,a):
    f.write_text('\n'.join(v+'  '+k for k,v in sorted(a.items()))+'\n',encoding='utf8')
def read(file):return {s[66:].replace(chr(92),'/'):s[:64] for s in file.read_text('utf-8-sig').splitlines()}
baseline=read(o.parent/'母带/完整SHA256.txt')
folder='Assets/Resources/Backbeat/Enemies'
dest=g/folder
if '--verify' in sys.argv:
    assert snapshot(dest)==read(o/'完整SHA256.txt')
    print('Verified live enemy assets',len(snapshot(dest)))
    sys.exit()
source=t/'OnlyWeight'/folder
live=snapshot(dest)
assert live==baseline and len(live)==1764
staged=snapshot(source)
m=json.load(open(t/'weight_manifest.json'))
touch={'Motion/'+c['name']+'.anim' for c in m['clips']if c.get('update')}
pages={'Art/'+p['name']for p in m['sheets']if p['name'].startswith('Weight_')}
change=touch&set(live)
fresh=pages|(touch-change)
fresh|={n+'.meta'for n in fresh}
assert len(change)==578 and len(fresh)==168
assert fresh==set(staged)-set(live),set(staged)-set(live)-fresh
delta={k for k in live if staged.get(k)!=live[k]}
assert change<=delta,change-delta
print('Updated',len(change),'new',len(fresh),'unrelated staged changes omitted',len(delta-change))
assert all(staged[q+'.meta']==live[q+'.meta']for q in change)
assert (t/'OnlyWeight/inspection.txt').read_text('utf-8-sig').splitlines()[-1].startswith('PASS 21 prefabs, 866 clips, 27501')
if '--copy' in sys.argv:
    backup=o/'覆盖前片段与元数据.zip'
    with zipfile.ZipFile(backup,'x',zipfile.ZIP_DEFLATED)as z:
        for q in sorted(change):
            for n in (q,q+'.meta'):z.write(dest/n,n)
    with zipfile.ZipFile(backup)as z:
        assert all(hashlib.sha256(z.read(n)).hexdigest().upper()==live[n] for n in z.namelist())
    for n in sorted(fresh|change,key=lambda s:(0 if s.startswith('Art/')else 1,not s.endswith('.meta'),s)):
        f=dest/n
        assert (not f.exists()if n in fresh else sha(f)==live[n]),n
        shutil.copyfile(source/n,f)
    target={n:staged[n]for n in fresh|change}
    actual=snapshot(dest)
    assert actual==dict(live,**target)
    ledger(o/'完整SHA256.txt',actual);ledger(o/'增改SHA256.txt',target)
    print('Delivered',len(actual))

