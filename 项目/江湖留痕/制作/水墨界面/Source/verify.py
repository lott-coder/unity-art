"""Read-only file integrity and offline art budget report for an existing export."""
from pathlib import Path
from PIL import Image
import sys,hashlib,re
from fontTools.ttLib import TTFont
root=Path(sys.argv[1]);base=Path(__file__).resolve().parents[1]
prev=base/'Preview'
assert root.name=='RiverUI'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
metas={}; used=set()
for f in root.rglob('*.meta'):
    guid=re.search('^guid: (.+)',f.read_text(),re.M)[1]
    assert guid not in metas
    metas[guid]=f.with_suffix('')
    assert metas[guid].exists()
files=[f for f in root.rglob('*') if f.is_file() and f.suffix!='.meta']
assert all(f in metas.values() for f in files)
rows=[];px=0
for f in sorted(files):
    n=f.relative_to(root).as_posix()
    rows.append(f'{sha(f)}  {n}')
    if f.suffix in ('.anim','.prefab','.controller'):
        t=f.read_text()
        for g in re.findall(r'guid: ([a-f0-9]{32})',t):
            if g not in metas:continue
            used.add(metas[g].name)
    if f.suffix=='.png':
        im=Image.open(f)
        px+=im.width*im.height
        assert im.getbbox()
        assert 'textureType: 8' in Path(str(f)+'.meta').read_text()
checks=(prev/'Checks.txt').read_text()
hits=re.findall(r'  (\w+) \([^)]+\) hit=(\w+)',checks)
assert all(a==b for a,b in hits) and len(hits)==66
assert not re.search('Clipped|missing|Null sprite',checks)
print('Center raycasts',len(hits),'OK. RGBA32 no mip estimate MiB:',px*4/1048576,'Disk MiB excluding meta',sum(f.stat().st_size for f in files)/1048576)
print('Unbound images for swap or palette:',[f.stem for f in files if f.suffix=='.png' and f.name not in used])
for f in root.rglob('*.ttf'):
    ft=TTFont(f);print(f.name,ft['name'].getDebugName(5),len(ft.getBestCmap()))
    print('not covered:',set('陆青崖小满沈照阿芦燕九封七追月一苇渡江横澜长剑长枪匕首踏雪无痕回风卷江春水回息栖灯渡灯照归人故地重游')-set(chr(i) for i in ft.getBestCmap()))
(prev/'SHA256.txt').write_text('\n'.join(rows)+'\n',encoding='utf8')

