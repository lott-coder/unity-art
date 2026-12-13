from pathlib import Path
from hashlib import sha256
import json,sys,re
from PIL import Image
import numpy as np
lab,project=map(Path,sys.argv[1:3])
work=Path(__file__).resolve().parents[1]
proof=work/'Proof'
assets='Assets/Tide/Art/VFX'
source=lab/assets
dest=project/assets
manifest={}
for f in [dest.with_suffix('.meta'),*sorted(dest.rglob('*'))]:
    if f.is_dir():continue
    path=f.relative_to(project)
    h=sha256(f.read_bytes()).hexdigest()
    assert sha256((lab/path).read_bytes()).hexdigest()==h,path
    manifest[str(path.as_posix())]=h
catalog=(project/'Assets/Resources/TideStage.asset').read_text('utf8')
stage=(project/'Assets/Tide/Stage/StageBattle.cs').read_text('utf8')
meta=lambda f:re.search(r'guid: ([0-9a-f]{32})',f.read_text()).group(1)
guids={meta(f):f for f in dest.rglob('*.meta')}
names=[]
for f in sorted(dest.rglob('*.prefab')):
    assert meta(f.with_suffix('.prefab.meta')) in catalog,f
    assert '"'+f.stem+'"' in stage,f
    names.append(f.stem)
    assert len(re.findall(r'\nSkinnedMeshRenderer:',f.read_text()))==3
    for guid in re.findall(r'guid: ([0-9a-f]{32})',f.read_text()):
        assert guid in guids,(f,guid)
    tail=Image.open(lab/'Captures'/(f.stem+'4.png'))
    arr=np.asarray(tail)
    assert not np.ptp(arr,axis=(0,1)).max(),f
assert len(names)==22 and len(guids)==72
print('MATCHED',len(manifest),'files;',sum((project/p).stat().st_size for p in manifest),'bytes')
print('STAGE',len(names),'named references and catalogue IDs. All 22 clip ends render uniform backgrounds.')
(proof/'Assets.sha256').write_text(''.join(f'{h}  {p}\n' for p,h in manifest.items()),encoding='utf8')
out=['view,localMs,normalDiffPixels,dimDiffPixels,normalVsDim,normalPct,normalMax,dimMax']
for view in ['main','side','low','light','stage','boss']:
    for t in [-84,0,56,152,342,385,505,550,580]:
        a,b,c,e=[np.asarray(Image.open(lab/'Captures'/f'pair_{view}_{t}_{i}.png'),dtype=np.int16) for i in range(4)]
        count=lambda m,n:int(np.sum(np.max(np.abs(m-n),axis=-1)>24))
        d,D,dd=count(a,c),count(b,e),count(a,b)
        out.append(f'{view},{t},{d},{D},{dd},{d*100/(1920*1080):.4f},{np.max(abs(a-c))},{np.max(abs(b-e))}')
        if t in [385,505]:assert d==0 and D==0
(proof/'Pairs.csv').write_text('\n'.join(out)+'\n',encoding='utf8')
print('\n'.join(out[:10]))
print('Peak',max(out[1:],key=lambda line:float(line.split(',')[5])))
print('Sampled pairs with a change when Glint disabled',sum(int(x.split(',')[4])>0 for x in out[1:]))

