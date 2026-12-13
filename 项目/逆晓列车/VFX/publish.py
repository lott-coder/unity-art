"""复制已在隔离 Unity 工程保存、渲染过的资产。保留目标现有目录元数据，不覆盖其他团队资产。"""
from pathlib import Path
import json,shutil,re,hashlib,os
src=Path(os.environ['TEMP'])/'DawnVfxStudio-01a26f6e'
base=Path(__file__).resolve().parent
dest=Path('D:/Learning/Unity/逆晓列车')
catalog=json.loads((base/'Build'/'Dawn.json').read_text('utf8'))['effects']
assert ('DAWN REVIEWED '+str(len(catalog))) in (src/'make.log').read_text('utf8',errors='replace')
data=Path('Assets/DawnRail/Art/VFX')
res=Path('Assets/Resources/DawnRail/VFX')
files=[data/'DawnBrush.png',data/'DawnInk.mat']
for fx in catalog:
    key=fx['name']; folder=data/fx['folder']
    files.extend([folder/'Meshes'/(key+'_'+layer['name']+'.asset') for layer in fx['layers']])
    files.extend([folder/'Clips'/key/(clip['name']+'.anim') for clip in fx['clips']])
    files.append(res/(key+'.prefab'))
def meta(p):return p.parent/(p.name+'.meta')
def guid(p):return re.search('^guid: ([a-f0-9]+)',p.read_text('utf8'),re.M).group(1)
def hash(p):return hashlib.sha256(p.read_bytes()).hexdigest()
mapping={guid(src/meta(p)):p for p in files}
assert len(mapping)==len(files)
for p in files:
    assert (src/p).is_file()
    if (dest/p).exists():
        assert (dest/meta(p)).exists() and guid(dest/meta(p))==guid(src/meta(p)),p
    if p.suffix!='.png':
        for k in re.findall('guid: ([a-f0-9]+)',(src/p).read_text('utf8')):
            assert k in mapping or k.startswith('00000000000'),(p,k)
folders=set()
for p in files:
    while p.parent!=Path('Assets') and p.parent!=Path('Assets/DawnRail/Art') and p.parent!=Path('Assets/Resources/DawnRail'):
        folders.add(p.parent);p=p.parent
for p in sorted(folders):
    if not (dest/p).exists() and not (dest/meta(p)).exists():shutil.copy2(src/meta(p),dest/meta(p))
    (dest/p).mkdir(parents=True,exist_ok=True)
for p in files:
    if not (dest/meta(p)).exists():shutil.copy2(src/meta(p),dest/meta(p))
    if not (dest/p).exists() or hash(src/p)!=hash(dest/p):shutil.copy2(src/p,dest/p)
    assert hash(src/p)==hash(dest/p)
    assert guid(src/meta(p))==guid(dest/meta(p))
shutil.copy2(base/'README.md',dest/data/'README.md')
(base/'Build'/'Delivered.json').write_text(json.dumps({p.as_posix():hash(dest/p) for p in files},indent=2),encoding='utf8')
print(len(files),'assets checked incl.',len(catalog),'prefabs.',sum((dest/p).stat().st_size for p in files),'bytes')
