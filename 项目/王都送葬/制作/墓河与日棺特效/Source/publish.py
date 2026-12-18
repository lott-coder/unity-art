"""Verify R1-4, write only the 51 new Unity assets and their fixed GUIDs. No overwrite."""
from pathlib import Path
import csv,sys,re
from hashlib import sha256
here=Path(__file__).resolve().parents[1]
review=here/'Review'
game,stage=map(Path,sys.argv[1:3])
assert (stage/'Owner.txt').read_text('utf-8-sig').strip()=='01a279b0-RiverFX-private'
assert game.resolve()==Path('D:/やりたい放題/类魂游戏').resolve()
root=Path('Assets/Procession/Resources')
previous=here.parent/'悬钟教区特效/Review/Delivery.csv'
ev=stage/'Evidence'
old={row['File'].replace(chr(92),'/'):row['SHA256'] for row in csv.DictReader(open(previous,encoding='utf-8-sig'))}
assert len(old)==128
def digest(f):return sha256(f.read_bytes()).hexdigest().upper()
def test():
    for n,h in old.items():assert digest(game/root/n)==h,n
test()
ids=(ev/'order.txt').read_text('utf-8-sig').split()
art=(ev/'new.txt').read_text('utf-8-sig').split()
assert len(set(ids))==29 and len(set(art))==11
names=[f'VFX/{d}/{k}.{s}{meta}' for d,s,a in [('Textures','png',art),('Materials','mat',art),('Prefabs','prefab',ids)] for k in a for meta in ('.meta','')]
assert 'PassFX inspected 29' in (stage/'approved.log').read_text('utf8',errors='replace')
assert len(names)==102 and not set(old)&set(names)
def inventory(r):
    return {f.relative_to(r).as_posix() for f in (r/'VFX').rglob('*') if f.is_file()}|{'VFX.meta'}
assert inventory(stage/root)==set(names)|set(old)
assert set(old)<=inventory(game/root)<=set(names)|set(old)
def guid(f):return re.search(rb'(?m)^guid: ([0-9a-f]{32})',f.read_bytes())[1]
guids={guid(stage/root/n):n for n in names if n.endswith('.meta')}
assert len(guids)==51
for m in (game/'Assets').rglob('*.meta'):
    b=re.search(rb'(?m)^guid: ([0-9a-f]{32})',m.read_bytes())
    if b and b[1] in guids:assert m==game/root/guids[b[1]],m
for n in names:
    f=game/root/n;orig=stage/root/n
    assert f.parent.resolve()==(game/root).resolve()/Path(n).parent
    assert orig.is_file() and (not f.exists() or digest(f)==digest(orig)),n
    assert not orig.is_symlink() and not f.is_symlink()
for n in names:
    f=game/root/n;orig=stage/root/n
    if not f.exists():
        with open(f,'xb') as h:h.write(orig.read_bytes())
    assert digest(f)==digest(orig)
test()
assert inventory(game/root)==set(names)|set(old)
for csvname,seq in [('Added.csv',names),('Delivery.csv',names+list(old))]:
    with open(review/csvname,'w',newline='',encoding='utf-8-sig') as f:
        out=csv.writer(f);out.writerow(['File','SHA256','Bytes'])
        for n in sorted(seq):out.writerow([n,digest(game/root/n),(game/root/n).stat().st_size])
print('Verified existing',len(old),'new',len(names),'bytes',sum((game/root/n).stat().st_size for n in names))

